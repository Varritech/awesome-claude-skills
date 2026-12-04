#!/usr/bin/env python3
"""
Seed the Varritech doctrine courses into the Varritech University CMS
(VDTS Supabase: university_courses / university_modules / university_lessons).

Idempotent: re-running upserts the course row by slug and fully replaces its
modules + lessons (module delete cascades to lessons).

Usage:
    set -a && . <chmod-600 env file with VDTS_SUPABASE_URL/KEY, pulled via Vercel REST> && set +a
    python3 ~/awesome-claude-skills/varritech-university-doctrine/seed.py [--dry-run] [--only slug1,slug2]
"""
import json
import os
import ssl
import sys
import urllib.error
import urllib.request

try:  # python.org builds ship without system CA roots
    import certifi

    SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL_CTX = ssl.create_default_context()

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "courses"))

import c01_development_sop
import c02_scalewright_method
import c03_product_strategy_discovery
import c04_sales_outreach_comms
import c05_client_board_and_handoff
import c06_enterprise_positioning
import c07_build_the_enterprise_offer
import c08_land_enterprise_accounts
import c09_sell_without_pitching
import c10_enterprise_grade_delivery
import c11_retain_and_expand
import c12_advertise_to_enterprise
import c13_run_the_agency

COURSES = [
    c01_development_sop.COURSE,
    c02_scalewright_method.COURSE,
    c03_product_strategy_discovery.COURSE,
    c04_sales_outreach_comms.COURSE,
    c05_client_board_and_handoff.COURSE,
    # Enterprise Agency track (C1-C8), added 2026-12-04
    c06_enterprise_positioning.COURSE,
    c07_build_the_enterprise_offer.COURSE,
    c08_land_enterprise_accounts.COURSE,
    c09_sell_without_pitching.COURSE,
    c10_enterprise_grade_delivery.COURSE,
    c11_retain_and_expand.COURSE,
    c12_advertise_to_enterprise.COURSE,
    c13_run_the_agency.COURSE,
]

URL = os.environ.get("VDTS_SUPABASE_URL", "").rstrip("/")
KEY = os.environ.get("VDTS_SUPABASE_SERVICE_ROLE_KEY", "")
DRY = "--dry-run" in sys.argv
# --only slug1,slug2 limits the run. Re-seeding an existing course deletes its
# modules, which cascades to lessons, quizzes AND learner progress, and changes
# lesson ids. For text edits to live courses, PATCH body_md in place instead.
ONLY = None
if "--only" in sys.argv:
    ONLY = set(sys.argv[sys.argv.index("--only") + 1].split(","))

if not URL or not KEY:
    sys.exit("VDTS_SUPABASE_URL / VDTS_SUPABASE_SERVICE_ROLE_KEY not set")


def req(method, path, body=None, prefer=None):
    url = f"{URL}/rest/v1/{path}"
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("apikey", KEY)
    r.add_header("Authorization", f"Bearer {KEY}")
    r.add_header("Content-Type", "application/json")
    if prefer:
        r.add_header("Prefer", prefer)
    try:
        with urllib.request.urlopen(r, context=SSL_CTX) as resp:
            raw = resp.read().decode()
            return json.loads(raw) if raw.strip() else None
    except urllib.error.HTTPError as e:
        sys.exit(f"{method} {path} -> {e.code}: {e.read().decode()[:500]}")


COURSE_FIELDS = (
    "slug title subtitle category badge badge_color level level_color instructor "
    "initials duration price cta_label cta_color sort_order published"
).split()


def seed(course):
    row = {k: course[k] for k in COURSE_FIELDS}
    # No invented social proof on doctrine courses.
    row["reviews"] = None
    row["students"] = None

    n_mod = len(course["modules"])
    n_les = sum(len(m["lessons"]) for m in course["modules"])
    print(f"\n{course['slug']}  ({n_mod} modules, {n_les} lessons)")
    if DRY:
        empty = [
            f"  EMPTY BODY: {m['title']} / {l['title']}"
            for m in course["modules"]
            for l in m["lessons"]
            if not l["body_md"].strip()
        ]
        for m in course["modules"]:
            for l in m["lessons"]:
                q = l.get("quiz")
                if q and not all(
                    0 <= x["correct_index"] < len(x["options"]) for x in q["questions"]
                ):
                    empty.append(f"  BAD QUIZ: {l['title']}")
        print("\n".join(empty) if empty else "  all lesson bodies non-empty")
        return

    existing = req("GET", f"university_courses?select=id&slug=eq.{course['slug']}")
    if existing:
        course_id = existing[0]["id"]
        req("PATCH", f"university_courses?id=eq.{course_id}", row)
        req("DELETE", f"university_modules?course_id=eq.{course_id}")
        print(f"  updated {course_id} (modules replaced)")
    else:
        created = req("POST", "university_courses", row, prefer="return=representation")
        course_id = created[0]["id"]
        print(f"  created {course_id}")

    for mi, mod in enumerate(course["modules"]):
        m = req(
            "POST",
            "university_modules",
            {"course_id": course_id, "title": mod["title"], "sort_order": mi},
            prefer="return=representation",
        )
        module_id = m[0]["id"]
        lessons = [
            {
                "module_id": module_id,
                "title": l["title"],
                "duration": l.get("duration"),
                "body_md": l["body_md"],
                "sort_order": li,
            }
            for li, l in enumerate(mod["lessons"])
        ]
        created_lessons = req(
            "POST", "university_lessons", lessons, prefer="return=representation"
        )
        by_order = {l["sort_order"]: l["id"] for l in created_lessons}
        n_quiz = 0
        for li, l in enumerate(mod["lessons"]):
            quiz = l.get("quiz")
            if not quiz:
                continue
            q = req(
                "POST",
                "university_quizzes",
                {
                    "lesson_id": by_order[li],
                    "title": quiz.get("title", "Knowledge Check"),
                    "pass_pct": quiz.get("pass_pct", 70),
                },
                prefer="return=representation",
            )
            req(
                "POST",
                "university_quiz_questions",
                [
                    {
                        "quiz_id": q[0]["id"],
                        "prompt": qq["prompt"],
                        "options": qq["options"],
                        "correct_index": qq["correct_index"],
                        "explanation": qq.get("explanation"),
                        "sort_order": qi,
                    }
                    for qi, qq in enumerate(quiz["questions"])
                ],
            )
            n_quiz += 1
        print(f"    {mod['title']}  ({len(lessons)} lessons, {n_quiz} quizzes)")


for c in COURSES:
    if ONLY is None or c["slug"] in ONLY:
        seed(c)

print("\ndone" + (" (dry run)" if DRY else ""))
