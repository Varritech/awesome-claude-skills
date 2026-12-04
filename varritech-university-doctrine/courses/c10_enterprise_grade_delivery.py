# Varritech University: Enterprise Agency track, course 10
# Sources: varritech-development-sop/SOP.md, courses c01 and c03, skills to-prd, manual-qa-deliverable,
#          feature-acceptance-recordings, pre-merge-tech-lead, deployment-checklist-process,
#          engineering-takeover-audit, llm-live-extraction-hardening, claude-design-brand-book, ui-ux-pro-max,
#          ~/.varritech/enterprise-proof/manifest.json

COURSE = {
    "slug": "deliver-at-enterprise-grade",
    "title": "Deliver AI and Design at Enterprise Grade",
    "subtitle": "Discovery to PRD, auditable AI agents, brand-safe design systems, QA you can prove, and a security posture a procurement team will sign off",
    "category": "Business",
    "badge": "Enterprise Track",
    "badge_color": "purple",
    "level": "Advanced",
    "level_color": "purple",
    "instructor": "Cristiano Varriale",
    "initials": "CV",
    "duration": "4h",
    "price": None,
    "cta_label": "Start Course",
    "cta_color": "green",
    "sort_order": 27,
    "published": True,
    "modules": [
        {
            "title": "Module 1: Discovery to PRD",
            "lessons": [
                {
                    "title": "Understand before you quote",
                    "duration": "18 min",
                    "body_md": """Enterprise buyers do not punish a slow quote. They punish a wrong one. At Varritech the rule is simple: no one writes code, and no one quotes a number, until the work is understood. This lesson is the first gate in the Development SOP, and it is the cheapest quality control you will ever add.

## The four outputs of the understand phase

Every task, from a bug fix to a platform build, ends the understand phase with the same four things on paper:

1. A one-paragraph problem statement in plain language.
2. A list of the files or modules likely to change.
3. The unknowns that could change scope, one per line.
4. A risk tag: Low, Medium or High.

## The procedure

1. Read the repo's README, the agent instructions file, the context file and any architecture decision records before you touch anything.
2. Map the affected module: routes, components, API handlers, database schema and environment variables.
3. Identify the public interface that will change. Anything a client system or another team calls is a public interface.
4. Search for prior context. Past emails, tickets and memory notes often hold the answer to a question you were about to ask the client.
5. Draft the plan only now, and attach the estimate to the plan, not to the first call.

## Why the order matters at enterprise scale

A large organisation has many people who will read your estimate and none of them will have been in the room. A number quoted before understanding is a guess, and a guess that reaches procurement becomes a contract line. Our estimation baseline says it directly: never quote before the understand phase is complete.

| Phase | Output | Who reads it |
| --- | --- | --- |
| Understand | Problem statement, unknowns, risk tag | Your delivery lead |
| Plan | Triage, approach, estimate | The client sponsor |
| Exit criteria | Pass or fail conditions | Procurement and QA |

## Worked example

On client systems with a large public audience, such as the Rockefeller Center work (1.2M active users in 90 days, 38M events in 90 days, with Cristiano Varriale as technical lead), the cost of a wrong assumption is measured in millions of sessions. The understand phase there is not a formality. The public interface (what the site exposes to visitors and to analytics) is mapped first, because a change to it touches every user at once.

## Checklist

- [ ] Repo docs and architecture records read in full.
- [ ] Affected module mapped, public interface named.
- [ ] Prior context searched before any question goes to the client.
- [ ] Problem statement is one paragraph a non-technical sponsor can repeat.
- [ ] Unknowns listed one per line.
- [ ] Risk tag assigned and no number quoted yet.

## Common mistakes

- Quoting on the first call because the client is waiting. Offer a date for the quote instead.
- Treating unknowns as embarrassing. Listing them is the proof that you looked.
- Reading only the code you plan to change. The blast radius lives in what calls it.
- Skipping the public interface. That is where enterprise integrations break.""",
                },
                {
                    "title": "From conversation to PRD",
                    "duration": "20 min",
                    "body_md": """A discovery call produces opinions. A PRD produces a build. The gap between them is where enterprise projects drift, because every stakeholder remembers a different meeting. Varritech closes the gap by turning the conversation and the codebase understanding into one product requirements document, written in the same template every time.

## The template

We use a fixed structure so reviewers know where to look:

- Problem Statement, from the user's perspective, not the builder's.
- Solution, also from the user's perspective.
- User Stories, a long numbered list in the form "As an actor, I want a feature, so that benefit". Cover every actor, including admins, auditors and the person who gets paged at night.
- Implementation Decisions: modules, interfaces, schema changes, API contracts. No file paths and no code snippets, because they go stale fast.
- Testing Decisions: what makes a good test, which modules get tests, and prior art in the codebase.
- Out of Scope and Further Notes.

## The procedure

1. Explore the repo first, using the project's own glossary and respecting any architecture records.
2. Sketch the major modules. Look for deep modules: a lot of behaviour behind a small, stable interface that you can test alone.
3. Confirm with the client sponsor that the modules match their expectations, and which ones they want tests written for.
4. Write the PRD in the template and publish it to the project tracker with a triage label so it enters the normal flow.
5. Send the client the PRD as a draft for review. Never treat silence as approval.

## What a good user story list looks like

| Weak | Strong |
| --- | --- |
| Users can log in | As a recruiter, I want to sign in with my company account, so that I never manage a second password |
| Admins see reports | As a compliance lead, I want an exportable log of every AI suggestion shown, so that I can answer an auditor |
| Fast performance | As a sales rep on a live call, I want suggestions in under two seconds, so that I can use them mid-sentence |

## Worked example

The live AI copilot we built for Mitchell Martin, a $200M staffing firm established in 1984, started as conversations with several people. The PRD turned those into named actors, a locked list of features and an explicit out-of-scope section. Anything outside the list became a priced change request rather than an argument. That structure is what let a small team ship a live sales-call copilot without scope drift.

## Checklist

- [ ] Every actor in the system has at least three user stories.
- [ ] Modules are named and the deep ones are flagged for tests.
- [ ] No file paths or code in the implementation section.
- [ ] Out of Scope is filled in, not left blank.
- [ ] The sponsor has the draft in writing and has replied.

## Common mistakes

- Writing five user stories. A PRD that short means discovery was short.
- Describing the solution in builder language. The sponsor cannot check what they cannot read.
- Leaving Out of Scope empty. Every unnamed idea becomes an unpriced expectation.
- Hiding the PRD in a tool the client has no seat in. Send it as a document.""",
                },
                {
                    "title": "Acceptance criteria and estimates that survive procurement",
                    "duration": "22 min",
                    "body_md": """Procurement teams do not read your PRD for taste. They read it for things they can test. Acceptance criteria and the estimate are the two parts that decide whether a change order is a quick signature or a three-week argument. This lesson covers both, using the house format from the Development SOP.

## Acceptance criteria

Every ticket carries three to eight binary criteria in Given, When, Then form. Binary means a reviewer can say pass or fail without a debate. On client-visible work, the criterion is stated as an outcome, not a volume.

1. Given a signed-in recruiter, when a call transcript line arrives, then the suggestion list refreshes in under two seconds.
2. Given an admin, when they open the audit view, then every suggestion shown during the call is listed with its time.
3. Given a transcript that never mentions a number, when a number appears in a suggestion, then the suggestion is dropped.

## The estimate

Our baseline treats an estimate as a range. You quote the upper bound to the client and keep the range internally.

| Complexity | Scope | Build hours |
| --- | --- | --- |
| Trivial | Copy tweak, single config | 0.5 to 1h |
| Small | One component or endpoint plus tests | 1 to 3h |
| Medium | Cross-file feature, new route and tests | 3 to 8h |
| Large | New module, schema change, migration | 8 to 16h |
| Spike | Research, timeboxed at 2h | Re-estimate after |

Then add the overhead that juniors forget: test authoring is about 30% of build, browser validation is about one hour per changed screen, ticket reporting about half an hour, and deploy plus post-deploy loops about an hour. A two-hour build becomes roughly four hours committed. Round up, never down.

## The unknowns rule

List each unknown on its own line. Two or more unknowns, or an unfamiliar module, doubles the upper bound and flags the ticket as estimate-conditional. A spike ticket exists to collapse unknowns into a real number. It does not deliver the feature.

## The procedure

1. Write the criteria before the estimate.
2. Size the build using the table, then add the overhead lines.
3. List unknowns and apply the doubling rule.
4. Set the time estimate on the ticket field and repeat the number in the description, so the client reads it without opening the task.
5. State the review path, for example "goes through staging for your review before production".

## Worked example

On a fixed-price client board we leave hours off the visible tickets, because an hour figure there is a bill, not a status. On time-and-materials and internal boards the number goes on the field and in the text. Knowing which board you are on is part of the skill.

## Checklist

- [ ] Three to eight binary criteria per ticket.
- [ ] Upper bound quoted, range kept internal.
- [ ] Test, validation, reporting and deploy overhead added.
- [ ] Unknowns listed and the doubling rule applied.
- [ ] Review path stated.

## Common mistakes

- Quoting a single number. Ranges survive reality better.
- Forgetting the overhead. That is where margin disappears.
- Writing criteria as feelings, such as "feels fast".
- Putting hours on a fixed-price client board.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "When may you give the client a number for a new piece of work?",
                                "options": [
                                    "On the discovery call, to keep momentum",
                                    "After the understand phase is complete",
                                    "Only after the build starts",
                                    "After the first invoice is paid",
                                ],
                                "correct_index": 1,
                                "explanation": "The SOP says never quote before the understand phase is complete. A number before that is a guess.",
                            },
                            {
                                "prompt": "Which section of the PRD must not contain file paths or code snippets?",
                                "options": [
                                    "User Stories",
                                    "Problem Statement",
                                    "Implementation Decisions",
                                    "Out of Scope",
                                ],
                                "correct_index": 2,
                                "explanation": "Implementation Decisions lists modules and interfaces but avoids file paths and snippets because they go stale quickly.",
                            },
                            {
                                "prompt": "A ticket has two unknowns. What does the estimation rule require?",
                                "options": [
                                    "Drop the estimate until the unknowns are solved",
                                    "Add ten percent",
                                    "Double the upper bound and flag it estimate-conditional",
                                    "Quote the lower bound",
                                ],
                                "correct_index": 2,
                                "explanation": "Two or more unknowns, or an unfamiliar module, doubles the upper bound.",
                            },
                            {
                                "prompt": "Why are hours kept off tickets on a fixed-price client board?",
                                "options": [
                                    "Hours are always secret",
                                    "A time estimate there reads as a bill and invites arithmetic",
                                    "ClickUp cannot store hours",
                                    "Clients dislike numbers",
                                ],
                                "correct_index": 1,
                                "explanation": "On fixed-price work a time estimate on a client-visible ticket is a bill, not a status.",
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": "Module 2: Auditable AI Agent Architecture",
            "lessons": [
                {
                    "title": "Design agents that can be audited",
                    "duration": "20 min",
                    "body_md": """An enterprise will let you put an AI agent near its people only if it can answer one question afterwards: what did it do, and why. Auditability is not a feature you add at the end. It is a set of design choices made on the first day. This lesson covers the choices that held up on our live sales-call copilot.

## Principle one: rewrite the whole result, do not append fragments

When a live transcript grows line by line, the lazy design appends a fragment per line. Over a long call the list drifts, duplicates and contradicts itself. The design that held does the opposite: after every saved line it rewrites the entire list from the entire transcript. The output is always a pure function of the source, so an auditor can re-run it and get the same shape.

## Principle two: keep the work off the hot path

The model call runs after the response is sent, coalesced so that one run is in flight per call. Lines that arrive meanwhile set a dirty flag and trigger exactly one follow-up run. The final caller, such as an End call button, can await the in-flight promise.

## Principle three: never destroy state on a bad reply

A failed or empty model reply must never wipe what the user can see. Side writes, such as checklist ticks, get their own error handling so they cannot abort the main write. When the store swaps results, insert the new rows first and delete the old ones second, so a poller never reads an empty list.

## The procedure

1. Define the source of truth (the transcript) and make the output derivable from it alone.
2. Run the model off the hot path and coalesce runs.
3. Feed the previous list back so statements stay stable, then do one fresh pass at the end so the saved record reads clean.
4. Guard every write: no wipe on empty, no abort on a side-write failure.
5. Log inputs, outputs and the model used for each run, tied to the call.

## Worked example

On the copilot we built for Mitchell Martin, a live profile regenerates on every transcript line. Because the whole profile is rewritten from the whole transcript, a sales lead can ask afterwards why a line appeared and the answer is traceable to specific words spoken.

| Design choice | Audit benefit |
| --- | --- |
| Rewrite whole list from whole source | Reproducible output |
| Coalesced runs | Predictable log, one run per change |
| No wipe on empty reply | No silent data loss |
| Final fresh pass | Clean saved record |

## Checklist

- [ ] Output can be regenerated from the source alone.
- [ ] Model runs are off the hot path and coalesced.
- [ ] Empty or failed replies never overwrite visible state.
- [ ] Every run is logged against the call or case.
- [ ] A final clean pass produces the stored record.

## Common mistakes

- Appending per-turn fragments, which drift over long sessions.
- Letting a side write throw and abort the main result.
- Deleting old rows before inserting new ones.
- Logging only the final answer. Auditors want the input too.""",
                },
                {
                    "title": "Grounding guards: an agent that invents nothing",
                    "duration": "20 min",
                    "body_md": """Nothing ends an enterprise pilot faster than an AI that states something false with confidence. On a live call, a draft profile that shows invented years of experience or an employer nobody mentioned is a trust failure the client sees in front of their own customer. The fix is not a better prompt alone. It is a guard in code that checks every claim against the source.

## What a grounding guard does

After the model returns, the guard compares each statement to the source text. If a statement contains a fact the source never said, such as a number, a date or an employer, it is dropped before the user sees it. The prompt asks the model to invent nothing. The guard enforces it.

## Read the source in every spelling

The source is spoken language, so numbers arrive in many forms. A naive guard that looks for digits will drop true statements and pass false ones. Your guard must understand:

- Number words, such as "twenty five".
- Colloquial hundreds, where "one sixty" means 160.
- Ordinals and thousands, such as "ten K".
- Digit copies appended to the source, so words and digits both match.

## The procedure

1. Write the rule in plain language: no value appears in the output unless the source contains it.
2. Normalise the source: convert number words to digits and keep both forms.
3. Extract numbers, years and named employers from each output statement.
4. Drop any statement whose extracted values are absent from the normalised source.
5. Redact personal details by default, and keep an employer only if the call actually named it.
6. Route every output path through the same finishing function, so no path skips the guard.

## Worked example

A real call on our copilot included the phrase "hundred and twenty five years", which was a speech slip. Unguarded, the card could show an absurd career length next to a job title nobody had said. The guard and a single finishing function now drop skills, years, employment rows and education the sources never mention. Two rules came directly from the founder: the profile regenerates as soon as a line is processed, and it must not make up values.

| Failure | Guard response |
| --- | --- |
| Number not in source | Drop the statement |
| Employer never named | Drop or redact |
| Number said as words | Normalise, then match |
| Empty source | Return nothing, not an example |

## Checklist

- [ ] Prompt states the no-invention rule.
- [ ] Code guard enforces it independently of the prompt.
- [ ] Number words, colloquial hundreds and ordinals are handled.
- [ ] One finishing function covers every output path.
- [ ] An empty source yields an empty result.

## Common mistakes

- Trusting the prompt alone.
- Matching digits only and ignoring spoken numbers.
- Having one output path that bypasses the guard, such as a revise button.
- Showing sample data when the source is empty. That reads as invented data.""",
                },
                {
                    "title": "Proving it works: the evaluation ladder",
                    "duration": "22 min",
                    "body_md": """An enterprise reviewer does not accept "it worked in the demo". They want evidence that it works on messy input and keeps working after changes. The evaluation ladder is the sequence we use to move an AI feature from flaky to solid, and it produces the evidence a security or procurement team can read.

## The ladder, in order

1. Prototype the prompt in a script against the real model on five to seven transcripts. This is cheap and takes minutes.
2. Build each unit test-first: parser, grounding guard, store swap, coalescing, route wiring, end pass.
3. Run an evaluation on the real model using annotated transcripts as cases.
4. Run an incremental evaluation: replay a call line by line, feeding the previous list back, and count flips.
5. Replay the real route against the real database from a script, with no server and no deploy.

## What goes into a real evaluation

- Cases are annotated transcripts with a regex per expected fact.
- A transcript with no role content must return an empty result.
- Forbidden rules catch misfiled facts and the client's own company text appearing as a requirement.
- Every case also runs fragmented, the way speech-to-text finalises lines, split at punctuation.
- Each case repeats at least three times, because model output varies.
- Add a long-call case and a corrections case, where a superseded value must not survive.

## Flip counting

A flip is a statement that vanishes or gets reworded between runs. Too many flips make the screen flicker and erode trust. Counting them turns a vague feeling into a number you can reduce.

## Worked example

The step that caught the most important bug on our copilot was the last one. Replaying the real route against the real database found a failure that only existed in production, a foreign key problem with identifiers. No unit test and no model evaluation would have found it. That is why the ladder ends against real storage.

| Rung | What it proves |
| --- | --- |
| Prototype | The idea is viable |
| Unit tests | Each part behaves |
| Real-model eval | Output quality on messy input |
| Incremental eval | Stability over a live call |
| Real-route replay | It works against real storage |

## Checklist

- [ ] Prototype run on at least five transcripts.
- [ ] Unit tests written before the code, one behaviour at a time.
- [ ] Evaluation includes empty, fragmented, long and corrections cases.
- [ ] Each case repeated three times.
- [ ] Flips counted and reported.
- [ ] Real-route replay run against real storage.

## Common mistakes

- Evaluating only on clean, complete transcripts.
- Running each case once and calling it stable.
- Skipping the real-storage replay because staging looked fine.
- Reporting a pass rate with no failing cases listed.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "Why rewrite the whole list from the whole transcript on each line instead of appending fragments?",
                                "options": [
                                    "It is cheaper per call",
                                    "The output stays a reproducible function of the source and does not drift",
                                    "It avoids using a model at all",
                                    "It makes the transcript shorter",
                                ],
                                "correct_index": 1,
                                "explanation": "Rewriting from the full source keeps output reproducible and prevents the drift that fragment appending causes.",
                            },
                            {
                                "prompt": "A model call returns an empty reply. What should the system do with the list the user can see?",
                                "options": [
                                    "Clear it",
                                    "Replace it with sample data",
                                    "Keep it unchanged",
                                    "Show an error banner and delete the rows",
                                ],
                                "correct_index": 2,
                                "explanation": "Never wipe visible state on an empty or failed reply.",
                            },
                            {
                                "prompt": "What does a grounding guard do?",
                                "options": [
                                    "Speeds up the model",
                                    "Translates the transcript",
                                    "Drops statements whose values the source never contained",
                                    "Encrypts the transcript",
                                ],
                                "correct_index": 2,
                                "explanation": "The guard enforces the no-invention rule in code by checking statements against the normalised source.",
                            },
                            {
                                "prompt": "Which rung of the evaluation ladder found the production-only identifier bug?",
                                "options": [
                                    "The prototype in a script",
                                    "The unit tests",
                                    "The real-route replay against the real database",
                                    "The flip count",
                                ],
                                "correct_index": 2,
                                "explanation": "Only a replay against real storage exposed the failure that never appeared in mocks.",
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": "Module 3: Design Systems for Big Brands",
            "lessons": [
                {
                    "title": "Derive tokens from the live source",
                    "duration": "20 min",
                    "body_md": """A large brand has a design system, a brand book and a legal team that cares about both. If you rebuild their look from memory or from a screenshot, you will be wrong in small ways that a brand manager sees in one second. The fix is a rule we hold hard: derive every design token from the live source, never from a note.

## Why memory fails

A note that records a brand palette goes stale the moment the client ships a change. On one client engagement, our own notes said the ground colour was a warm cream, while the live app used a cool grey. The same pass found a price that had changed. Both errors would have gone into a brand book if we had trusted the notes.

## The ladder for finding the truth

1. Read the root stylesheet. Shadcn-style HSL triples are usually the real tokens. Convert them to hex.
2. Read the Tailwind config to learn which token names are semantic, such as ink, cream or accent.
3. Search the codebase for arbitrary colour values and for named-scale usage.
4. Screenshot the live site and sample the actual pixels. This is the only step that proves what renders, because a scaffold stylesheet can be dead code.

## How the brand book is built

A brand book is one long scrolling page per brand plus one shared stylesheet. The stylesheet carries layout, cards, swatches and specimens, and no brand colours. Each page sets its own token block and then its content. Two brands cost one stylesheet. Keep the page's own style block down to the token block, because every edit to a shared rule inside a page means rewriting that whole file.

## The procedure

1. Pull tokens from source using the ladder above.
2. Confirm with a live screenshot sample.
3. Build the shared stylesheet once, brand-agnostic.
4. Build each brand page with its token block and content: palette, type, voice and advertising rules.
5. Render the full page headlessly and slice it into bands to check it visually.
6. If the app never shipped a logo, design one and say so.

## Worked example

| Source | What it tells you | Trust level |
| --- | --- | --- |
| Memory note | What was true once | Low |
| Root stylesheet | Declared tokens | Medium |
| Tailwind config | Semantic names | Medium |
| Live pixel sample | What users see | High |

## Checklist

- [ ] Every token traced to the live source.
- [ ] A live screenshot sampled and compared.
- [ ] Shared stylesheet contains no brand colours.
- [ ] Each brand page holds only a token block plus content.
- [ ] Full-page render checked in slices.

## Common mistakes

- Copying a hex value from an old document.
- Trusting the stylesheet without checking the pixels.
- Putting brand colours in the shared file, which forces a rewrite per brand.
- Presenting a guessed logo as the client's own.""",
                },
                {
                    "title": "Accessibility and interaction rules enterprise reviewers check",
                    "duration": "22 min",
                    "body_md": """Enterprise design review is not about taste. It is a checklist. Accessibility sits at the top of that checklist because it carries legal risk and because a large audience guarantees that someone relying on assistive technology will use your work. On the Rockefeller Center work, with 1.2M active users in 90 days, even a small interaction defect affects thousands of real people.

## The priority order

We rank design rules by impact, and we fix them in this order:

| Priority | Category | Impact |
| --- | --- | --- |
| 1 | Accessibility | Critical |
| 2 | Touch and interaction | Critical |
| 3 | Performance | High |
| 4 | Layout and responsive | High |
| 5 | Typography and colour | Medium |
| 6 | Animation | Medium |

## The rules that fail most reviews

- Contrast: normal text needs a ratio of at least 4.5 to 1 against its background.
- Focus states: every interactive element shows a visible focus ring.
- Keyboard order: tab order matches visual order.
- Labels: every form field has a real label tied to it, and icon-only buttons carry an accessible name.
- Touch targets: at least 44 by 44 pixels.
- Loading: disable a button while an async action runs, so a double click cannot submit twice.
- Errors: show a clear message next to the problem, not in a distant banner.
- Alt text: meaningful images get descriptive alt text.

## The procedure

1. Check the brand palette against the contrast rule before any layout work. A brand colour that fails contrast needs an approved accessible variant, agreed with the client.
2. Build components with focus states and labels from the first draft.
3. Test keyboard-only navigation through every primary flow.
4. Test at mobile width and with larger system text.
5. Capture screenshots of each changed screen as evidence.
6. Send the client a short table of what was checked and what passed.

## Worked example

When a brand's signature accent colour fails contrast on white, you do not silently change it. You propose a darker variant for text use, keep the original for large decorative areas, and put both in the brand book with the rule written down. The reviewer sees a decision, not a surprise.

## Checklist

- [ ] Text contrast at least 4.5 to 1.
- [ ] Focus ring visible on every interactive element.
- [ ] Keyboard-only run of each primary flow.
- [ ] Touch targets at least 44 by 44 pixels.
- [ ] Buttons disabled during async work.
- [ ] Evidence screenshots saved per changed screen.

## Common mistakes

- Treating accessibility as a final polish step.
- Removing focus outlines for looks.
- Changing a brand colour without telling the client.
- Hover-only interactions that do nothing on touch devices.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "Which source is the most trustworthy for a client's current brand colours?",
                                "options": [
                                    "A memory note from last quarter",
                                    "A live screenshot pixel sample",
                                    "The client's old pitch deck",
                                    "A competitor's website",
                                ],
                                "correct_index": 1,
                                "explanation": "Only sampling what renders proves the tokens that users actually see.",
                            },
                            {
                                "prompt": "Why does the shared brand book stylesheet contain no brand colours?",
                                "options": [
                                    "Colours are not allowed in CSS",
                                    "So two brands cost one stylesheet and a token change does not force many rewrites",
                                    "To make pages load slower",
                                    "Because clients forbid it",
                                ],
                                "correct_index": 1,
                                "explanation": "Each page sets its own tokens, so the shared file stays brand-agnostic.",
                            },
                            {
                                "prompt": "What is the minimum contrast ratio for normal text?",
                                "options": ["2 to 1", "3 to 1", "4.5 to 1", "10 to 1"],
                                "correct_index": 2,
                                "explanation": "Normal text needs at least a 4.5 to 1 ratio.",
                            },
                            {
                                "prompt": "A client's accent colour fails contrast on white. What do you do?",
                                "options": [
                                    "Change it silently",
                                    "Ignore the rule",
                                    "Propose an accessible text variant, keep the original for decoration, and document both",
                                    "Remove the colour from the site",
                                ],
                                "correct_index": 2,
                                "explanation": "Make the decision visible to the client and record the rule in the brand book.",
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": "Module 4: QA, Staging and Acceptance Recordings",
            "lessons": [
                {
                    "title": "Test layers and the merge gate",
                    "duration": "20 min",
                    "body_md": """A feature is not done when it renders. At enterprise level, done means a named person can see evidence that it works and that nothing else broke. The Development SOP turns that into a gate that every change passes before merge. This lesson covers the layers and the gate.

## Vertical slices, not horizontal batches

We build test-first in vertical slices. Write one test for one behaviour and watch it fail. Write the minimum code to pass. Refactor while green. Then repeat for the next behaviour. We never write all the tests first and all the code second, because that produces tests shaped around an imagined design.

## The three test layers

Every feature ships with all three in the same pull request:

1. Unit tests verify one function or component through its public interface.
2. Integration tests prove a value or event survives to the API or client boundary, using the cleanest mockable seam.
3. End-to-end tests exercise real user paths in a real browser.

## The merge gate

Before merge, four things must be true:

- The unit test covers the changed unit.
- An integration test proves the new behaviour reaches the boundary.
- The full existing suite is re-run and green.
- The build passes.

## The fake-mirror trap

A test can pass while proving nothing, if it re-implements the logic it claims to test. A coverage audit on each pull request looks for these mirrors. If deleting the feature code would not fail the test, the test is decoration.

## The procedure

1. Write the first failing test for the first acceptance criterion.
2. Make it pass with minimal code, then refactor.
3. Repeat per criterion until all are covered.
4. Add an integration test at the boundary, such as the API route.
5. Run an end-to-end browser pass against the deployed preview or staging URL.
6. Run the whole suite and the build, then open the pull request.

## Worked example

| Layer | Question it answers | Typical tool |
| --- | --- | --- |
| Unit | Does this piece behave? | Test runner |
| Integration | Does the value reach the boundary? | Mocked seam |
| End-to-end | Can a user complete the path? | Real browser |

On a client system with a large audience, a defect that appears only in a browser, such as a broken login flow, is exactly the kind a unit suite will never catch. That is why the browser layer is not optional.

## Checklist

- [ ] One behaviour per red-green-refactor cycle.
- [ ] All three layers present in the pull request.
- [ ] Full suite green, build passing.
- [ ] A mutation check: break the code and confirm a test fails.
- [ ] Browser pass run against a real URL.

## Common mistakes

- Writing every test before any code.
- Unit tests that mirror the implementation.
- Running only the new tests and not the full suite.
- Calling a feature done because it renders.""",
                },
                {
                    "title": "Merging safely: tech lead review and the deployment checklist",
                    "duration": "22 min",
                    "body_md": """When several people and several automated agents work the same repository, a merge is a coordination act, not a mechanical one. Two failures keep repeating: a stale mental model of what is in production, and a silent clobber of someone else's change. Varritech guards against both with a tech lead review before any merge and a deployment checklist for any release.

## The tech lead review

Before merging, act as the tech lead and read what is actually shipped.

1. Fetch the remote and confirm the real deploy branch name. Do not assume it is called main.
2. Count how far your branch is behind the deploy branch.
3. List every commit that landed since your branch point.
4. Understand what those changes mean, not just where they conflict. A renamed state or a field that changed meaning can break your code without a single text conflict.
5. Integrate, reconcile the meaning, and re-run the full suite.
6. Only then merge.

The same discipline applies before you edit. A repository left on an old feature branch hands you a copy of the file nobody is serving. An edit there can typecheck cleanly and still change nothing users see.

## The deployment checklist

A promotion from staging to production is not one merge. It is a procedure.

| Step | Question |
| --- | --- |
| Enumerate | What else ships with this? Which repos and services? |
| Map | For each repo, which branch deploys, what triggers it, what does rollback cost? |
| Diverge | Is any branch ahead or behind in either direction? |
| Order | Does one service depend on another's API change? That sets the deploy order. |
| Baseline | If the suite is red, diff it against the baseline to separate old failures from new ones. |
| Verify | Test in a real browser with no cookies. |
| Gate | Merge only when all of the above agree. |

## Reconcile the board first

The ticket board is not a record of what is built. Before building a sprint ticket or reporting status, compare each ticket to the real branches. On one client sprint, three of ten tickets marked as this sprint were already live in production.

## Worked example

On one client, a promotion pull request deleted the staging branch itself when it merged, because the branch was the head of the promotion. Continuous deployment for staging silently stopped. The checklist step of confirming that both deploy branches still exist after a merge catches this in seconds.

## Checklist

- [ ] Deploy branch name confirmed, not assumed.
- [ ] Commits since branch point read and understood.
- [ ] Every repo in the release enumerated.
- [ ] Deploy order derived from API dependencies.
- [ ] Ticket board reconciled against shipped code.
- [ ] Verified in a cookie-less browser.

## Common mistakes

- Assuming a release is one repository.
- Merging a branch that is far behind without reading what shipped.
- Treating a green typecheck as proof the right file was edited.
- Trusting ticket status over the code.""",
                },
                {
                    "title": "Manual QA pages and honest acceptance recordings",
                    "duration": "24 min",
                    "body_md": """Enterprise sponsors rarely run your code. They run your evidence. Two deliverables turn engineering work into evidence a non-engineer can check: a manual QA page and a set of acceptance recordings. Both rest on one rule: label what you did not do just as clearly as what you did.

## The manual QA page

After a batch of changes reaches staging, we publish one hosted page, set to not be indexed, with one section per ticket. Each section holds:

1. The header and priority.
2. A meta line with the ticket and every pull request link.
3. What the ticket asked, in plain language, with any spec image embedded, because the image often carries requirements the text does not.
4. What was executed, with a verdict and embedded screenshots of the real browser run.
5. A numbered test case table: case, expected result, account used, status.
6. Short manual steps, each self-sufficient with URL, account and expected result.

Verdicts are strict. PASS means driven live with a screenshot. UNIT-VERIFIED means asserted by tests, not a browser. PENDING means not run, and the page says exactly why. Never dress a pending item up as a pass. That is the one way the document lies.

## Acceptance recordings

For each requirement in the spec, we record one short video showing the feature meeting its acceptance criteria, plus an index file. Each recording opens with a title card and lists the criteria beside the app. A criterion turns green only if a real assertion passes.

| Label | Meaning |
| --- | --- |
| PASS | Criteria met in the recording |
| PARTIAL | The build differs from the spec, and the recording says how |
| UNIT | Proven by unit tests, not recorded |
| NOT RECORDED | Needs a live call or client system |

## The procedure

1. Run the full test suites first and record any failure. Never record a failing check as passing.
2. Serve a mock-mode production build, and say so in the index, since mock mode is a stand-in for real client accounts.
3. Capture screenshots or video per ticket against the staging address, never a preview link.
4. Build the page or the index, with every verdict and every limit stated.
5. Scan for leaked credentials, deploy, and verify that the credentials file returns not found.
6. Deliver the artifact to the client sponsor for their own attachment and review.

## Worked example

A PARTIAL label in an index is a sign of a healthy process. It tells the sponsor that the build differs from the spec and where, before they find it. That honesty is what makes the PASS labels believable.

## Checklist

- [ ] One section or recording per ticket or requirement.
- [ ] Every verdict is PASS, PARTIAL, UNIT, PENDING or NOT RECORDED.
- [ ] Pending items state the reason.
- [ ] Staging address used, not a preview.
- [ ] Credentials scanned and not publicly served.

## Common mistakes

- Loose screenshots in a folder instead of a structured page.
- Marking anything as pass without a live run.
- Recording against a mock and not saying so.
- Publishing the credentials file next to the page.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "What makes a test a fake mirror?",
                                "options": [
                                    "It runs too slowly",
                                    "It re-implements the logic it claims to test, so it would pass even if the feature were deleted",
                                    "It uses a mock database",
                                    "It has no assertions about the UI",
                                ],
                                "correct_index": 1,
                                "explanation": "A mirror test proves nothing because it does not fail when the real code breaks.",
                            },
                            {
                                "prompt": "What is the first step of the tech lead review before merging?",
                                "options": [
                                    "Merge and fix conflicts after",
                                    "Fetch the remote and confirm the real deploy branch",
                                    "Delete the old branch",
                                    "Rewrite the tests",
                                ],
                                "correct_index": 1,
                                "explanation": "You must read what is actually shipped on the real deploy branch before integrating.",
                            },
                            {
                                "prompt": "A flow could not be driven in a browser. What verdict goes on the QA page?",
                                "options": [
                                    "PASS",
                                    "PENDING, with the reason stated",
                                    "Omit the row",
                                    "UNIT-VERIFIED regardless",
                                ],
                                "correct_index": 1,
                                "explanation": "Never dress a pending item as a pass. State why it was not run.",
                            },
                            {
                                "prompt": "In acceptance recordings, what does PARTIAL mean?",
                                "options": [
                                    "The video is incomplete",
                                    "The feature failed",
                                    "The build differs from the spec and the recording says how",
                                    "The client has not approved it",
                                ],
                                "correct_index": 2,
                                "explanation": "PARTIAL is an honest label for a difference between build and specification.",
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": "Module 5: Data and Security Posture",
            "lessons": [
                {
                    "title": "Secrets, approvals and client-safe actions",
                    "duration": "20 min",
                    "body_md": """Your engineers will touch client systems, inboxes, ad accounts and production data. Enterprise security reviews ask one thing about that: who can do what, and who approved it. Our answer is a short set of rules from the Development SOP that make every outward action reviewable before it happens.

## Secrets and credentials

- Never paste keys, tokens or passwords into chat, tickets or pull request descriptions.
- If a secret lands in a chat anyway, move it to an ignored environment file straight away and flag it for rotation. Chat transcripts leak.
- Never commit environment files. Pull requests run in their own worktree.
- No password reset without explicit client approval.
- Credentials for a client's services live in a shared vault linked from the client's dashboard, not in messages.

## Outward actions require approval

An outward action is an email, a production deploy, an ad spend change or a pull request merge. The default is to show the artifact and never auto-send.

| Request | What it means |
| --- | --- |
| Draft a response | A real draft, never sent |
| Open or review it | Show it for review, not send approval |
| Deploy to production | Only after the client approves |
| Merge a pull request | The client merges, you open it against the right branch |

Apply client-requested edits to an asset before sending it for review. Never send a draft you know is stale.

## The procedure

1. Classify the action: read-only, reversible or outward.
2. For outward actions, produce the artifact and wait for approval.
3. Record the approval in the ticket, with who approved and when.
4. Use the client's own accounts where they require it, and our standard stack otherwise.
5. Log every credential you were given, where it lives and who owns it.
6. Rotate anything that leaked, and say so in the report.

## Worked example

On the Mitchell Martin engagement, the standing rule is that the client provisions accounts and keys into their own organisation to their requirements, with credentials shared through a vault linked from their dashboard. That is the answer a security reviewer wants: the client owns the keys, and we hold access only while we work.

## Checklist

- [ ] No secrets in chat, tickets or pull requests.
- [ ] Environment files ignored by version control.
- [ ] Every outward action has a recorded approval.
- [ ] Drafts stay drafts until the client says send.
- [ ] Credential map lists owner and location for each service.

## Common mistakes

- Pasting a key into a ticket to save time.
- Treating "review it" as permission to send.
- Merging your own pull request on a client repository.
- Keeping credentials in a personal notes file.""",
                },
                {
                    "title": "Incident response and takeover audits",
                    "duration": "24 min",
                    "body_md": """Two situations test an agency's security posture harder than any questionnaire: a live incident reported by a client, and an inherited codebase nobody understands. Both are won by the same habit, which is to look before you touch. This lesson covers our incident order and our audit method.

## Incident response: diagnose, repair, verify, report

When a client reports a live-user problem, never write to production data before the read-only phase is complete.

1. Pull the affected records with read-only calls.
2. Build the timeline from timestamps, and check side collections tied to the flow. They distinguish an accidental click from a deliberate completed action.
3. Compare the affected record field by field against two or three healthy users of the same role and era. Only fields that differ from all controls are regressions. This locks the repair to true deltas and becomes your client-facing proof that data is safe.
4. Repair only the confirmed differences. Watch for state stored in two places, and write both together.
5. Re-run the same read. The repaired record should match the healthy controls.
6. Report on the client board in plain language: answer the data-safety question first, under its own heading.

## Tone rules for incident communication

Answer the fear first: "Yes, the data is safe", then the evidence. Specific verification builds trust, while "everything looks fine" creates doubt. State severity in business terms. Never blame a person or a vendor in writing.

## The takeover audit

When a client hands you a codebase built by another agency or mostly by AI tools, run a read-only audit with strict lanes:

| Lane | Scope |
| --- | --- |
| Frontend | Architecture, dead code, bundle |
| Backend | Business logic, concurrency, structure |
| Data | Schema, migrations, access rules, erasure completeness |
| Infrastructure | Deploy, config, CI, scripts |
| Security | Authentication, authorisation, secrets, regulation |
| Trust | Test inventory, docs versus real code |

Alongside, the team lead drives the live app and reads the real emails, because static reading cannot catch a broken signup flow. Re-verify any lane's headline claim against the primary source before it goes in the report.

## Worked example

A takeover audit once showed that a stale compiled file sat beside its source and had drifted from it, missing a security setting added later. Reading the file by hand, not trusting the file list, found it.

## Checklist

- [ ] Read-only forensics finished before any write.
- [ ] Affected record compared with healthy controls.
- [ ] Both stores written when state lives in two places.
- [ ] Data-safety answer placed first in the report.
- [ ] Audit lanes have explicit exclusions.
- [ ] Headline findings re-verified at the source.

## Common mistakes

- Repairing before understanding the timeline.
- Fixing fields that vary naturally across healthy users.
- Reassuring without evidence.
- Passing an audit lane's claim into the report unchecked.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "A client asks you to review a draft email. What does that authorise?",
                                "options": [
                                    "Sending the email",
                                    "Showing the artifact for review only",
                                    "Scheduling the email",
                                    "Posting it publicly",
                                ],
                                "correct_index": 1,
                                "explanation": "Review means show the artifact. It is not send approval.",
                            },
                            {
                                "prompt": "A key is pasted into a chat. What is the right response?",
                                "options": [
                                    "Leave it, the chat is private",
                                    "Move it to an ignored environment file now and flag it for rotation",
                                    "Delete the chat only",
                                    "Email it to the team for safekeeping",
                                ],
                                "correct_index": 1,
                                "explanation": "Chat transcripts leak, so secure the value and rotate it.",
                            },
                            {
                                "prompt": "Why compare an affected record against several healthy users?",
                                "options": [
                                    "To find fields that differ from all controls, which are the true regression",
                                    "To copy their data",
                                    "To speed up the query",
                                    "To avoid writing a report",
                                ],
                                "correct_index": 0,
                                "explanation": "Cohort comparison separates regression from normal variation and doubles as proof of data safety.",
                            },
                            {
                                "prompt": "What comes first in an incident report to a non-technical client?",
                                "options": [
                                    "The code diff",
                                    "The root cause mechanism",
                                    "The answer to whether their data is safe, with evidence",
                                    "The vendor responsible",
                                ],
                                "correct_index": 2,
                                "explanation": "Answer the data-safety fear first, under its own heading, before any mechanism.",
                            },
                        ],
                    },
                },
            ],
        },
    ],
}
