# Varritech University — doctrine course 1
# Source of truth: ~/awesome-claude-skills/varritech-development-sop/SOP.md (v1.2)

COURSE = {
    'slug': 'the-varritech-development-sop',
    'title': 'The Varritech Development SOP',
    'subtitle': 'The canonical shipping flow — understand, gate, plan, test, verify, report, close',
    'category': 'Development',
    'badge': 'Doctrine',
    'badge_color': 'purple',
    'level': 'Advanced',
    'level_color': 'purple',
    'instructor': 'Varritech Engineering',
    'initials': 'VE',
    'duration': '9h',
    'price': None,
    'cta_label': 'Start Course',
    'cta_color': 'green',
    'sort_order': 18,
    'published': True,
    "modules": [
        {
            "title": 'Module 1: Understand Before You Act',
            "lessons": [
                {
                    "title": 'Why understand-first is a hard gate',
                    "duration": '10 min',
                    "body_md": """No engineer at Varritech writes code until they understand the workflow they are changing. This is not a style preference. It is the gate that everything downstream depends on.

The failure it prevents is specific: an engineer reads a ticket, recognises a pattern, and writes a fix for the problem they *imagined* rather than the one that exists. The code compiles. The tests they wrote pass, because they wrote tests for their imagined problem too. It ships, and the real defect is still there — now with a layer of confident-looking code on top of it.

Every section of this SOP after this one assumes the understand phase happened. The plan (§5) is drafted from it. The estimate is quoted from it — and §5.3 states plainly that **you never quote hours before the understand phase is complete**, because a pre-understand number is a guess wearing a decimal point.

The rule in one line: *the first thing you produce on any task is not code, it is a description of the system as it currently is.*

This applies to every task class — bug fix, feature, refactor, audit. There is no "this one is too small." A copy tweak in the wrong component is still a wrong change.""",
                },
                {
                    "title": 'The mandatory first read',
                    "duration": '12 min',
                    "body_md": """Before a plan is drafted, you read. This lesson is the exact reading order and what you should have in your head when you finish. It is the cheapest step in the whole SOP and the one most often skipped.

## The four steps, in order

1. **Read the repo's own documentation.** `README.md`, `CLAUDE.md`, `CONTEXT.md`, and any ADRs under `docs/adr/`. These encode decisions that are invisible in the code: why a module is structured the way it is, which conventions are load-bearing, what was already tried and rejected.
2. **Map the affected module.** Routes, components, API handlers, database schema, environment variables. Not the whole repo. The blast radius of the thing you are about to touch.
3. **Identify the public interface that will change.** What do callers see today, and what will they see after? If nothing in the public interface changes, say so explicitly. That fact is what makes a refactor safe.
4. **Only then draft a plan.**

The most commonly skipped step is 1. Repo docs feel like overhead on a small ticket. They are exactly where the standing convention lives that makes your change fit or not fit.

## What you produce

The understand phase has a defined output. You write it down before you plan:

| Output | What it contains |
| --- | --- |
| Problem statement | One paragraph, plain language |
| Files likely to change | A short list, not a guess at the whole repo |
| Unknowns | Anything that could change scope |
| Preliminary risk tag | Low, Medium or High |

## Worked example: a role-switch bug across two repos

On the Portable Tenant role-switch incident (ticket 86eyb2hva, July 17 2026), a tenant clicked "Switch to Landlord" by mistake and could not go back. Mapping the module showed the problem was not in one place. The frontend header component called the role update immediately on click, with no confirmation. The backend role-selection handler only allowed one direction. And the role lived in two stores: a Firestore user field and the Auth custom claims.

None of that is visible from the ticket title. A change that only added a confirmation dialog would have shipped cleanly and left the one-way backend rule in place. The map is what exposed the second repo and the dual store before any code was written, and it is what fed the unknowns list.

## A practical tell

If you cannot name the file that owns the behaviour you are changing without searching for it a second time, you have not mapped the module yet. Go back to step 2.

## Checklist before you plan

- [ ] README, CLAUDE.md, CONTEXT.md and ADRs read, with anything relevant noted.
- [ ] Affected routes, components, handlers, schema and env vars listed.
- [ ] Public interface change described, or "no change" stated explicitly.
- [ ] Problem statement written in one paragraph.
- [ ] Unknowns listed, each on its own line.
- [ ] Preliminary risk tag set.

## Common mistakes

- **Skipping the repo docs on a "small" ticket.** The convention that breaks your change is usually written there.
- **Mapping the whole repo.** You lose a day and still miss the one handler that matters. Map the blast radius only.
- **Assuming one repo.** Behaviour that looks like a frontend bug often has a backend rule behind it. Check both before you scope.
- **Treating "no interface change" as obvious.** Say it out loud in the problem statement. A reviewer should be able to verify it.
- **Starting the plan with unknowns hidden.** Unknowns you do not list will not make it into the estimate (see the estimation lessons).""",
                },
                {
                    "title": 'The output artifact: what the understand phase must produce',
                    "duration": '10 min',
                    "body_md": """The understand phase is not done when you feel informed. It is done when you have written down four things:

- **A one-paragraph problem statement in plain language.** Plain means a founder could read it. If you cannot state the problem without a function name, you do not understand it yet — you have only located it.
- **The list of files likely to change.** "Likely" is honest; this list is allowed to be wrong, and comparing it to the real diff afterwards is one of the cheapest calibration exercises available.
- **Unknowns that could change scope.** Each on its own line. These carry forward into the triage comment and directly drive the estimate (§5.3): two or more unknowns doubles your upper bound.
- **A preliminary risk tag: Low / Medium / High.**

This artifact is small — usually under 200 words — and it is reused three times: it becomes the plan's problem triage, the ClickUp triage comment, and the first half of the PR description. Writing it once well saves writing it badly three times.

If the understand phase produces a problem statement that contradicts the ticket, stop and raise that before planning. A ticket describing the wrong root cause is the most expensive thing you can build faithfully.""",
                },
            ],
        },
        {
            "title": 'Module 2: Context and Documentation Gates',
            "lessons": [
                {
                    "title": 'The Context Gateway: search before you answer',
                    "duration": '12 min',
                    "body_md": """Before any implementation step, `context-gateway` runs. It queries, in rough order of cost:

- `MEMORY.md` and claude-mem — standing rules and project history.
- Gmail / Slack / ClickUp — client and team context.
- GitHub code and issues — the current state of the repo.
- Web search — framework and library facts.

The governing rule is blunt: **no plan is accepted from an empty context window.** If the gateway returns nothing, you do not proceed silently — you write "no prior context found" and continue with your assumptions stated explicitly, so the next reader knows which parts of the plan rest on evidence and which rest on inference.

The reason this is a gate rather than a suggestion is that the failure mode is invisible. An answer built from an empty context looks identical to an answer built from full context. Both are fluent. Only one of them knows that this exact bug was fixed six weeks ago and reverted for a reason.

Two classes of question the gateway is *especially* load-bearing on: anything about recency ("when did this stop working", "what was the last call") and anything client-facing. Both must be re-verified live, never answered from a stored snapshot — a memory file has no expiry date printed on it.""",
                },
                {
                    "title": 'Doc-check: validating against real documentation',
                    "duration": '12 min',
                    "body_md": """Doc-check is the step where you stop trusting memory. For every external dependency your planned change touches, you verify the implementation against live, official documentation. Recalled API knowledge is a starting point, never evidence.

## What gets checked

- **Package versions** from `package.json` and the lockfile. The installed version is the one that matters, not the latest.
- **Official docs** for every framework API, SDK method, or config key you are calling.
- **Local docs** (`CLAUDE.md`, `CONTEXT.md`, `docs/`) for internal conventions that override or narrow the library default.

This exists to catch a specific and very common defect: a plausible API that does not exist. Confidently named methods, options removed two majors ago, config keys that were renamed. These read as correct in a diff and fail at runtime.

The version check is the half people skip. Docs sites default to latest. Your lockfile does not. A method that is correct on the docs page and absent from your installed version is the same bug as an invented one.

## The procedure

1. List every external dependency the plan touches: libraries, SDKs, platform CLIs, config files.
2. For each, read the installed version from the lockfile.
3. Open the official docs at that version, or the nearest matching one.
4. Confirm each call, option and key you plan to use.
5. Check the local docs for a convention that narrows it.
6. Record a verdict and the doc URL (the next lesson covers the format).

## Worked example: a config claim made from a truncated read

On a Portable Tenant conversion audit, a claim was made that conversion env vars were missing from production. It came from a paged `vercel env ls` run against the wrong Vercel project. The CLI was linked to the staging project, not the production one, and the output paginated, so the grep missed rows. The vars were in fact all set.

The same discipline applies to doc-check. Two checks would have prevented it: confirm the project you are reading is the one you mean (`.vercel/project.json`), and pull the full authoritative data (`vercel env pull`, then grep the file) rather than reading a paged listing. A claim about configuration is only as good as the source you read it from.

| Check | Weak version | Strong version |
| --- | --- | --- |
| Env var present | Grep a paged list | Pull the full env, read the file |
| Which project | Assume the linked one | Confirm the project ID |
| API exists | Remember it | Open docs at the installed version |
| Convention | Guess from habit | Read `CLAUDE.md` and `docs/` |

## Checklist

- [ ] Every external dependency in the plan is listed.
- [ ] Installed versions read from the lockfile.
- [ ] Each API, method and config key confirmed in official docs.
- [ ] Local convention docs read for anything they narrow.
- [ ] Doc URL recorded per item.

## Common mistakes

- **Checking the docs site's latest version** while the lockfile pins an older one.
- **Trusting a method name because it sounds right.** Plausible is not confirmed.
- **Reading paged or truncated output as complete.** Pull the whole thing before claiming something is missing.
- **Verifying against the wrong project or environment.** Staging and production are different data.
- **Doing doc-check after the build.** A mismatch found in planning costs a paragraph. After the build it costs the build.""",
                },
                {
                    "title": 'Evidence and verdicts: Confirmed, Unverified, Contradicted',
                    "duration": '8 min',
                    "body_md": """Doc-check output is not prose. It is a verdict per item, with evidence. This lesson shows the format and what each verdict obliges you to do.

## The three parts of every item

- **Doc URL cited** for each external API touched.
- **Verdict**: `Confirmed`, `Unverified` or `Contradicted`.
- **Contradictions block implementation until resolved.**

## What each verdict means

| Verdict | Meaning | What you do next |
| --- | --- | --- |
| Confirmed | Authoritative docs say the code does what you plan | Proceed |
| Unverified | You could not find authoritative documentation | Treat as an unknown and feed it into the estimate |
| Contradicted | The docs say the planned behaviour cannot or should not work | Stop. Fix the plan, or document why the docs are wrong here |

`Unverified` is a legitimate verdict. Use it honestly. It means you could not find authoritative documentation, not that you decided it was probably fine. An `Unverified` item is an unknown, and unknowns feed the estimate (section 5.3). Two or more of them doubles the upper bound.

`Contradicted` is a hard stop. The resolution is either a corrected plan or a documented reason the docs are wrong for this case. Never a shrug and a merge.

## Procedure

1. Take the dependency list from the previous lesson.
2. For each item write one line: what you are calling, the doc URL, the verdict.
3. Move every `Unverified` item to the unknowns list in the plan.
4. Resolve every `Contradicted` item before any code is written.
5. Re-check any item whose version changed during the work.

## Worked example: a documented password that did not work

On Portable Tenant PR QA, the repo's own credentials document on the staging branch listed a password for the mock test accounts. Signing in with it returned `INVALID_LOGIN_CREDENTIALS`. That is a `Contradicted` item: the local doc claimed one thing and the live system said another.

The conflict was not settled by choosing which source sounded more official. It was settled by testing: sign in for real against the auth endpoint and look for an `idToken` in the response. A documented password is a claim. A returned token is proof. The correct credentials were then recorded, and the stale doc was flagged as wrong.

Notice what the verdict did. It stopped the QA run from proceeding on a broken assumption, and it produced a concrete action instead of a vague worry.

## The discipline that makes this cheap

Check while planning, not after building. A contradiction found during planning costs a paragraph. The same contradiction found after implementation costs the implementation.

## Checklist

- [ ] Every external API has a doc URL.
- [ ] Every item has exactly one verdict.
- [ ] `Unverified` items copied into the plan's unknowns.
- [ ] No `Contradicted` item remains open.
- [ ] Where docs conflict with live behaviour, you tested the live system.

## Common mistakes

- **Marking an item Confirmed from memory.** If you did not open a page, it is Unverified.
- **Hiding Unverified items** to keep the plan looking tidy. They are the reason the estimate has a range.
- **Merging past a Contradicted item** with "it will probably work". That is the hard stop the rule exists for.
- **Citing a docs home page** instead of the page for the call. A reviewer cannot check it.
- **Picking the more official-looking source** when two disagree. Test the live system instead.""",
                },
            ],
        },
        {
            "title": 'Module 3: Planning, Triage and Estimation',
            "lessons": [
                {
                    "title": 'What a plan must contain',
                    "duration": '12 min',
                    "body_md": """Every ticket gets a plan before any code is written. The plan has four parts, and each one exists to prevent a specific kind of failure later. This lesson walks through all four and how to fill them in.

## The four parts

**1. Problem triage**
- Symptom: what is broken or missing.
- Root cause: why it is happening.
- Blast radius: who and what is affected.
- Risk tag: Low, Medium or High.

**2. Approach**
- Public interface changes.
- Deep modules to introduce or modify.
- Tests to add or update.

**3. Time estimate**
- Sub-tasks with hours.
- Validation and reporting time included.
- Unknowns flagged where they could expand scope.

**4. Exit criteria**
- Tests pass.
- Argus audit passes.
- Deployed URL resolves and behaves correctly.
- ClickUp ticket updated.

## How to write it

1. Start from your understand-phase output (problem statement, files, unknowns).
2. Write the triage block. Force the root cause into one sentence.
3. Write the approach as interface changes and tests, not as a list of edits.
4. Break the work into sub-tasks and put hours on each.
5. Write the exit criteria last, as binary statements.
6. Get the plan approved before you start.

## Why exit criteria matter most

The exit criteria are the definition of done, agreed before the work. That is what stops "done" drifting to mean "the code is written." Three of the four criteria have nothing to do with writing code: the browser audit, the live URL, and the ticket update.

## Worked example: the role-switch fix

On the Portable Tenant role-switch incident, the symptom was a tenant stuck as a landlord. The root cause was three stacked defects: an immediate role change on click, a one-way rule in the backend handler, and no way to switch back. The blast radius was any renter who clicked the same menu item. A plan built on that triage did not say "fix the button." It listed the user-visible behaviour to change (ask "Are you sure?", allow switching back) and the tests that would prove it, and it noted the dual-store gotcha so the fix wrote both the database field and the auth claim.

| Plan part | Role-switch example |
| --- | --- |
| Symptom | Tenant cannot return to renter |
| Root cause | One-way role rule plus no confirmation |
| Blast radius | Any renter who clicks the switch |
| Approach | Confirm dialog, allow reverse switch, write both stores |
| Exit criteria | Tests green, browser audit clean, staging URL resolves, ticket updated |

## Checklist

- [ ] Symptom, root cause, blast radius and risk tag all filled in.
- [ ] Root cause is one sentence.
- [ ] Approach names interface changes and tests.
- [ ] Hours on every sub-task, including validation and reporting.
- [ ] Unknowns listed.
- [ ] Four exit criteria written and binary.

## Common mistakes

- **Writing a plan that is a to-do list of edits.** A plan states behaviour and tests, not keystrokes.
- **Leaving out validation and reporting time.** It is real work and it is the part juniors forget.
- **Vague exit criteria** such as "works well." Each one must be answerable yes or no.
- **Skipping the risk tag** because the ticket looks small.
- **Treating the plan as paperwork.** It is the contract you will be checked against at the end.""",
                },
                {
                    "title": 'Triage categories P0 to P3',
                    "duration": '8 min',
                    "body_md": """| Tag | Meaning | Example |
| --- | --- | --- |
| **P0 / Blocker** | Prod down, data loss, security breach. | Auth bypass, payment webhook unsigned. |
| **P1 / High** | Feature broken, user blocked, revenue at risk. | Checkout 500, onboarding loop. |
| **P2 / Medium** | Degraded experience, workaround exists. | Slow API, missing validation message. |
| **P3 / Low** | Cosmetic, tech debt, nice-to-have. | Copy tweak, unused import cleanup. |

The line that gets mis-drawn most often is P1 vs P2, and the test is the word **workaround**. If a user can still complete the job by another route, it is P2 no matter how annoying it is. If they cannot complete the job at all, it is P1 even if only a few users hit it.

P0 has a second property beyond severity: it suspends the normal flow. A P0 is the one case where read-only diagnosis runs immediately and the planning artifact is written alongside the fix rather than before it (see §10, Production Incident Response).

Tag honestly. Inflating a P2 to P1 to get attention costs you the ability to signal a real P1 later.""",
                },
                {
                    "title": 'The estimation baseline',
                    "duration": '14 min',
                    "body_md": """Engineers quote hours on every ticket. This lesson gives you the build-only baseline table and the rules around it. The next lesson adds the overhead that turns a build number into a committed one.

## Range internally, upper bound to the client

The estimate is a **range**, held internally. The **upper bound** is what the client is told. The range is for you and the team. The ceiling is the commitment.

## Build-only baseline by complexity

| Complexity | Scope | Build hours |
| --- | --- | --- |
| **Trivial** | Copy tweak, single config, mechanical rename. | 0.5 to 1h |
| **Small** | One isolated component or endpoint + its tests. | 1 to 3h |
| **Medium** | Cross-file feature, new API route + handler + tests. | 3 to 8h |
| **Large** | New module, schema change, data migration, multi-route flow. | 8 to 16h |
| **Spike** | Research / unknown-resolution. | Timeboxed 2h cap; re-estimate after. |

## How to produce an estimate

1. Finish the understand phase. Do not quote before it is complete.
2. Split the ticket into sub-tasks.
3. Classify each sub-task on the table above.
4. Sum the build hours as a range.
5. Add the non-build overhead (next lesson).
6. Round up, never down.
7. Quote the upper bound to the client.

## Spikes are not features

A spike exists to collapse unknowns into a real estimate and it delivers no user-visible change. Booking a spike and then quietly shipping the feature inside it destroys the calibration data the whole table depends on. If the spike turns up the answer, close it and open a real ticket.

## Two absolute rules

Never quote before the understand phase (section 2) is complete, and always round up. A number quoted early is a number you will be held to, derived from a system you had not yet read.

## Worked example: measure, do not model

On a large client brief (the PilotsLogAI instruction pack), a conventional per-feature hours model produced 813 to 1,098 hours. Cristiano Varriale pushed back on a figure of around 1,000 dev hours given the team's real pace. Merged-PR history from a comparable production repo showed the honest number was roughly 200 to 280 hours over 6 to 8 weeks, about a 4x overshoot. The lesson is not that the table is wrong. It is that any table should be checked against measured delivery. For big briefs, count merged PRs per day from git history first, then convert.

## Checklist

- [ ] Understand phase complete before any number is given.
- [ ] Each sub-task classified on the baseline table.
- [ ] Spikes timeboxed at 2h and kept separate from delivery.
- [ ] Estimate held as a range, upper bound chosen for the client.
- [ ] Rounded up.
- [ ] Overhead added (see next lesson).

## Common mistakes

- **Quoting in the first message** before reading the system. That number becomes a commitment.
- **Quoting a single number** as if it were certain. Keep the range internally.
- **Hiding a feature inside a spike.** It corrupts your own data.
- **Rounding down** to look competitive. You will pay the difference in unbilled hours.
- **Trusting a model over measurement** on large briefs. Check against merged-PR throughput.""",
                },
                {
                    "title": 'Non-build overhead and the unknown-doubling rule',
                    "duration": '12 min',
                    "body_md": """Build hours are not the estimate. The work around the build is not optional, and it is where juniors underestimate. This lesson covers the four overhead items, the unknown-doubling rule, and where the number gets recorded.

## The overhead you always add

| Overhead | Amount |
| --- | --- |
| Unit + integration + e2e test authoring | About 30% of build |
| Argus browser validation + screenshots | About 1h per changed screen |
| ClickUp ticket + triage comment + status comments | About 0.5h |
| Deploy + post-deploy resolution loops (section 11) | About 1h |

So a "Small" 2h build becomes about **4h committed**. That doubling is the normal case, not a padded one.

## Worked calculation

Take a Small ticket with a 2h build that changes one screen:

1. Build: 2h.
2. Tests at about 30%: 0.6h.
3. Browser validation for one screen: 1h.
4. Ticket and comments: 0.5h.
5. Deploy and loops: 1h.
6. Total: 5.1h. Round up and quote the upper bound.

If a second screen changes, add another hour of validation. That is the kind of line item that is easy to forget and expensive to absorb.

## Unknown handling

- List every unknown on its own line in the triage comment.
- **Two or more unknowns, or an unfamiliar module, double the upper bound** and flag the ticket estimate-conditional.

The unknowns come from two places: the unknowns list in your understand phase, and any `Unverified` item from doc-check.

## Recording the estimate

Set the ClickUp `time_estimate` field (milliseconds = hours x 3,600,000) and repeat the number in the description text, so the client reads it without opening the task. For example, 5 hours is 18,000,000 ms.

## Where billing placement matters

Billing-relevant estimates belong on the list the engagement actually bills from. On Portable Tenant that is the Support Sprints folder, not the dev folder. A correct estimate on the wrong list is an uninvoiced hour.

## The fixed-price caveat

On **fixed-price** client-visible boards, hours do not go on the ticket at all. An estimate on a fixed-fee ticket is not a status, it is a bill. Check which commercial model the engagement uses before you write the number anywhere the client can see it. The client-board course covers the full argument.

## Checklist

- [ ] Build hours estimated and classified.
- [ ] Test authoring added (about 30% of build).
- [ ] Validation hours added per changed screen.
- [ ] Ticket and comment time added (0.5h).
- [ ] Deploy and loop time added (1h).
- [ ] Unknowns listed one per line; doubled if two or more.
- [ ] `time_estimate` set in milliseconds and number repeated in the description.
- [ ] Checked whether the board is fixed-price before showing hours.

## Common mistakes

- **Quoting build hours as the whole estimate.** The overhead is where the real time goes.
- **Forgetting that validation is per changed screen.** Three screens means three hours.
- **Not doubling for unknowns.** If you cannot list the unknowns, you have not looked hard enough.
- **Setting the field but not the description** (or the reverse). Both, every time.
- **Putting hours on a fixed-price ticket.** It reads as a bill.""",
                },
            ],
        },
        {
            "title": 'Module 4: Test-Driven Delivery',
            "lessons": [
                {
                    "title": 'Vertical slices, not horizontal batches',
                    "duration": '12 min',
                    "body_md": """The loop is red-green-refactor, run once per behaviour. The word that matters is "vertical". This lesson explains why batching tests first feels like TDD and is not, and gives you a way to tell which one you are doing.

## The loop

```
RED      → write one test for one behavior → test fails
GREEN    → write minimal code to pass      → test passes
REFACTOR → clean up while green
```

Then repeat for the next behaviour. **Never write all the tests before any implementation.**

## Why horizontal batches fail

The horizontal version (write the whole test suite, then write the whole feature) produces a suite authored against an imagined design. The first real implementation decision invalidates a batch of tests at once, and the pressure at that moment is to edit the tests to match the code. That is the exact inversion TDD exists to prevent. Tests written in bulk end up checking the shape of things (data structures, signatures) rather than behaviour a user would notice.

The vertical version keeps the feedback loop short enough that a wrong design assumption costs one test, caught in minutes.

| | Horizontal | Vertical |
| --- | --- | --- |
| Order | All tests, then all code | One test, one change, repeat |
| Tests describe | Imagined design | What you just learned |
| Cost of a wrong assumption | A batch of tests | One test |
| Pressure | Edit tests to fit code | Fix the code |

## Procedure

1. List the behaviours the ticket needs, as sentences a user would recognise.
2. Pick the first one. Write one failing test through the public interface.
3. Run it and watch it fail for the right reason.
4. Write the minimum code to pass.
5. Refactor while green.
6. Pick the next behaviour and repeat.

## Worked example: a green local run that was not green

On a Portable Tenant frontend PR, only the targeted jest file was run before pushing. It passed. The first push still failed CI and both Vercel builds on a prettier line-wrap error the targeted run never touched. The fix became a standing rule: run the full `npm run ci` (type-check, lint and the full test run with coverage) before pushing. The same logic as vertical slices applies. A narrow green signal is useful during the loop, but "done" needs the whole suite, and a later PR showed that coverage runs can even expose timing races a plain run hides.

## A useful check

At any moment during the work you should be at most one small edit away from a green suite. If you have been red for an hour, you are batching.

## Checklist

- [ ] Behaviours listed as user-visible sentences.
- [ ] One failing test written before each piece of code.
- [ ] Tests go through the public interface.
- [ ] Refactoring only happens while green.
- [ ] Full suite and build run before the PR is opened.

## Common mistakes

- **Writing every test up front** and calling it test-first.
- **Editing a test to match the code** when it fails. Stop and ask which one is wrong.
- **Skipping the failing step.** A test that never failed has not been shown to detect anything.
- **Refactoring while red.** You cannot tell what broke.
- **Trusting a targeted green run** as proof the PR is ready.""",
                },
                {
                    "title": 'The three test layers',
                    "duration": '12 min',
                    "body_md": """Every feature ships with three layers of tests, all in the same PR. This lesson defines each layer, what it catches, and why the middle one earns the most on client work.

## The layers

1. **Unit tests**: verify a single function or component through its public interface. Testing through the public interface is the constraint that matters. A unit test reaching into internals breaks every time you refactor, which trains the team to distrust the suite.
2. **Integration tests**: prove a value or event survives to the API or client boundary, using the cleanest mockable seam. This layer catches the defect class where every unit is individually correct and the wiring between them is not.
3. **End-to-end tests**: exercise real user paths in a browser, with Argus or Chrome DevTools MCP.

| Layer | Catches | Typical cost |
| --- | --- | --- |
| Unit | Logic errors in one piece | Fast, cheap |
| Integration | Values lost between pieces | Moderate |
| End-to-end | Broken user paths | Slowest, fewest |

## Why "in the same PR"

Tests deferred to a follow-up ticket are tests that do not exist. The follow-up gets deprioritised the moment the feature looks like it works. The PR is where the three layers are checked together.

## Procedure

1. For each behaviour in the plan, write the unit test first (see the vertical slices lesson).
2. Identify the boundary the new value must cross (API response, event, client prop). Choose the cleanest seam to mock.
3. Write the integration test that proves the value arrives at that boundary.
4. Write one end-to-end path that a real user would walk.
5. Run all three layers together before opening the PR.

## Worked example: a correct value that vanished

The most expensive production bugs are rarely a broken function. They are a correct value that stops existing somewhere between the handler and the screen. The Portable Tenant role-switch incident is a clean case. The role was correct in one store and wrong in the other: it lived both as a Firestore field and as an Auth custom claim, and the middleware read the claim. A unit test on the handler could pass while the user still saw the wrong dashboard. Only a test that follows the role from the write through to what the client receives would have caught the mismatch. That is the integration layer.

On that kind of ticket, the test list looks like this:

- Unit: the role-selection function allows the reverse switch.
- Integration: after the switch, both the field and the claim reflect the new role at the API boundary.
- End-to-end: a staging user clicks switch, confirms, and lands on the correct dashboard.

## Checklist

- [ ] At least one unit test per changed unit or component.
- [ ] An integration test proves the new behaviour survives to the boundary.
- [ ] An end-to-end path covers the real user journey.
- [ ] All three layers are in this PR.
- [ ] Unit tests use the public interface only.

## Common mistakes

- **Only unit tests.** Every unit is green and the feature is still broken.
- **Mocking internal collaborators** in the integration test, so nothing is actually integrated.
- **Deferring the end-to-end test** to a later ticket.
- **Reaching into private functions** in unit tests, then rewriting them on every refactor.
- **Counting coverage percentage as proof.** Coverage shows lines ran, not that the right value arrived.""",
                },
                {
                    "title": 'The merge gate, and the fake-mirror trap',
                    "duration": '12 min',
                    "body_md": """A feature is not done when it renders. Before merge:

- [ ] Unit test covers the changed unit or component.
- [ ] Integration test proves the new behaviour survives to the boundary.
- [ ] Full existing suite re-run is green.
- [ ] Build passes (`npm run build`, `tsc --noEmit`, or repo equivalent).

The third box is the one that gets skipped under time pressure, and it is the one that catches regressions. Your new tests passing tells you your new code does what you intended. Only the full suite tells you it did not break something else.

**The fake-mirror trap.** The most dangerous test is one that re-implements the logic it is testing inside the test file, then asserts the two copies agree. It is always green, it survives any refactor, and it proves nothing — a bug written into the implementation gets faithfully mirrored into the test. A test must exercise the *real* module under test through its real interface. If your test file contains a second copy of the algorithm, delete it and start again.

A related tell: a green suite measured against an uncommitted file. If the numbers were produced from a working tree that never landed, they are not evidence about the branch.""",
                },
            ],
        },
        {
            "title": 'Module 5: Browser Validation with Argus',
            "lessons": [
                {
                    "title": 'Preconditions for a valid Argus run',
                    "duration": '10 min',
                    "body_md": 'Argus validates that the deployed app actually works in a browser. A run only counts as evidence if three preconditions hold. This lesson sets them up and shows how to confirm they are true before you trust a clean report.\n\n## The three preconditions\n\n- **Node 22 active.**\n- **Chrome launched with remote debugging:**\n\n```bash\n/Applications/Google\\ Chrome.app/Contents/MacOS/Google\\ Chrome \\\n  --remote-debugging-port=9222 \\\n  --no-first-run --no-default-browser-check \\\n  --user-data-dir=/tmp/chrome-argus \\\n  --window-size=1280,800\n```\n\n- **Target URL known**: Vercel preview, staging, or production.\n\n## Why the details matter\n\nThe dedicated `--user-data-dir` is not cosmetic. Running against your normal profile means running with your extensions, your logged-in sessions and your cached state, none of which a real user has. A pass under those conditions is not evidence.\n\nNode 22 matters for the same reason. On Portable Tenant QA work, a shell that fell back to an older default Node could not even parse the jest config, so the run either errored or silently did nothing. Switch with `nvm use 22` in the same command, because nvm does not persist across separate shell calls.\n\n## Setup procedure\n\n1. Run `nvm use 22` and confirm with `node -v`.\n2. Quit any Chrome already running on the debugging port, or use a fresh profile directory.\n3. Launch Chrome with the flags above. Do not use headless mode for screenshot work.\n4. Confirm the port is listening (for example, request `http://localhost:9222/json/version`).\n5. Write down the target URL: preview, staging or production.\n6. Only then start the run.\n\n## The stale-session trap\n\nIf Chrome was already running without the flag, the port will not be listening and the tooling can silently attach to nothing. A run that never loaded the page reports no errors, which looks exactly like success. Confirm the connection before trusting a clean report.\n\n## Worked example: a QA suite on Portable Tenant PRs\n\nThe Portable Tenant PR QA flow uses exactly this setup: Node 22, a Chrome instance on port 9222 with its own profile directory, and known staging test accounts. If the screenshot tool hangs, the recovery is to kill that Chrome profile and relaunch with a fresh user-data-dir rather than keep retrying. And before handing anyone credentials, sign in once for real and confirm a token comes back. Each step exists because a skipped one produced a report that looked fine and proved nothing.\n\n| Precondition | How to confirm |\n| --- | --- |\n| Node 22 | `node -v` shows v22 |\n| Debug port live | `/json/version` responds on 9222 |\n| Clean profile | `--user-data-dir` points to a fresh directory |\n| Target known | URL written down and reachable |\n\n## Checklist\n\n- [ ] Node 22 confirmed in the same shell that runs the audit.\n- [ ] Chrome launched with the debugging flags and a dedicated profile.\n- [ ] Debug port responds before the run.\n- [ ] Target URL written down.\n- [ ] Test account sign-in proven with a real login.\n\n## Common mistakes\n\n- **Using your daily Chrome profile.** Extensions and cached sessions make the pass meaningless.\n- **Assuming the port is listening.** Check it.\n- **Trusting a report with zero findings** without confirming the page loaded.\n- **Running headless for screenshots.** The captures can hang or be blank.\n- **Running under an old default Node** and reading the silent failure as success.',
                },
                {
                    "title": 'The five validation runs and when each applies',
                    "duration": '12 min',
                    "body_md": """Argus gives you five kinds of run. Knowing which to use, and when, keeps validation proportionate: one fast check every time, heavier ones when the change warrants them.

## The five runs

| Audit | Purpose | When |
| --- | --- | --- |
| `argus_audit(url)` | Fast smoke: JS errors, 4xx/5xx, CORS, slow APIs. | Every deploy. |
| `argus_audit_full(url)` | Lighthouse, responsive layout, memory leaks, hover regressions. | Staging and prod. |
| `argus_visual_diff(url)` | Pixel baseline comparison for changed screens. | After UI changes. |
| `argus_pr_validate(prUrl)` | Diff-targeted route audit. | PRs with `ARGUS_SOURCE_DIR` set. |
| Chrome DevTools MCP | Scripted login, navigation, screenshots, element checks. | Functional flows. |

`argus_audit` is the one that runs unconditionally. The others are triggered by what changed: touched UI gets a visual diff, touched flows get a scripted DevTools run, anything reaching staging or production gets the full audit.

## Choosing runs: a short procedure

1. Run `argus_audit` on every deploy, no exceptions.
2. Did the change touch UI? Add `argus_visual_diff` on each changed screen.
3. Did the change touch a user flow (login, checkout, onboarding)? Add a scripted Chrome DevTools run.
4. Is the target staging or production? Add `argus_audit_full`.
5. Is it a PR with `ARGUS_SOURCE_DIR` set? Add `argus_pr_validate` to find which routes the diff can affect.

## The pairing that catches the most

`argus_pr_validate` plus a scripted DevTools flow. The first tells you which routes the diff can affect. The second proves a human can still complete the job on them.

## Worked example: the Portable Tenant PR QA flow

Portable Tenant PR QA uses this layered pattern. A scripted flow logs in with known staging accounts (renter, landlord, admin), navigates to the exact screens the PR changed, screenshots each, and asserts the expected elements and copy. A separate audit mode runs Argus for a baseline smoke scan. The two are kept distinct on purpose: the functional script answers "can a user still do the job," and the audit answers "is anything on the page erroring."

| Change type | Runs to use |
| --- | --- |
| Copy tweak on one screen | audit, visual diff on that screen |
| New flow (for example role switch) | audit, scripted DevTools flow, visual diff |
| Staging promotion | audit, full audit, scripted flow on core paths |
| Backend-only fix | audit, scripted flow that exercises the endpoint |

## Checklist

- [ ] `argus_audit` run on this deploy.
- [ ] Visual diff run on each changed screen.
- [ ] Scripted DevTools flow run for any changed user path.
- [ ] Full audit run if the target is staging or production.
- [ ] Results attached to the ticket.

## Common mistakes

- **Running only the smoke audit** on a UI change. It will not tell you the layout moved.
- **Running only visual diffs** on a flow change. Pixels can match while the flow is broken.
- **Skipping the full audit on staging.** Responsive and memory issues show up there.
- **Treating `argus_pr_validate` as a replacement for a flow test.** It finds routes, not completed journeys.
- **Over-running everything on a trivial change.** Match the run to the change.""",
                },
                {
                    "title": 'The screenshot requirement',
                    "duration": '8 min',
                    "body_md": """Every changed screen gets a screenshot saved to `reports/argus/<timestamp>/screenshots/`. The requirement is not that a screenshot exists. It is that the screenshot proves something. This lesson shows what counts and the ways headless capture quietly lies.

## The rule

The screenshot must **show the expected UI element or copy**. A missing element is a failure, not a rendering quirk to be explained away. Backend configuration naming a feature is not evidence the UI delivers it.

## Where headless verification lies

Each of these produces a clean-looking result:

- A `#anchor` in the URL does not scroll a headless page, so the section you meant to capture is off-screen and the capture is of the hero.
- `networkidle` never fires on a page with a persistent embed or socket, so the capture happens on a timeout with the page half built.
- Scroll-reveal animations read as blank because nothing triggered them.
- Production CSS and JS are hashed and client-rendered, so a `curl` of the HTML proves nothing about what a user sees.

## Procedure

1. Before capture, write down the element or copy the screen must show.
2. Open the page in the real browser from your Argus setup.
3. Scroll or interact so the target element is actually on screen and revealed.
4. Capture the full height, not just the first viewport.
5. Save under `reports/argus/<timestamp>/screenshots/`.
6. Look at the image and confirm the expected element is visible. If not, the screen fails.
7. Attach it to the ticket status comment.

## Worked example: claims that came from a command, not the browser

On Portable Tenant work there were two cases of stating something from a command instead of the live page. One was a claim that a deploy would be blocked, made from a local type-check without ever opening Vercel, when production was in fact deploying green. The other was a claim that env vars were missing, made from a paged listing against the wrong project. Both were corrected by looking at the real system. The screenshot rule is the UI version of the same habit: verify the specific thing in the real place a user would see it.

| Weak evidence | Strong evidence |
| --- | --- |
| `curl` of the HTML | Screenshot of the rendered page |
| Hero-only capture | Capture of the changed section |
| "Page loaded" | Expected element visible in the image |
| Config says feature on | Feature visible and usable in the browser |

## Checklist

- [ ] Expected element or copy written down before capture.
- [ ] Capture taken in a real browser, full height.
- [ ] Target element scrolled into view and revealed.
- [ ] Saved under the dated `reports/argus` path.
- [ ] Image inspected, element visible.
- [ ] Attached to the ticket.

## Common mistakes

- **Saving a screenshot of the wrong section** because an anchor did not scroll.
- **Capturing before animations run**, then reading the blank area as a layout bug.
- **Waiting on `networkidle`** on a page with a live embed.
- **Accepting a missing element** as a quirk. It fails the screen.
- **Treating `curl` output as proof** of what users see.""",
                },
            ],
        },
        {
            "title": 'Module 6: Client-Safe Communication',
            "lessons": [
                {
                    "title": 'Secrets and credentials',
                    "duration": '10 min',
                    "body_md": 'Varritech engineers touch client systems, inboxes, ad accounts and production data. The default posture is that every outward action is reversible-by-review until the client approves it. This lesson covers the rules for secrets specifically and what to do when one leaks.\n\n## The rules\n\n- **Never paste API keys, tokens or passwords into chat, tickets or PR descriptions.** If a secret lands in chat, write it to a gitignored `.env` immediately and flag it for rotation. Chat transcripts leak. The rotation flag is not optional politeness, it is the actual remediation.\n- **Never commit `.env`.** PRs run in their own worktree. No AI co-author line in commits.\n- **No password resets without explicit client approval.** A reset is an outward, user-visible action on a system you do not own.\n\nOne format rule follows from the same logic: credential handover documents go out as plain `.txt`, never `.md`. Markdown gets rendered, previewed and auto-linked by tools along the way, which puts the contents in more places than you intended.\n\n## If a secret lands in chat\n\n1. Stop and do not repeat it back into the conversation.\n2. Write it to a gitignored `.env` (or a plain `.txt` for a handover).\n3. Confirm `.env` is in `.gitignore` before any commit.\n4. Flag the secret for rotation. Treat it as compromised by exposure.\n5. Note in the ticket that rotation is pending, without including the value.\n\n## Worked example: a token pasted to unblock a build\n\nDuring an AI sales-demo build, a live SMS provider account SID and auth token were pasted directly into chat to unblock an OTP step. Conversation transcripts are logged, so that is real exposure even though the destination file was gitignored. The standing rule that came out of it: write the value to a gitignored `.env`, and flag it for rotation. The same exposure applies in reverse. Printing a secret back into chat, even one just generated, lands it in the same logged transcript. Creating a key and echoing it on request is the same mistake as pasting one.\n\n| Situation | Right action |\n| --- | --- |\n| User pastes a token in chat | Write to `.env`, flag rotation |\n| You generate a key | Save to a `.txt` or `.env`, do not print it |\n| Need to share credentials | Plain `.txt`, never `.md` |\n| Client asks for a password reset | Get explicit approval first |\n\n## The test\n\nWould you be comfortable with it appearing in a support ticket six months from now? Transcripts outlive the conversation.\n\n## Checklist\n\n- [ ] No keys, tokens or passwords in chat, tickets or PR text.\n- [ ] `.env` is gitignored and never staged.\n- [ ] Any leaked secret flagged for rotation.\n- [ ] Handover documents are plain `.txt`.\n- [ ] No password reset without written client approval.\n- [ ] No AI co-author line in the commit.\n\n## Common mistakes\n\n- **Treating a gitignored file as the end of the problem.** The chat copy still exists.\n- **Printing a freshly generated key** to be helpful.\n- **Sending credentials as markdown**, which tools preview and link.\n- **Resetting a password to "just fix it"** without approval.\n- **Skipping rotation** because the secret "was only in a private chat."',
                },
                {
                    "title": 'Outward actions require approval',
                    "duration": '12 min',
                    "body_md": """Emails, production deploys, ad spend changes and PR merges are **outward actions**. The client merges PRs; engineers open them against the correct branch — on Portable Tenant, backend goes to `staging`, never `main`.

The vocabulary matters here because it is routinely misread:

- **"Draft a response"** means a real Gmail *draft*, never sent. Look the recipient up in Gmail or Apollo first rather than asking. Updating a draft means create-new-and-delete-old — a second draft in the same thread quotes the first.
- **"Reopen" / "open it" / "review it"** means show the artifact for review. It does not mean approval to send.
- **Apply client-requested edits to a client asset *before* sending it for review.** Never send a draft you already know is stale; the client should not have to re-raise a change they already asked for.

The underlying principle: approval in one context does not extend to the next. A client approving one email is not a standing grant to send emails. A client approving a staging deploy is not approval to promote to production.

Where an action is hard to reverse or outward-facing and you are unsure, the cost of asking is a message. The cost of not asking is a client's inbox.""",
                },
                {
                    "title": 'Outreach, sales comms and incident tone',
                    "duration": '12 min',
                    "body_md": """This lesson covers two kinds of writing that go to people outside the team: outreach and sales messages, and incident communication. Both have fixed rules, and in incidents the order of the message is the whole technique.

## Outreach and sales comms

- No price in cold outreach. No placeholder URLs. Cold outreach is **plain text, no em-dashes**; branded HTML is warm-sales-only.
- Founder replies are written in Cristiano's voice with his real bordered-table signature, and they stay drafts.
- Client comms are short, split into separate messages, one topic each. Quote hours, not vague effort.

Hours in a client message mean a real number with the parts behind it. "Doable" or "small change" is not an answer. State the task and the total, for example a list of parts with hours each, and stop there.

## Incident tone: five rules in order

1. **Answer the data-safety fear first**, under its own heading, before any mechanism. "Yes, the data is safe," then the evidence.
2. **Specific verification beats vague reassurance.** "Checked a sample of live renter accounts" builds trust. "Everything looks fine" creates doubt, because it is exactly what someone who had not checked would also say.
3. **Severity in business terms**: "locked out of his dashboard", not "400 response".
4. **Never blame a person or vendor in writing.** State status, next action, and time.
5. **Keep every fact the client already stated.** Do not drop detail to smooth the message. A client who told you something and does not see it reflected concludes you were not listening.

## Procedure for an incident message

1. Open with the data-safety answer and the evidence behind it.
2. State who was affected and how you know.
3. State status in plain words and the one action the affected person must take.
4. Explain the cause in everyday language, not mechanism.
5. Give the next action and a time.
6. Reread against the client's own earlier messages to confirm nothing they said was dropped.

## Worked example: the role-switch ticket

On the Portable Tenant role-switch incident (ticket 86eyb2hva), a first draft opened with the root cause pointing at specific files. Cristiano's correction was that it should not be so technical because the client reads the board. The rewrite led with a plain summary and a heading that answered "is the data safe?" with a yes and the evidence (a field-by-field comparison against current standing accounts). It described severity as a tenant locked out of a dashboard, explained the cause with a metaphor (a one-way door), and moved the technical detail below a separator instead of deleting it.

| Instead of | Write |
| --- | --- |
| "Everything looks fine" | "Checked a sample of live renter accounts" |
| "400 response" | "Locked out of his dashboard" |
| "The vendor broke it" | Status, next action, time |
| "Doable, quote to follow" | The task and its hours |

## Checklist

- [ ] Cold outreach: no price, no placeholder URL, plain text.
- [ ] Founder reply written as a draft, never sent without a go.
- [ ] Hours quoted with parts, not "doable".
- [ ] Incident message opens with the data-safety answer.
- [ ] Verification described specifically.
- [ ] No blame on a person or vendor.
- [ ] Every client-stated fact still present.

## Common mistakes

- **Leading with the mechanism** when the client is afraid for their data.
- **Smoothing the message** by dropping details the client gave you.
- **Putting a price in a cold email.**
- **Sending a draft** that was only meant for review.
- **Using error codes** where a business description belongs.""",
                },
            ],
        },
        {
            "title": 'Module 7: ClickUp Reporting',
            "lessons": [
                {
                    "title": 'Ticket creation in the house format',
                    "duration": '10 min',
                    "body_md": """Every ticket is created in the correct list, in the house format. The format exists so that a ticket is an actionable record, not a placeholder. This lesson walks through each field and the common failures.

## The fields

- **Title**: verb-first, completing the sentence "This ticket will...". "Fix the thing" fails this. "Stop the role selector from locking after first save" passes.
- **Body**: the type-specific template: feature, bug, chore or spike.
- **Acceptance criteria**: 3 to 8 **binary** Given/When/Then bullets. Binary means a reader can answer yes or no without judgement. "Works well on mobile" is not acceptance criteria.
- **Priority / estimate / status** set from the list's real values, not invented ones.
- **Triage comment** posted immediately after creation.

## Creation procedure

1. Pick the correct list. Check billing placement before you create.
2. Write the title and test it against "This ticket will...".
3. Choose the template that matches the type.
4. Write 3 to 8 Given/When/Then criteria. Make each one answerable yes or no.
5. Set priority, estimate and status using the values that exist in that list.
6. Post the triage comment straight away (next lesson has the template).

## Example criteria

| Weak | Binary |
| --- | --- |
| Works well on mobile | Given a 375px wide screen, when the page loads, then no horizontal scroll appears |
| Role switching is safer | Given a renter, when they click Switch to Landlord, then a confirmation dialog appears before any change |
| Errors are handled | Given a failed save, when the request returns an error, then the user sees a retry message and their input is kept |

## Why the immediate triage comment matters

It turns a ticket from a title into a record. A ticket created without one is a placeholder that the next reader, often you three weeks later, cannot act on.

## Worked example: placing an estimate on the right list

Billing-relevant estimates belong on the list the engagement actually bills from. On Portable Tenant that is the Support Sprints folder, not the dev folder. A correct estimate on the wrong list is an uninvoiced hour. Related: on the role-switch incident, the client-visible ticket carried a permanent-fix estimate, set on the task field and repeated in the description, so the founder could read it without opening anything else. When you create a ticket, decide the list first, because everything downstream (estimate, status values, who sees it) depends on it.

## Checklist

- [ ] Correct list chosen, with billing placement checked.
- [ ] Title is verb-first and completes "This ticket will...".
- [ ] Correct type template used.
- [ ] 3 to 8 acceptance criteria, each binary.
- [ ] Priority, estimate and status use real list values.
- [ ] Triage comment posted immediately.

## Common mistakes

- **A noun-phrase title** ("Role bug") that does not say what will happen.
- **Fuzzy acceptance criteria** that two people would judge differently.
- **Inventing a status or priority** the list does not have.
- **Creating the ticket and walking away** without the triage comment.
- **Putting the estimate on the wrong list**, so it never reaches an invoice.""",
                },
                {
                    "title": 'The triage comment template',
                    "duration": '8 min',
                    "body_md": """The triage comment is posted straight after ticket creation. It is a short, fixed-format record of what you found and what happens next. This lesson gives the template and explains the two fields that matter most.

## The template

```
Triage: <P0/P1/P2/P3> | <risk tag>

Symptom: <one sentence>
Root cause: <one sentence>
Blast radius: <users / modules / revenue>
Plan: <high-level approach>
Time estimate: <hours> | <unknowns that could expand>

Next update: <when>
```

## The priority tags

| Tag | Meaning | Example |
| --- | --- | --- |
| P0 / Blocker | Prod down, data loss, security breach | Auth bypass, unsigned payment webhook |
| P1 / High | Feature broken, user blocked, revenue at risk | Checkout 500, onboarding loop |
| P2 / Medium | Degraded experience, workaround exists | Slow API, missing validation message |
| P3 / Low | Cosmetic, tech debt, nice-to-have | Copy tweak, unused import |

## How to fill it in

1. Set the priority from the table, then the risk tag from your understand phase.
2. Write the symptom as one sentence a user would recognise.
3. Write the root cause as one sentence. If it needs three, keep investigating.
4. State the blast radius in users, modules or revenue.
5. Summarise the plan in a line, then the hours and the unknowns that could move them.
6. End with a date for the next update, and keep it.

## Two fields carry the weight

**Root cause in one sentence.** If it takes three, you are still describing symptoms. The one-sentence constraint is a diagnostic on your own understanding, not a formatting preference.

**Next update: when.** This stops a ticket going quiet. A stakeholder who knows the next update lands Thursday does not chase on Tuesday. A stakeholder with no date chases continuously, and every chase costs you a context switch.

The unknowns listed against the estimate are the same unknowns from the estimation lessons. They justify the number, and they are what you point at if the number moves.

## Worked example: the role-switch triage

For the Portable Tenant role-switch incident, a triage comment would read in this shape. Symptom: a tenant clicked "Switch to Landlord" and cannot get back. Root cause: the role change fires on click with no confirmation, and the backend only allows the change one way. Blast radius: any renter who uses that menu item. Plan: add a confirmation, allow the reverse switch, write both the database field and the auth claim. The estimate carries its unknowns. Because the role lives in two stores, that gotcha belongs in the plan line. That comment is the technical record. The founder-facing story goes in a separate client comment.

## Checklist

- [ ] Priority and risk tag set.
- [ ] Symptom is one sentence.
- [ ] Root cause is one sentence.
- [ ] Blast radius names users, modules or revenue.
- [ ] Estimate lists its unknowns.
- [ ] A real "next update" date is written, and you keep it.

## Common mistakes

- **A root cause that reads like three symptoms.**
- **"Next update: soon."** Give a date or a trigger.
- **Leaving unknowns off the estimate**, so a changed number looks like a surprise.
- **Mixing the client story into the technical record.** Keep two comments.
- **Posting the comment hours later.** Do it immediately after creation.""",
                },
                {
                    "title": 'Status comments through the lifecycle',
                    "duration": '8 min',
                    "body_md": """Every meaningful state change gets a plain-language comment. They are short and follow a pattern. This lesson gives the sequence, what each comment says, and how many is the right number.

## The sequence

| State change | Comment |
| --- | --- |
| Investigation complete | The triage comment |
| Plan approved | "Implementation started, targeting `<URL or branch>`." |
| Tests green | "Unit + integration tests pass; Argus run next." |
| Argus clean | "Browser validation passed; ready for deploy." |
| Deployed | "Live at `<URL>`; monitoring for 30 minutes." |
| Failure | A retry comment with root cause and next action |

## Procedure

1. After each state change, post the matching comment straight away.
2. Name the real target: the branch, the preview URL or the live URL.
3. If something fails, post the failure comment before you retry. Include what failed, the root cause and the next action.
4. After a deploy, do not close the ticket until the monitoring window ends.
5. On a client-visible board, write the comment in plain language.

## The failure comment

This is the one people avoid writing, and it is the most valuable one in the list. A ticket that shows a failure, a diagnosis and a retry reads as controlled work. A ticket that goes silent for two days and then says "done" reads as luck.

## What they are not

They are not activity logs. Six comments across a ticket's life is a healthy record. Twenty is proof-of-work performance, and it trains the reader to stop opening notifications from you.

## Worked example: a build that failed after "pushed"

On a Scalewright PR, the push landed and the PR body noted a required migration, but the Vercel build failed on ESLint errors. Nobody noticed until a person said the deploy had failed. Local type-check and targeted tests had passed, but the Vercel build runs ESLint with stricter rules. The standing fix is to monitor the deployment until it reports Ready or Error, and only then say "deployed". In comment terms: "Live at the URL; monitoring for 30 minutes" is only true after the status is Ready and the URL returns the expected content. If the build errors, the right comment is the failure one, with the log's root cause and the retry plan.

A related incident: PRs merged back-to-back without waiting for the build check, where one carried a TypeScript error. The merged code never deployed, and the failure was found by a person, not by the ticket.

## Checklist

- [ ] Comment posted at each lifecycle state change.
- [ ] Each comment names a real branch or URL.
- [ ] Failures get a comment with root cause and next action.
- [ ] "Deployed" is only posted after the build is Ready.
- [ ] Wording is plain on client-visible boards.
- [ ] Total comments stay near six, not twenty.

## Common mistakes

- **Going silent after a failure** and reappearing with "done".
- **Posting "deployed" on push**, before the build finishes.
- **Writing a running log** of every small action.
- **Using internal jargon** on a board the client reads.
- **Forgetting the monitoring window** after the live comment.""",
                },
                {
                    "title": '§9.4 — the client-visible plain-language format',
                    "duration": '16 min',
                    "body_md": """When a non-technical founder reads the board, the description is written **for them**. Technical detail is demoted, never deleted. One ticket serves two readers.

Section order — it answers the founder's questions in the order they actually ask them:

1. **SUMMARY** — what happened, plain words, dated. Name the affected user like a person ("a tenant (Joseph P.)"), not an email address.
2. **WHO WAS AFFECTED** — scope. State explicitly that no one else is impacted *and how you know*.
3. **IS THE DATA SAFE?** — the fear, answered directly under its own heading. "Yes" first, then evidence ("compared field-for-field against current standing accounts — identical").
4. **STATUS** — RESOLVED / IN PROGRESS in caps, with a timeframe, plus the single action the affected user must take.
5. **WHY IT HAPPENED (plain language)** — metaphor over mechanism. "Shipped as a one-way door", not "conditional ratchet in `selectUserRole`".
6. **PERMANENT FIX (this ticket — estimated Xh)** — numbered items stated as user-visible behaviour ("Ask 'Are you sure?'"), with the estimate and the review path.
7. `———` separator, then **DEV NOTES (technical)** — compact `file:line` pointers, storage gotchas, ship order.

**Rules:** no file paths, function names, HTTP codes or store names above the separator. Severity in business terms. Keep every fact the founder already stated. The estimate goes on the ClickUp field *and* in the text.

Reference implementation: PT ticket `86eyb2hva`, the role-switch incident of July 17 2026.""",
                },
            ],
        },
        {
            "title": 'Module 8: Production Incident Response',
            "lessons": [
                {
                    "title": 'Read-only forensics first',
                    "duration": '12 min',
                    "body_md": """When a client reports a live-user problem, the order is fixed: **diagnose read-only, repair minimally, verify against healthy, report.** Never write to production data before the read-only phase is complete. This lesson covers the first phase.

## The read-only phase

- **Pull the affected records with read-only calls.** For Firebase projects, the REST plus `gcloud auth print-access-token` recipe needs no ADC and no service-account key. That matters, because provisioning credentials under incident pressure is how people end up with a key in a chat log.
- **Establish the timeline.** `updatedAt` style fields pinpoint when the state flipped. Auth-record timestamps frame the session around it.
- **Check side-collections tied to the suspect flow**, such as an onboarding-progress document. Existence plus progress step distinguishes an accidental misclick from a completed deliberate action, and those have completely different fixes.

## Procedure

1. Confirm the token works with the full command. Do not truncate it, because a broken pipe error reads exactly like an auth failure.
2. Send the quota-project header, or the lookup is refused.
3. Look up the affected user and read their auth record and database document.
4. Record the timestamps that bracket the change.
5. Read the related side-collections for that user.
6. Write down what you found before changing anything.

## Why not repair first

The temptation under pressure is to repair first because the repair looks obvious. The cost of yielding is that you destroy the evidence that would have told you whether your obvious repair was the right one, and you cannot prove to the client afterwards what state their data was actually in.

## Worked example: the role-switch lockout

On the Portable Tenant role-switch incident (July 17 2026), a tenant was stuck as a landlord. Read-only lookups established the state and the timeline, and checking the onboarding-progress document showed whether the switch was a misclick or a finished deliberate action. The role turned out to live in both a Firestore field and Auth custom claims, which only reading both stores would reveal. A later case, on August 12, showed the same bug locking out the only production admin account, which is a good reminder of how much a careless write could cost.

A related habit: when the same symptom returns for a different user, check whether the earlier fix actually merged before diagnosing again. On August 3 the symptom recurred because both fix PRs were still open against staging. Production data had been repaired, but the code defect was still live.

| Phase | Allowed actions |
| --- | --- |
| Diagnose | Read-only lookups only |
| Repair | Minimal writes to confirmed deltas |
| Verify | Re-run the same reads |
| Report | Ticket and comments |

## Checklist

- [ ] Only read-only calls used so far.
- [ ] Token tested with the full command.
- [ ] Timeline established from timestamps.
- [ ] Side-collections for the flow checked.
- [ ] Findings written down before any write.
- [ ] Checked whether prior fix PRs actually merged.

## Common mistakes

- **Repairing before you finish reading.** The evidence is gone.
- **Provisioning a service-account key** during an incident.
- **Ignoring side-collections**, then misreading a deliberate action as a misclick.
- **Assuming a recurrence is a new bug.** Check the earlier fix shipped.
- **Truncating the token** and chasing a phantom auth error.""",
                },
                {
                    "title": 'Cohort comparison — locking the repair scope',
                    "duration": '12 min',
                    "body_md": """Once you have read the affected record, you compare it. The comparison decides exactly what you change, and it produces the proof of data safety you will give the client. This lesson shows the method and its one governing rule.

## The method

Diff the affected record field by field against **two or three known-healthy users of the same role and era**.

The rule that makes this work: **only fields differing from all controls are regression.** Fields that vary across the controls themselves are cohort variation: signup-era differences, fields added later, thin documents from partial onboarding. Treating cohort variation as damage is how a minimal repair turns into a rewrite of someone's account.

## "Same role and era"

Both halves are load-bearing. A control from a different role has legitimately different fields. A control from a different signup era has legitimately different fields too, and that one catches people out, because the account looks like a valid comparison.

## Procedure

1. Choose two or three healthy users with the same role and a similar signup date.
2. Pull their records with the same read you used for the affected user.
3. Lay the records out side by side, field by field.
4. Mark each field where the affected user differs from every control.
5. Mark fields where the controls differ from each other. Ignore those.
6. The marked list from step 4 is your true delta list.
7. Save the comparison. It becomes the proof in the report.

## Worked example

Suppose the affected account differs from three healthy renters in two fields: the role value and the matching auth claim. Meanwhile a created-at field and an optional profile field differ across the controls themselves. The repair scope is the role and the claim, and nothing else. The other differences are cohort variation, so they stay untouched.

| Field | Affected | Control A | Control B | Control C | Verdict |
| --- | --- | --- | --- | --- | --- |
| Role | landlord | renter | renter | renter | Regression |
| Auth claim | landlord | renter | renter | renter | Regression |
| Optional profile field | empty | set | empty | set | Cohort variation |
| Created date | newer | older | newer | older | Cohort variation |

This matches the Portable Tenant role-switch work, where the role lived in two places and both had to change together.

## Two outputs at once

The comparison produces the true delta list that scopes the repair, and the client-facing proof of data safety. The sentence "compared field-for-field against current standing accounts, identical" in the client ticket format is generated here. That is why the comparison is done even when you are already confident what broke.

## Checklist

- [ ] Two or three controls chosen, same role and same era.
- [ ] Controls read with the same call as the affected user.
- [ ] Field-by-field table built.
- [ ] Only fields differing from all controls listed as regression.
- [ ] Cohort variation explicitly set aside.
- [ ] Comparison saved for the report.

## Common mistakes

- **Using one control.** You cannot tell regression from variation.
- **Picking controls from another role or era.**
- **Repairing every difference** you see.
- **Skipping the comparison** because you are sure. You still need the proof.
- **Comparing against the affected user's own history only.**""",
                },
                {
                    "title": 'Minimal repair, verification, and the report',
                    "duration": '12 min',
                    "body_md": """With a locked repair scope from the cohort comparison, you can repair, verify and report. This lesson covers the last three phases and ends on the point that closes the loop: the repair fixes one account, the ticket fixes the defect.

## Repair

- Change **only the confirmed deltas**.
- Watch for **dual-store state**. A role, for example, may live both as a Firestore field and as an Auth custom claim. Both must be written together. Writing one leaves an account that is inconsistent in a way that is harder to diagnose than the original fault.

## Verify

- Re-run the *same read* used in forensics. The repaired record must be indistinguishable from the healthy controls.
- Note client-side staleness: a server-side fix can be invisible to the user until they re-log and their token refreshes. Say so in the report, or you will get a "still broken" reply to a fixed problem.

## Report

- Ticket on the client-visible board in the plain-language format, including the permanent-fix estimate.
- Triage comment as the technical record, plus a separate client-facing resolution comment.
- **The code fix that prevents recurrence is the ticket's scope**, and it follows the normal flow (sections 2 through 7), shipping through staging.

## Procedure

1. Write only the delta fields, to every store that holds them.
2. Re-run the forensic read for the affected user.
3. Compare the result against the same controls. They must match.
4. Tell the user to sign out and back in if a token holds the old state.
5. Create or update the client-visible ticket with the permanent-fix estimate.
6. Post the technical triage comment and the client resolution comment.
7. Move the code fix through the normal flow, to staging.

## Worked example: the role-switch fix

On the Portable Tenant role-switch incident, the repair wrote the role to both the database field and the auth claim, then re-read the record and matched it to healthy accounts. The report told the tenant to re-log, since the old claim could linger in their session. The permanent fix went through the normal flow: a confirmation step before the role change and a way to switch back, shipped to staging for the client's review rather than straight to production. The recurrence on August 3 is the cautionary tail: the production data had been repaired, but the fix PRs were still open, so the same symptom returned for another user.

| Phase | Done when |
| --- | --- |
| Repair | Only confirmed deltas written, to all stores |
| Verify | Record matches healthy controls on the same read |
| Report | Client comment and technical record both posted |
| Close the loop | Code fix merged and live, not just open |

## Checklist

- [ ] Only the confirmed deltas written.
- [ ] Every store that holds the value updated.
- [ ] Same read re-run and matched to controls.
- [ ] Re-login advice included in the report.
- [ ] Ticket in the plain-language format with the fix estimate.
- [ ] Triage record and client comment both posted.
- [ ] Code fix started through the normal flow.

## Common mistakes

- **Writing one store of two.**
- **Declaring victory without re-reading** the record.
- **Forgetting token staleness**, then receiving "still broken."
- **Closing the ticket after the data repair.** The defect is still in the code.
- **Shipping the code fix straight to production** instead of staging.""",
                },
            ],
        },
        {
            "title": 'Module 9: Closing the Loop',
            "lessons": [
                {
                    "title": 'The Vercel URL-exists loop',
                    "duration": '8 min',
                    "body_md": """After deploy, two loops run until they pass. The first confirms the deployment exists at all. This lesson gives the loop, the false negatives to avoid, and what to do on timeout.

## The loop

```
loop:
  curl -sI https://<deployed-url> | head -1
  if HTTP 200: exit
  else: sleep 30s, retry up to 10 minutes
  on timeout: check Vercel dashboard + build logs, open incident comment
```

If the URL returns 401 or 404, or you hit a Vercel login wall, check `ssoProtection` and unlock it if needed. An SSO-walled preview URL is a common false negative: the deploy succeeded and the check failed.

## Procedure

1. Confirm the merge actually landed before you watch for a deploy.
2. Identify the URL people will actually visit, not the deployment-specific hostname.
3. Run the loop. Stop on HTTP 200.
4. On 401 or 404, check SSO protection before assuming a failure.
5. After 10 minutes with no 200, read the dashboard and build logs and post an incident comment.
6. Confirm the page also returns the expected content, not only a 200.

## Traps worth carrying

- **A `vercel --prod` deploy does not always move the alias.** Verify the URL you intend people to visit, not the hostname the CLI echoed back.
- **Verify the merge landed before watching a deploy.** Polling for a deployment of a branch that was never merged produces a confident green on the previous release.
- **Check the base branch.** A prompt saying "merged to production" is a claim. On Portable Tenant PR 183, the base branch showed it had merged to staging, a deliberate sync, and production was untouched.

The timeout branch is not optional. Ten minutes with no 200 is an incident comment, not a longer wait.

## Worked example: not trusting "pushed" or a local check

Two real misses show why this loop is explicit. On a marketing site, three PRs were squash-merged in a row without waiting for the build check, and one had a type error, so it never deployed until someone noticed. On another occasion, a deploy was called broken from a local type-check without opening Vercel, when production was actually deploying green. The standing practice that came out of both: read the real deployment status (`vercel list`, then `vercel inspect` with logs on error), poll until Ready or Error, and only then say "deployed".

| Symptom | Likely cause | Action |
| --- | --- | --- |
| 401 on preview | SSO protection | Unlock and recheck |
| 404 on new route | Alias not moved or wrong URL | Check the intended URL |
| Green but old content | Branch never merged | Verify the merge |
| No 200 after 10 min | Build error | Read logs, open incident comment |

## Checklist

- [ ] Merge confirmed and base branch checked.
- [ ] Intended URL identified.
- [ ] Loop run until 200 or timeout.
- [ ] SSO protection checked on 401 or 404.
- [ ] Timeout handled with logs and an incident comment.
- [ ] Content checked, not only status.

## Common mistakes

- **Reading a 401 as a failed deploy.**
- **Checking the deployment hostname** instead of the live URL.
- **Watching a deploy of an unmerged branch.**
- **Extending the wait** instead of opening an incident comment.
- **Claiming a build broke** from a local check alone.""",
                },
                {
                    "title": 'The Argus validation loop',
                    "duration": '8 min',
                    "body_md": """The second post-deploy loop confirms the deployment works, not just that it exists. It runs the fast audit, files findings, fixes and repeats. This lesson covers the loop, what counts as critical, and when to escalate.

## The loop

```
loop:
  run argus_audit(url)
  if no critical findings: exit
  else: file findings, fix, redeploy, rerun
  on repeated failure: escalate to P1, update ClickUp with blockers
```

**Critical findings** are: JS errors, 4xx/5xx on core routes, a broken login flow, and missing expected elements.

## Procedure

1. Confirm the URL-exists loop passed first.
2. Confirm the Argus preconditions (Node 22, debug port, clean profile).
3. Run `argus_audit(url)`.
4. If there are no critical findings, exit and post the "Argus clean" comment.
5. If there are, file each finding on the ticket, fix the cause, redeploy and rerun.
6. After two failed cycles, stop. Raise the ticket to P1 and update ClickUp naming the blocker.

## Missing expected elements

This is the finding that requires you to have decided, in advance, what should be on the screen. That decision comes from the exit criteria in the plan. If you cannot say what element proves the feature shipped, the loop degrades into "the page loaded," which is not validation.

| Finding | Critical? | Example |
| --- | --- | --- |
| JS error on load | Yes | Uncaught exception on a core route |
| 5xx on core route | Yes | Checkout request returns an error |
| Broken login | Yes | Test account cannot sign in |
| Missing element | Yes | Confirmation dialog absent |
| Minor slow API | Not by itself | Log it, plan a P2 or P3 |

## Escalation matters as much as success

Two failed cycles is not a third cycle. It is a P1 and a ClickUp update naming the blocker. Silent retries are how a broken deploy stays live over a weekend.

## Worked example: expected elements decided up front

On Portable Tenant PR QA, each changed screen is checked against a named expectation: the specific UI element or copy that proves the change landed, captured in a screenshot after logging in with a known staging account. For a role-switch change, the expected elements are the confirmation prompt and the correct dashboard afterward. If either is missing, the loop does not exit, however clean the console is. The same flow also hit a practical block: a repo doc listed a wrong password for the mock accounts, so a real sign-in had to be tested before the run could mean anything.

## Checklist

- [ ] URL-exists loop passed.
- [ ] Argus preconditions confirmed.
- [ ] `argus_audit` run on the live URL.
- [ ] Each critical finding filed and addressed.
- [ ] Expected elements from the plan checked.
- [ ] After two failed cycles, ticket raised to P1 with blockers named.

## Common mistakes

- **Treating "the page loaded" as validation.**
- **Retrying silently** a third and fourth time.
- **Not defining the expected elements** during planning.
- **Ignoring a login failure** because the home page rendered.
- **Running the loop before the URL resolves.**""",
                },
                {
                    "title": 'The completion checklist',
                    "duration": '10 min',
                    "body_md": """Before moving to the next task, you run the completion checklist. It is eleven binary boxes, and it is the honest answer to "is it done?" This lesson walks through each and how to produce the evidence behind it.

## The checklist

- [ ] Root flow understand phase documented.
- [ ] Context gateway invoked and summary noted.
- [ ] Doc-check completed for external dependencies.
- [ ] Plan with triage + time estimate approved; estimate follows the section 5.3 baseline.
- [ ] TDD cycle completed (unit + integration + e2e).
- [ ] Argus audit passed, with screenshots.
- [ ] ClickUp ticket created and updated with triage comments.
- [ ] Client-facing communication reviewed against section 8: no secrets, draft-not-send, plain language on client boards.
- [ ] Deployed URL resolves (loop passed).
- [ ] Post-deploy tests pass (loop passed).
- [ ] `MEMORY.md` and project memory updated if new gotchas were found.

## What evidence backs each box

| Box | Evidence |
| --- | --- |
| Understand phase | Problem statement, files, unknowns, risk tag |
| Context gateway | Summary noted, or "no prior context found" |
| Doc-check | Verdict and doc URL per dependency |
| Plan approved | Plan with exit criteria and estimate |
| TDD | Unit, integration and end-to-end tests in the PR |
| Argus | Report plus screenshots on disk |
| ClickUp | Ticket, triage comment and status comments |
| Client comms | No secrets, drafts not sent, plain language |
| URL resolves | Loop result |
| Post-deploy tests | Argus loop result |
| Memory | New gotchas written down |

## Procedure

1. Go through the boxes in order. Do not tick from memory.
2. For each box, open the evidence and confirm it exists.
3. If a box fails, fix it before moving on. Do not carry it to a follow-up ticket.
4. When all eleven are ticked, post the final status comment.
5. Write any new gotcha to memory before you close.

## Worked example: why the last box exists

The memory box looks minor and is the one that compounds. A few real gotchas that earned a written rule: run the full CI command before pushing a frontend PR, because a targeted test run missed a formatting error on the first push; wait for the Vercel build check before merging on a repo with no other compile gate; pull the real environment data from the correct project before claiming a variable is missing; and confirm a base branch before reporting something as live in production. Each one cost time once. Written down, none costs it twice.

## "Mostly" is not a state

The list is binary. Eleven boxes, all answerable yes or no. If one is not ticked, the task is not done, and the honest status is "in progress, blocked on this box."

## Common mistakes

- **Ticking from memory** instead of opening the evidence.
- **Deferring a failing box** to a follow-up ticket.
- **Skipping the memory box** because the task went smoothly.
- **Reporting done on a deploy** that has not been validated.
- **Treating the checklist as optional** on small tickets. Small tickets are where juniors skip it.""",
                },
            ],
        },
    ],
}
