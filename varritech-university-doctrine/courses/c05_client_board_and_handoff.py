# Varritech University — doctrine course 5
# Sources: SOPs/Board-Guides/body-general.html (Varritech Client Board Guide),
#          SOP.md §9.4, Transition/Varritech-Transition-Handoff.md

COURSE = {
    'slug': 'running-the-client-board-and-handoff',
    'title': 'Running the Client Board & Handoff',
    'subtitle': 'Nine rules for a board a client trusts, the plain-language ticket format, and how an engagement closes',
    'category': 'Business',
    'badge': 'Doctrine',
    'badge_color': 'purple',
    'level': 'Intermediate',
    'level_color': 'green',
    'instructor': 'Varritech Delivery',
    'initials': 'VD',
    'duration': '6h',
    'price': None,
    'cta_label': 'Start Course',
    'cta_color': 'green',
    'sort_order': 22,
    'published': True,
    "modules": [
        {
            "title": 'Module 1: The Transparency Mistake',
            "lessons": [
                {
                    "title": 'Rule 00 — why a board login backfires',
                    "duration": '12 min',
                    "body_md": """You want to be transparent, so you give the client a login to your project board. It feels generous. **It is the single most common way agencies manufacture the anxiety they were trying to prevent**, and there is a specific reason why.

The research everyone cites for "show clients the work" measured something quite specific: **updates pushed to people, curated, showing work already completed.** That intervention reliably increases trust and perceived value.

A board login is close to the opposite. It is **uncurated**, **pulled rather than pushed**, and shows **work in progress**. And clients overwhelmingly do not open it until they are already worried — so it gets read cold, at the moment of maximum anxiety, without the context needed to interpret it.

Both things get called "transparency" and they are not the same intervention. One is evidence of effort. **The other is an unlabelled worksite.**

Operators who have run it both ways report the same pattern: board access works when the client has a dedicated person tracking the project, and fails when they do not. **A solo founder never has that person. They are the company.**

This is not "hide things from clients." It is how to be genuinely transparent through a channel that produces trust rather than second-guessing.""",
                },
                {
                    "title": 'Rule 01 — push a weekly artifact, keep the board on pull',
                    "duration": '12 min',
                    "body_md": """Make a **short written update the primary channel**. The board stays available — you are not hiding it — but it is the detail underneath, not the thing they are handed a login to and left with.

**Two layers, and the cover is the whole report:**

- **Traffic light.** On track, at risk, off track. One word.
- **What we learned.** The finding, not the activity.
- **Top issues and risks** — only ones with a decision attached.
- **Decisions needed from you.** Usually the shortest section and always the point of the document.
- **What's next**, plus every item from last week that slipped, **named**.

Then full detail below for anyone who wants it. **One document with a summary on top — never two versions tailored to two audiences.** Two versions is how you end up telling two people different things.

**The three that make it land:**

1. **The subject line is the report.** "Weekly update" says nothing. "On track; need your decision on pricing by Friday" says everything. Write it last.
2. **Kill the activity dump.** Most of it is proof-of-work for you, not information for them.
3. **A risk with no decision attached is not a risk, it's a worry.** Leave it out.""",
                },
            ],
        },
        {
            "title": "Module 2: A Board That Doesn't Lie",
            "lessons": [
                {
                    "title": 'Rule 02 — the status that stops your board lying',
                    "duration": '12 min',
                    "body_md": """The most common board defect in agency work: a card parked in *Client review* or *Waiting on client* while your team is actively working on that client's feedback. **The board says they are the bottleneck. They are not. You are working.**

The fix is one extra column: **Revisions needed.** It covers work coming back from client feedback *and* from your own internal QA, and it keeps every other status honest.

| Status | Must mean exactly this — and nothing else |
| --- | --- |
| **Backlog** | Agreed and dated. Not started. |
| **In progress** | Someone is working on it today. |
| **Needs your input** | Genuinely on the client's side. Nothing else lives here. |
| **In review** | Done, being checked internally before it reaches them. |
| **Revisions needed** | You are working on their feedback. The column that stops the lie. |
| **Delivered** | Handed over, not yet closed — finished work stays visible. |

**Drop "Ready for client."** It earns its keep only when you are juggling many projects and need to track what has been sent. On a single engagement, once something is ready it gets sent — the column just adds a place for work to sit still.

Note *Delivered* is distinct from closed. **Finished work stays visible**, because a board that empties as work completes shows a client nothing but what is outstanding.""",
                },
                {
                    "title": 'Rule 03 — acceptance criteria as commitments, not volume',
                    "duration": '12 min',
                    "body_md": """"Contact 300 prospects" invites your client to ask why it was 287. It also lets you hit the number and deliver nothing. **Volume metrics reward the wrong behaviour and start arguments that teach neither side anything.**

| Don't write this | Write this |
| --- | --- |
| At least 300 people contacted | Enough conversations to surface 10 people who state a commitment in their own words |
| 40 conversations held | Cost per qualified conversation recorded |
| 5,000 posts read | Read until new threads stop surfacing new complaints |
| Reply rate reported weekly | Cost per booked meeting reported weekly |

**Why cost-per-outcome ends the argument:** report a reply rate and you will spend thirty minutes a week explaining normal variance. Report **$400 per qualified meeting against the $1,500 it costs them in-house**, and there is nothing to micromanage. The number either works or it does not.

Note the shape of the right-hand column: each one is a **stopping condition tied to an outcome**, not a quantity. "Read until new threads stop surfacing new complaints" is both more honest and more useful than any number of posts, because it describes the actual goal — saturation — rather than a proxy for it.

This is compatible with the binary Given/When/Then acceptance criteria in the Development SOP; the difference is that on client-visible work the binary condition is stated in outcome terms.""",
                },
            ],
        },
        {
            "title": 'Module 3: Scope Control',
            "lessons": [
                {
                    "title": "Rule 04 — give every request a price, especially when it's $0",
                    "duration": '12 min',
                    "body_md": """The best scope-control mechanism in the practitioner record is also the most counter-intuitive: quote everything, including the things you were going to do at no charge. This lesson shows how to run the second list, what each answer must contain, and why quoting at $0 protects both sides.

## The mechanism

Put a second list next to the delivery board. Every client-originated request lands there. Each one comes back within two business days with three answers.

| Answer | What it states |
| --- | --- |
| 1. Cost | What it costs, even if the figure is $0 |
| 2. Date impact | What it does to the end date |
| 3. Trade-off | What you would do instead if it replaces something already scoped |

## Why quoting at $0 works

It does two things at once.

- **It preserves the ritual.** Every change is acknowledged, priced and approved, so you never set the precedent that changes cost nothing.
- **It leaves the client generously served rather than refused.** A flat "that's out of scope" never lands well. "This is $0, no date change, approved?" does.

It also removes a quiet failure mode: the client who does not ask, because they are unsure whether asking will cost them. Those unasked requests do not disappear. They turn into disappointment at the end of the engagement.

## The procedure

1. Create a request list beside the delivery board, visible to the client.
2. Log every request the day it arrives, in the client's words.
3. Within two business days, reply with cost, date impact and trade-off.
4. Wait for a written yes or no. Do not start work on a silence.
5. On yes, move the item onto the delivery board with the new date.
6. On no, move it to a "Not doing" column. Do not delete it.
7. Review the list at the sync so nothing ages.

## Keep declined requests visible

A parked idea that stays visible reads as deferred. A deleted one reads as ignored. The "Not doing" column is therefore a trust tool as much as a scope tool. A client can see their idea was heard, and that you decided together not to build it now.

## Worked example

A client mid-engagement asks for an extra report view that takes about an hour. Instead of quietly doing it, you log it and reply within two business days: cost $0 (absorbed), no change to the end date, and no trade-off needed. They say yes. The request is recorded as approved, priced and absorbed. When a bigger ask arrives a week later, replacing something scoped, the same format makes the trade-off visible: it costs a figure, moves the date, or swaps with an item already on the board. Because the earlier $0 was recorded as a priced decision, the client already understands that changes have a process, not a default of no charge.

This pairs with rule 05, where the two-business-day clock applies in both directions.

## Checklist

- [ ] A separate request list exists next to the delivery board.
- [ ] Every request is logged on the day it arrives.
- [ ] Each reply states cost, date impact and trade-off.
- [ ] A $0 quote still goes through written approval.
- [ ] Declined items sit in "Not doing" and are visible.
- [ ] You answered every request within two business days.

## Common mistakes

- Doing small things silently to be nice. The client learns changes cost nothing, and the next large one starts a dispute.
- Answering "that is out of scope" with no alternative.
- Skipping the date impact because the change is small.
- Deleting a declined request. It reads as ignored.
- Letting the list go unreviewed. An unreviewed list stops being a scope tool.""",
                },
                {
                    "title": 'Rule 05 — make the response clock symmetric',
                    "duration": '10 min',
                    "body_md": """**Two business days, each way.** A miss on either side moves the end date by the same amount, and both parties acknowledge it in writing **at the time**.

Some agencies attach escalating fines, starting around $50 — and crucially, **fine themselves and credit the invoice when the delay is theirs**. The symmetry is what turns it from a punishment into a trust instrument. At smaller engagement sizes you can skip the money entirely and keep the mechanism, which costs nothing.

**The problem it actually solves:** projects delayed by the client, where nobody recorded it at the time, are remembered months later as **agency failures**. This is the cheapest available insurance against that — and because it binds you too, it never reads as defensive.

The same principle appears in the Scalewright agreement as **§8.5, the compliance register**: a failure not reported in the weekly report at the time it happened cannot be raised later. Both clauses exist to prevent the same thing — one party quietly banking grievances and producing them at the end, when nothing can be fixed and the only available response is a dispute.

**Record it when it happens, in writing, or you do not have it.**""",
                },
                {
                    "title": 'Rules 06 and 07 — front-loading and the call',
                    "duration": '12 min',
                    "body_md": """**Rule 06 — front-load everything that needs the client.** Every task depending on the client — a decision, an asset, calendar time, an approval — goes into **week one** and is visible from day one, **regardless of when you actually need it**.

Asking for their calendar in week three, at the moment you need it, is how a week disappears. Asking in week one costs nothing and removes the most likely cause of a slipped delivery.

**And have them present those items at the sync**, rather than you reading their list back to them. One operator reported client-owned item update rates going from **20% to 90%** on that change alone. Single anecdote, free to try.

**Rule 07 — treat the call as a decision-forcing function.** Not everyone reads the written update. That is not a reason to stop writing it — **it is the reason the call exists.** The meeting is where you corner the decisions the client has been avoiding, not where you read the report aloud a second time.

Which produces one rule most agencies will not follow: **if no decision is pending, cancel the call.** A standing meeting with nothing to decide teaches your client that your meetings are optional.

One diagnostic worth keeping: **communication overhead scales with client anxiety, not project complexity.** Budget your effort against the anxiety, not the work.""",
                },
                {
                    "title": 'Rules 08 and 09 — hours, and the review test',
                    "duration": '12 min',
                    "body_md": """**Rule 08 — keep hours off a fixed-price board.** On fixed-price work, a time estimate on a client-visible ticket **is not a status, it is a bill**, and it invites arithmetic that has nothing to do with whether the work is good.

This matters more now than two years ago. When agents and automation do most of the execution, "16 hours of research" is **machine runtime, not your effort** — and putting it in front of a client paying a fixed fee is a conversation with no upside.

Two clauses worth having: **disclose the AI use in the contract**, and add a **compute carve-out** — normal usage included, exceptional runs at cost with prior written approval. Then **never mention any of it in the weekly update.** Operators consistently report never winning or losing a contract on tooling. Nobody hires a carpenter because of the drill.

Note this coexists with the SOP's §5.3 rule that estimates go on the ClickUp field *and* in the description — that applies to **time-and-materials and internal** boards. On fixed-price client-visible boards, rule 08 wins.

**Rule 09 — every artifact needs a recurring review, or it shouldn't exist.** This governs all the others. A dependency map, a risk log, a status field: each is only worth building if something forces you to look at it on a schedule.

The pattern is universal and unflattering — set up at kickoff, looks great, a handful of entries in month one, and by month three it is a tab nobody opens. **An artifact is not a document. It is a meeting agenda.**

Applied honestly, this argues against half of what you might build. **Four columns that are all true beat nine that are aspirational.**""",
                },
            ],
        },
        {
            "title": 'Module 4: The Client-Visible Ticket',
            "lessons": [
                {
                    "title": 'The seven-section plain-language format',
                    "duration": '14 min',
                    "body_md": """When a non-technical founder reads the board, the description is written **for them**. Technical detail is demoted, never deleted. **One ticket, two readers**: the founder gets the story above the separator, the dev gets the spec below it.

Section order — it answers the founder's questions in the order they actually ask them:

1. **SUMMARY** — what happened, plain words, dated. Name the affected user like a person ("a tenant (Joseph P.)"), not an email address.
2. **WHO WAS AFFECTED** — scope. State explicitly that no one else is impacted, **and how you know**.
3. **IS THE DATA SAFE?** — the fear, answered directly under its own heading. "Yes" first, then evidence: *"compared field-for-field against current standing accounts — identical."*
4. **STATUS** — RESOLVED / IN PROGRESS in caps with a timeframe, plus the single action the affected user must take.
5. **WHY IT HAPPENED (plain language)** — metaphor over mechanism. *"Shipped as a one-way door"*, not *"conditional ratchet in `selectUserRole`"*. Reassure again that nothing was lost.
6. **PERMANENT FIX (this ticket — estimated Xh)** — numbered items stated as user-visible behaviour (*"Ask 'Are you sure?'"*), with the estimate and the review path (*"goes through staging for your review before production"*).
7. `———` separator, then **DEV NOTES (technical)** — compact `file:line` pointers, storage gotchas, ship order.

Reference implementation: PT ticket `86eyb2hva`, the role-switch incident, July 17 2026.""",
                },
                {
                    "title": 'The rules above the separator',
                    "duration": '10 min',
                    "body_md": """- **No file paths, function names, HTTP codes or store names above the separator.** Not softened — absent.
- **Specific verification beats vague reassurance.** "Checked a sample of live renter accounts" builds trust; "everything looks fine" creates doubt.
- **Severity in business terms** — "locked out of his dashboard", not "400 response".
- **Keep every fact the founder-side already stated** — resolved-in-prod, testing done, the estimate. Never drop detail to smooth the message.
- **The time estimate goes on the ClickUp `time_estimate` field AND in the description text**, so the client reads it without opening the task. (On a fixed-price board, rule 08 applies instead.)
- **Comments follow the same split** — a client-facing resolution comment that notifies watchers, with the technical triage record as an earlier comment.

Two practical cautions from real engagements:

**Read the full comment history before acting on a ticket**, not just today's comment. Older comments can carry the same ask, or a conflicting one, and acting on the newest alone produces a fix that contradicts an earlier agreement.

**"In review" is not delivered.** A client board scoped to paid-tier delivery is a record of what was handed over; a deliverable needs the artifact attached, not just a comment saying it was done.""",
                },
            ],
        },
        {
            "title": 'Module 5: Transition & Handoff',
            "lessons": [
                {
                    "title": 'Leaving should be as engineered as building',
                    "duration": '10 min',
                    "body_md": """Most agencies engineer the start of an engagement and improvise the end. The Transition and Handoff program treats leaving as a deliverable. It is a $3,000 flat, two-month program, and it answers one question: can your new team run this without us?

## The shape of the two months

- **Month one is execution.** We find, gather, transfer and document everything.
- **Month two is support.** The incoming team has direct access to ours while they take the wheel.

## The four stages

The sequence is Sweep, Transfer, Stand Up, Support.

| Stage | What happens |
| --- | --- |
| 1. Sweep | Go through every storage surface used on the client's behalf (GCP, Google Drive, Slack) and pull everything belonging to them into one organised bundle |
| 2. Transfer | Ownership moves to their accounts: pixels, tracking, creative assets, repos, environments, app listings, credentials |
| 3. Stand Up | Where a service cannot simply be reassigned, do the dev work to re-establish it under their environment so nothing breaks |
| 4. Support | Month two: office hours, open Q&A and two live transition calls |

## One fixed fee

One fixed fee. No hourly meter, no scope arguments at the end of an engagement. That is the commercial point. The alternative is handling handover as ad-hoc billable work, which turns the end of every engagement into a negotiation, at exactly the moment goodwill is most valuable and most fragile.

## How to run it

1. Book a call and scope the sweep against the actual footprint: what is held, where it lives, what must be re-stood rather than reassigned.
2. Confirm the client has a named technical owner and destination accounts ready.
3. In week one, start the sweep across storage, tracking, code and listings.
4. Transfer ownership as accounts become ready. Verify each integration works under their credentials.
5. Stand up anything that cannot be reassigned.
6. Write the architecture overview and the runbook.
7. In month two, run office hours and the two transition calls.
8. Close only when their team can deploy on their own.

## Worked example

Take a client whose ad accounts, repos and app listings all sit under the agency's logins. In month one, the sweep produces one structured bundle of assets and a credential and access map. Pixels and tracking IDs move to their accounts. A service that cannot be reassigned is rebuilt in their cloud environment so the product keeps running. In month two, their engineer joins office hours and deploys the system while we watch. The engagement ends with a team that has done it themselves, not a folder of files.

The same rule from earlier in the course applies here: anything that needs the client goes into week one. Access and destination accounts decide the speed of the whole program.

## Checklist

- [ ] The sweep covers GCP, Drive and Slack, not only the obvious repository.
- [ ] Ownership moves to the client's accounts, not copies of access.
- [ ] Anything that cannot be reassigned has a stand-up plan.
- [ ] Month two has office hours and two live calls on the calendar.
- [ ] The fee is a single fixed figure with no hourly meter.
- [ ] Done is defined as their team running the system.

## Common mistakes

- Treating handover as a final invoice and a zip file.
- Billing hourly, which makes the end of the engagement a negotiation.
- Transferring the code and forgetting pixels, tracking and listings.
- Handing over credentials without a map of who owns what.
- Declaring done when our checklist is finished, instead of when their team can operate it.
- Starting without a named technical owner on their side.""",
                },
                {
                    "title": 'What actually gets transferred',
                    "duration": '12 min',
                    "body_md": """The default sweep scope. **The list is the floor, not the ceiling** — anything held on the client's behalf comes with them whether or not it appears here.

**Tracking & marketing** — marketing pixels and tracking IDs (Meta, Google Ads, GA4, TikTok, PostHog); conversion events, audiences and server-side event configuration; ad accounts and Business Manager assets reassigned.

**Assets & storage** — a full sweep of GCP, Drive and Slack; brand and creative assets including source files, exports, video masters and design systems; documents, briefs, research and reports. **Delivered as one structured bundle — organised and named, not a dump.**

**Code & environments** — repository ownership and access moved to their organisation; server environments with configuration, environment variables, secrets and DNS; dev work where a service must be re-established elsewhere; integrated third-party services reconnected **and verified** under their credentials.

**Listings & accounts** — app listings (App Store, Google Play, marketplaces); third-party accounts reassigned or re-provisioned; **a credential and access map** — every service, who owns it, where it lives, how to get in.

**Documentation** — architecture overview (how it is wired and why), a **runbook** (how to deploy, how to roll back, what breaks and what to do about it), and handoff notes on anything non-obvious that lives only in our heads today.

That last item is the one with no substitute. Everything else can be rediscovered from the system; that cannot.""",
                },
                {
                    "title": 'The value stack and the promise',
                    "duration": '10 min',
                    "body_md": """| Line item | Value |
| --- | --- |
| Full storage sweep and asset inventory across GCP, Drive, Slack | $1,500 |
| Marketing pixel and tracking transfer across all platforms | $1,200 |
| Brand and creative asset bundle — organised and delivered | $900 |
| Credential and access map across every service | $800 |
| Environment transfer — servers, config, secrets, DNS | $2,000 |
| Dev work to re-stand integrated services under your environment | $2,500 |
| App-listing and marketplace transfers | $1,000 |
| Architecture overview and operational runbook | $1,500 |
| Month two office hours and open Q&A with the build team | $2,400 |
| Two live transition calls with your incoming team | $1,000 |
| **Total value $14,800** | **Yours for $3,000 flat** |

**The promise:** *nothing is "handed over" until your team can actually run it.* If at the end of month two the incoming team still cannot deploy the system on their own, **office hours stay open at no additional cost until they can.**

That is the same structural choice as the Scalewright day-45 guarantee — the remedy is continued work rather than money back, which obliges us to produce the outcome instead of paying the client to be disappointed. It also means the definition of done is the client's capability, not our checklist.""",
                },
                {
                    "title": "What we need, what's excluded, and how it closes",
                    "duration": '10 min',
                    "body_md": """**The transfer moves at the speed of your access.** To hit the two-month window, in **week one**:

- A **named technical owner** on the client side who receives access and attends the transition calls.
- **Destination accounts ready** — their GCP organisation or cloud account, Drive, source-control organisation, ad accounts, developer program accounts.
- **Billing attached** to those accounts, so services do not lapse mid-transfer.
- **Authority to initiate platform transfers** — some app-store and ad-platform moves can only be *accepted* by an account owner on their side.

This is rule 06 (front-load everything that needs the client) applied to a two-month window with a hard date.

**What's not included** — stated plainly so there is no ambiguity at the end: new feature development, bug fixes or product work during the window; third-party fees; renegotiating contracts held directly with third parties; training on general technologies as opposed to *this system*; ongoing support after month two, which is a separate retainer.

**How it closes:** book a call and scope the sweep against the actual footprint — what is held, where it lives, what must be re-stood rather than reassigned. Standard scope is $3,000 flat, starting the following week.

**Every discovery call runs through `varritech.com/prepare` first.**""",
                },
            ],
        },
    ],
}
