# Varritech University: Enterprise Agency track, course 11
# Sources: courses/c05_client_board_and_handoff.py, skills client-mission-control-dashboard,
#          mission-control-update-claw, client-engagement-cadence, client-sprint-review-deck,
#          stripe-retainer-subscription-reminders, client-scope-dispute-reconciliation, client-deliverable-invoice-gate,
#          memory notes on mission control, retainers, support plans and disputes

COURSE = {
    "slug": "retain-and-expand-enterprise",
    "title": "Retain and Expand Enterprise Accounts",
    "subtitle": "Mission control reporting, QBRs, retainers and support plans, land-and-expand, and scope disputes you can settle on paper",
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
    "sort_order": 28,
    "published": True,
    "modules": [
        {
            "title": "Module 1: Mission Control Reporting",
            "lessons": [
                {
                    "title": "Curated beats raw: why the client gets a dashboard, not a board login",
                    "duration": "18 min",
                    "body_md": """Most agencies think transparency means giving the client a login to the project board. At enterprise scale this backfires. The client opens the board only when they are already worried, reads an uncurated snapshot of work in progress, and over-reads it. A card parked in "needs your input" while your team is mid-revision looks like a stall. You manufacture the anxiety you were trying to prevent.

## What the research actually supports

The studies behind "show the work" measured updates that were pushed to people, curated, and showed completed work. A raw board is the opposite: pulled, uncurated and in progress. The one exception is a client with a dedicated person tracking the project. A solo founder never has that person, and many enterprise sponsors do not either, because they run ten projects.

So the pattern we use is a curated surface that is derived from the board, not a window onto it. We call it mission control.

## What a client mission control shows

| Section | What it holds |
| --- | --- |
| What needs you | The client's own to-dos and decisions, each with the exact ask underneath |
| In flight | What we are building now, in plain words |
| Phase progress | Where the engagement is against its plan |
| Recent deliveries | Completed work, with links |
| Document library | Agreements, specs, decks, reports |

## The procedure

1. Confirm the agreement is signed and the first payment is in before you build anything for the client.
2. Build the project board with phases, dependencies and a timeline view. This is your internal source of truth.
3. Decide what the client should see. Show completed work and decisions needed. Leave out raw status churn.
4. Host the dashboard behind an unguessable address, with no login to manage, so a busy executive can open it from a message.
5. Push a short written update on a schedule and link to the dashboard from it. The update is the primary channel. The dashboard is the place to look for detail.

## Worked example

For Mitchell Martin, a $200M staffing firm established in 1984 that we built a live AI sales-call copilot for, the client has no seat on our project tool. The dashboard is where they see what we are building, what needs them, and where they request changes. After the kickoff deck was final, the rule became: new project information goes into mission control, not into a re-edited deck.

## Checklist

- [ ] Agreement signed and first payment verified.
- [ ] Board built internally, dashboard derived from it.
- [ ] Dashboard shows needs, in flight, deliveries and documents.
- [ ] Address is unguessable and the page is not indexed.
- [ ] A written update links to it every week.

## Common mistakes

- Giving the client a seat on the live board and calling it transparency.
- Mirroring every status change instead of curating.
- Building the dashboard before the agreement and payment are confirmed.
- Treating the dashboard as a replacement for the written update.""",
                },
                {
                    "title": "Rules for what a client dashboard may and may not show",
                    "duration": "20 min",
                    "body_md": """A client dashboard is a promise about tone as much as data. Every field you show is read by someone who is deciding whether to renew. These are the rules we learned the hard way across several enterprise and growth-stage clients. Each one exists because a real page once got it wrong.

## Rule one: never show hours on a fixed-price engagement

On fixed-price work, a time figure on a client-visible ticket is a bill, not a status. It invites arithmetic that has nothing to do with whether the work is good. When agents and automation do much of the execution, an hours figure may be machine runtime rather than anyone's effort. Show the outcome and the date, not the meter.

## Rule two: never make the agency look behind

Our own build tickets never carry an overdue label, even if their internal due date has passed. Internal dates are planning, not promises the client watches slip. The same spirit applies to the client's own items: the "what needs you" card never shouts "overdue" and never shows a past date. Instead, each item shows exactly what we need from them. For a to-do, that is the short list of what to send. For a waiting build card, it is our newest plain comment.

## Rule three: handed-over items drop out

A to-do the client has already handed over, for example one moved to review, disappears from "what needs you". Nothing erodes trust faster than asking for something you already have.

## Rule four: say what is true

A page that shows work as backlog when it is built reads as no progress. If the board lags reality, the dashboard lags with it. Lesson three covers how to keep it honest.

## The procedure

1. List every field on the dashboard and ask who reads it and what decision it supports.
2. Remove any field that exists to prove effort rather than inform a decision.
3. Strip hours, overdue labels and internal dates from our own work.
4. For every item that needs the client, write the exact ask underneath in plain language.
5. Test the page as the client would: on a phone, with no context.
6. Review the page again after any change to the shared template, because one deploy can change every client page at once.

## Worked example

| Before | After |
| --- | --- |
| "Build ticket, 12 days overdue" | "In flight now" |
| "Send assets (late)" | "What to send: logo files, two brand colours" |
| "16 hours of research" | "Research complete, findings attached" |

## Checklist

- [ ] No hour figures on fixed-price pages.
- [ ] No overdue wording on our work or theirs.
- [ ] Every client item shows its exact ask.
- [ ] Handed-over items removed.
- [ ] Page read on a phone by someone outside the project.

## Common mistakes

- Showing internal dates as commitments.
- Writing asks as ticket titles instead of plain requests.
- Updating the shared template without checking every client page.
- Leaving finished work off the page, so progress looks empty.""",
                },
                {
                    "title": "Keeping it true: the update claw and its guardrails",
                    "duration": "22 min",
                    "body_md": """A dashboard goes stale the moment people get busy. A stale page reads as no progress, and clients read what is in front of them. We had a board that showed eleven built features as backlog. The fix was a scheduled job that checks what actually happened and updates the board, and with it the dashboard. This lesson covers the design, because the guardrails matter more than the automation.

## What the job does

Each hour, for each client, the job reads new project notes and new commits in the repositories mapped to that client. It asks a model to propose ticket updates, filters the proposals through pure code guardrails, and writes the survivors to the board with an automatic tag. Because the dashboard renders the board live, a board write is the dashboard update.

## The guardrails

| Guardrail | Why |
| --- | --- |
| Evidence only from project notes and commit subjects | Opinions and preferences are not evidence |
| The supporting quote must exist verbatim | Stops invented justifications |
| Task must be on that client's lists | Stops cross-client writes |
| Status moves forward only, never to complete, never on closed tasks | Humans own completion |
| Client to-do list gets comments only | Never alter what the client owns |
| No renames, date changes, descriptions, creates or deletes | Limits the blast radius |
| Low confidence is dropped, middling confidence comments only, high confidence may move status | Match action to certainty |
| A cap on changes per run | Bounds mistakes |

## The procedure

1. Define the evidence sources and exclude everything else.
2. Run in dry mode first. It writes nothing and does not advance state.
3. Review a full run's proposals and drops against what you know to be true.
4. Switch to live writes, with the automatic tag on every change.
5. Keep one writer only. Two jobs updating the same board will fight.
6. Read the run log weekly and treat a drop as information.

## Worked example

The hourly job now runs in the cloud, not on a laptop, with the old local schedule disabled so there is exactly one writer. The founder's instruction was that every available mission control should always be up to date on project status. The guardrails are what make that safe to run unattended.

## Checklist

- [ ] Evidence sources named and everything else excluded.
- [ ] Dry run reviewed before any live write.
- [ ] Every automatic change is tagged.
- [ ] Only one job writes to each board.
- [ ] Run logs reviewed on a schedule.

## Common mistakes

- Letting the job mark work complete. That is a human decision.
- Accepting a model's justification without finding the quote.
- Running the same job on two machines.
- Treating automation as a substitute for the written update.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "Why does a raw board login often increase client anxiety?",
                                "options": [
                                    "It is slow to load",
                                    "It is read cold when the client is already worried, uncurated and without context",
                                    "It costs the client money",
                                    "It hides all progress",
                                ],
                                "correct_index": 1,
                                "explanation": "Pulled, uncurated, in-progress snapshots get over-read. Pushed, curated updates of completed work build trust.",
                            },
                            {
                                "prompt": "What should a client dashboard show for a fixed-price engagement instead of hours?",
                                "options": [
                                    "Hours in smaller type",
                                    "Outcomes and dates",
                                    "Nothing at all",
                                    "Contractor names",
                                ],
                                "correct_index": 1,
                                "explanation": "On fixed-price work an hours figure acts as a bill. Show outcomes and dates.",
                            },
                            {
                                "prompt": "Which action is outside what the update claw may do?",
                                "options": [
                                    "Comment on a task",
                                    "Move a status forward on high confidence",
                                    "Mark a task complete",
                                    "Tag its change as automatic",
                                ],
                                "correct_index": 2,
                                "explanation": "Status moves forward only and never to complete, because humans own completion.",
                            },
                            {
                                "prompt": "Why run the job in dry mode first?",
                                "options": [
                                    "It is faster",
                                    "It writes nothing, so you can review proposals before trusting live writes",
                                    "It uses less money",
                                    "It resets the board",
                                ],
                                "correct_index": 1,
                                "explanation": "Dry mode lets you check proposals and drops against reality without changing a board.",
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": "Module 2: Quarterly Business Reviews",
            "lessons": [
                {
                    "title": "Build a QBR around decisions, not activity",
                    "duration": "22 min",
                    "body_md": """A quarterly business review is the meeting where an enterprise sponsor decides whether to keep spending with you, spend more, or look elsewhere. Treat it as a sales call that happens to contain a report. The mistake most agencies make is to present everything they did. Your sponsor needs to take three things into their own meeting upstairs: what changed, what it is worth, and what to decide.

## The cover is the whole report

We use the same two-layer structure as the weekly update, scaled up. The cover holds a traffic light, the finding of the quarter (not the activity), the top issues and risks that have a decision attached, the decisions needed, and what is next. Full detail follows underneath for anyone who wants it. It is one document, never two versions tailored to different readers, because two versions is how you end up telling two people different things.

## Report outcomes and commitments, never volume

A reply rate invites thirty minutes of explaining normal variance. A cost per qualified outcome ends the argument. The number either works or it does not. Choose measures that map to the client's own goals, agreed in writing at the start.

## The house deck format

Our sprint review deck follows a fixed order that clients recognise: cover, section slides, ticket statistics, enhancement work delivered, bugs resolved, results and numbers, our updates, next steps, and a closing slide. Any agenda points the client gives for a specific call override the template sections, while the look stays. Every deck is the animated, branded HTML deck standard rather than a slide file.

## The procedure

1. Pull the live board and the delivery record for the quarter. Do not write from memory.
2. Reconcile last quarter's "next" items. Name every one that slipped before the client finds it.
3. Write the cover first: the finding, the risks that need a decision, the decisions.
4. Build the deck from the template, with the client's agenda points first.
5. Send the document ahead, so the meeting is for deciding, not reading.
6. Close the meeting with decisions recorded and owners named.

## Worked example

| Weak QBR slide | Strong QBR slide |
| --- | --- |
| 140 tickets closed | Support response now fits the contract's first-response window |
| Many posts published | Cost per qualified conversation, against the client's target |
| Roadmap for next year | Three options, one recommendation, a decision date |

## Checklist

- [ ] Cover states the finding, risks with decisions, and decisions needed.
- [ ] Measures are outcomes agreed at kickoff.
- [ ] Every slipped item from last quarter named.
- [ ] Document sent before the meeting.
- [ ] Decisions and owners recorded in writing after.

## Common mistakes

- Presenting a list of everything done.
- Listing risks with no decision attached.
- Introducing a new measure the client never agreed to.
- Leaving the meeting without a recorded decision.""",
                },
                {
                    "title": "Run the weekly loop so the QBR has no surprises",
                    "duration": "22 min",
                    "body_md": """A QBR goes well when it contains nothing the sponsor has not already seen. That is only possible if the weekly loop runs without gaps. The loop is: agenda from the live board, the call, the recording, the board update, and the pushed written update. Skip any link and the quarter fills with surprises.

## The call is a decision-forcing function

Not everyone reads the written update. That is the reason the call exists. The call is where you corner the decisions the client has been avoiding, not where you read the report aloud a second time. If no decision is pending, cancel the call. A standing meeting with nothing to decide teaches the client that your meetings are optional.

Have the client present the items waiting on them instead of you reading their list back. One practitioner reported client-owned item update rates rising from 20% to 90% on that change alone. It is a single anecdote and costs nothing to try.

## Budget effort against anxiety

Communication overhead scales with client anxiety, not project complexity. A smooth project with a nervous executive needs more contact than a messy one with a trusting client.

## The procedure

1. Build the agenda from the board, not from memory. Pull everything due before the next call, everything waiting on the client, everything in revisions and every open change request.
2. Hold the call. Open with the decisions, not the status.
3. Pull the recording and read the transcript, not just the summary. Commitments live in the exact words.
4. Move statuses and post plain-language comments on the board.
5. File any new request into the change requests list as a new request.
6. Send the written update the same day. The subject line is the report: "On track; need your decision on pricing by Friday" says everything.
7. If dates moved, rebaseline the plan properly instead of editing ad hoc.

## The failure signature

A commitment from last week that silently disappears. Reconciling every prior "next" item, including the ones that slipped, is the single test that separates a real status report from a performance. Name the slip before the client finds it.

## Worked example

| Step | Artifact | Owner |
| --- | --- | --- |
| Agenda | Board export of open and waiting items | Delivery lead |
| Call | Decisions list | Account lead |
| After call | Updated board, filed requests | Delivery lead |
| Same day | Written update with decision subject line | Account lead |

## Checklist

- [ ] Agenda built from the live board.
- [ ] Call cancelled when no decision is pending.
- [ ] Transcript read, commitments extracted.
- [ ] Board and requests updated the same day.
- [ ] Written update sent with a decision subject line.
- [ ] Every prior "next" item accounted for.

## Common mistakes

- Reading the report aloud on the call.
- Keeping a standing meeting with nothing on the agenda.
- Summarising from memory instead of the transcript.
- Letting a slipped item go unmentioned.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "What belongs on the cover of a QBR document?",
                                "options": [
                                    "Every ticket closed",
                                    "The finding, risks with decisions attached, and decisions needed",
                                    "The team's hours",
                                    "A year-long roadmap",
                                ],
                                "correct_index": 1,
                                "explanation": "The cover is the whole report: finding, decisions and next steps, with detail beneath.",
                            },
                            {
                                "prompt": "No decision is pending before the weekly call. What do you do?",
                                "options": [
                                    "Hold it and read the report aloud",
                                    "Cancel the call",
                                    "Invite more people",
                                    "Postpone indefinitely",
                                ],
                                "correct_index": 1,
                                "explanation": "A meeting with nothing to decide teaches the client that meetings are optional.",
                            },
                            {
                                "prompt": "Why read the call transcript and not only the summary?",
                                "options": [
                                    "Summaries are always wrong",
                                    "Commitments live in the exact words",
                                    "It is required by law",
                                    "It makes the board shorter",
                                ],
                                "correct_index": 1,
                                "explanation": "Commitments and decisions are in the verbatim, which summaries compress away.",
                            },
                            {
                                "prompt": "What is the failure signature of a weak status report?",
                                "options": [
                                    "It is too short",
                                    "A commitment from last week silently disappears",
                                    "It uses a traffic light",
                                    "It is sent on Friday",
                                ],
                                "correct_index": 1,
                                "explanation": "Reconciling every prior next item, including slipped ones, separates a real report from a performance.",
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": "Module 3: Retainers and Support Plans",
            "lessons": [
                {
                    "title": "Structure a retainer or support plan an enterprise will sign",
                    "duration": "22 min",
                    "body_md": """After a build, an enterprise client asks the same question: who looks after this? A well-structured support plan answers it and turns a project into recurring revenue. The structure matters more than the price, because a vague plan breeds disputes in month three.

## Two documents, not one

Our support agreements use a framework agreement plus an order form. The framework sets the rules and carries the plan matrix. It does not by itself obligate the client to any tier. The tier lives in the order form. We once had a client who signed the framework and never received an order form, which left zero defined hours. Answering "what hours do they have" from the framework alone would have been wrong. Always check that the order form exists.

## The plan matrix

| Tier | Hours per month | Coverage | First response | Fee per month |
| --- | --- | --- | --- | --- |
| Launch | 8 | Weekday daytime | 24h | $895 |
| Growth | 40 | Six days, extended hours | 4h | $2,590 |
| Enterprise | 40 with rollover | 24 hours, every day | 2h | $3,175 |
| Mission Critical | 80 with rollover | 24 hours plus live assist | 30 minutes for top priorities | $14,599 |

Hours are consumed in fifteen-minute increments and cover engineering, operations, communication and deployment. Launch and Growth do not roll over. Higher tiers roll over for one month. Tier changes take effect the next billing cycle with no change fee. Higher tiers carry larger service credits if response targets are missed.

## Note on positioning

Varritech prices builds as a one-time price with capacity built in, and does not attach monthly fees to build proposals. Support and growth retainers are sold as separate, explicit agreements, such as a monthly growth retainer for ads creation and scaling. Decide this line for your own agency and keep it consistent.

## The procedure

1. Sell the build as a standalone price.
2. At handover, present the support options as a separate order form.
3. Match the tier to the client's real need: coverage hours and response times, not hour counts alone.
4. State the rollover rule, overage rate and billing day in the order form.
5. Name the retainer's services line by line.
6. Calendar the renewal and the tier review.

## Worked example

A monthly growth retainer at $1,000 covers three named services: ads creation and scaling, strategy, and executive advisory and team support. The name matters. We replaced a vaguer label with "Executive advisory and team support" so the invoice describes what the client receives.

## Checklist

- [ ] Framework and order form both signed.
- [ ] Tier, hours, rollover and overage written in the order form.
- [ ] Response times and coverage stated.
- [ ] Services named line by line.
- [ ] Renewal date calendared.

## Common mistakes

- Treating the framework as the plan.
- Selling hours without response times.
- Leaving overage undefined.
- Naming the retainer so loosely the client cannot say what it covers.""",
                },
                {
                    "title": "The hours bank: bill only what was delivered",
                    "duration": "20 min",
                    "body_md": """A support plan with a fixed number of hours needs a bank the client can see. Without it, hours become a rumour. With it, every conversation about overage or renewal starts from a shared number. The central rule, learned through a mistake, is to bill only work that has actually been delivered.

## The rule

On a flat monthly hours plan, with no rollover, the bank counts only tickets in delivered statuses. Tickets queued for the sprint, in progress or in review do not count. A deny-list approach, which counts everything except a few statuses, will bill queued work the moment someone adds a new status. We replaced it with an allow-list: only staging, production, completed, complete, closed and done count. After that fix, a client page that had shown 78 of 40 hours showed the true 44.

## The side effect to remember

Moving a ticket to staging raises the visible monthly total and the amount owed at once. After any status move, report the new total and the money. A bank that must always be accurate needs a person who checks it.

## Make it visible, and make payment easy

A client who can see the bank, and can pay any amount toward overage or toward other services at any time, rarely argues about the bill. We pair the bank with a choose-your-amount payment link, and with an option to apply banked hours toward other work such as proposals or a redesign.

## The procedure

1. Define what counts: list the delivered statuses in the order form.
2. Define the start date of the bank. Do not retroactively present months of unbilled overage on a page the client has not seen before. Decide deliberately whether to surface past overage.
3. Show the month's hours used against the plan, and the amount owed.
4. Set the overage rate in writing. If you honour an earlier rate, say so, because the contract rate and the rate actually charged can differ.
5. Add a payment path: a link that accepts any amount at or above the hourly rate.
6. Audit the bank after each status move.

## Worked example

| Status | Counts toward the bank? |
| --- | --- |
| This sprint | No |
| In progress | No |
| In review | No |
| Staging | Yes |
| Production | Yes |
| Done | Yes |

## Checklist

- [ ] Allow-list of delivered statuses written down.
- [ ] Bank start date chosen on purpose.
- [ ] Hours used and amount owed visible to the client.
- [ ] Overage rate stated, with any honoured rate noted.
- [ ] Payment link available.
- [ ] Totals checked after status moves.

## Common mistakes

- Counting queued work as billed.
- Letting a contract rate and an actual rate disagree without saying so.
- Presenting a surprise back-bill on a first view of the page.
- Hiding the bank, so hours stay a rumour.""",
                },
                {
                    "title": "Invoice it so it gets paid: recurring billing and reminders",
                    "duration": "22 min",
                    "body_md": """A retainer you cannot collect is a hobby. Enterprise finance teams pay on their own schedule, through their own process, and chase reminders only when reminders arrive. Our setup makes the invoice predictable, the reminders automatic and the payment method reusable.

## The pattern

A monthly retainer runs as a subscription that sends an invoice rather than charging a card automatically. That fits enterprise accounts payable, who want a document to approve. Key settings: collection by sending an invoice, seven days to pay, and both card and bank transfer as payment methods. The first invoice starts as a draft and finalises on its own after about an hour, so finalise and send it by hand if you need it out now.

## Save the payment method on every charge

Every charge must leave a reusable payment method on the client's one customer record. For subscriptions, set the save-on-subscription option. For one-off payments and payment links, set future off-session use and attach a customer. Then verify, after payment, that a method is actually saved. We learned this when a client paid a large invoice by bank transfer and nothing was stored, so we could not charge their monthly plan on file.

When a client has several saved methods, use the one that last succeeded rather than the default. A default that has been declining repeatedly will keep failing.

## Automatic reminders

One shared job re-sends open invoices at set points around the due date: three days before, one day before, on the day, then two, five, nine, fourteen, twenty-one and thirty days after. State is recorded so no reminder repeats. The reminders come from the payment system, not from a founder's mailbox. For a new client, add the subscription to the list. It stops by itself when the invoice is paid.

## The procedure

1. Find or reuse the client's one existing customer record. Check old subscriptions are ended.
2. Create the product, the monthly price and the invoice-sending subscription.
3. Finalise and send the first invoice. Keep the hosted link and the PDF.
4. Add the subscription to the reminder job and run it once by hand.
5. Send a cover email with the link, the PDF, the list of services, the due date and the billing day.
6. Verify after payment that a method was saved.

## Worked example

The invoice document shows only the product name, not the subscription description. So the services are listed in the cover email. Without that, the finance contact sees a line with no explanation.

## Checklist

- [ ] One customer record per client.
- [ ] Invoice-sending subscription with seven days to pay.
- [ ] First invoice sent with link and PDF.
- [ ] Subscription added to the reminder job.
- [ ] Payment method confirmed saved after payment.

## Common mistakes

- Charging a card automatically on an enterprise account without consent.
- Relying on the default payment method.
- Sending reminders from a personal mailbox.
- Putting the services only in a field that does not print.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "A client signed the support framework but no order form exists. How many hours do they have?",
                                "options": [
                                    "40",
                                    "8",
                                    "Zero defined hours until an order form sets a tier",
                                    "Unlimited",
                                ],
                                "correct_index": 2,
                                "explanation": "The framework does not obligate any tier. The tier lives in the order form.",
                            },
                            {
                                "prompt": "Which tickets count toward the hours bank?",
                                "options": [
                                    "Every ticket on the board",
                                    "Only tickets in delivered statuses",
                                    "Only tickets created this month",
                                    "Tickets the client viewed",
                                ],
                                "correct_index": 1,
                                "explanation": "An allow-list of delivered statuses prevents queued work from being billed.",
                            },
                            {
                                "prompt": "What should you check after a client pays a large invoice?",
                                "options": [
                                    "That the PDF is blue",
                                    "That a reusable payment method was saved to their customer record",
                                    "That the invoice is deleted",
                                    "That reminders continue",
                                ],
                                "correct_index": 1,
                                "explanation": "Every charge must save a payment method so recurring plans can be charged on file.",
                            },
                            {
                                "prompt": "Why use an invoice-sending subscription for an enterprise retainer?",
                                "options": [
                                    "It avoids all fees",
                                    "It gives accounts payable a document to approve and pay on their own schedule",
                                    "It prevents reminders",
                                    "It skips contracts",
                                ],
                                "correct_index": 1,
                                "explanation": "Enterprise finance teams expect an invoice to approve, not a surprise card charge.",
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": "Module 4: Land and Expand",
            "lessons": [
                {
                    "title": "Turn change requests into a pipeline",
                    "duration": "20 min",
                    "body_md": """Expansion rarely arrives as a big proposal. It arrives as a small request on a Tuesday. Most agencies treat those requests as interruptions. A better view is that each request is a purchase signal, and your job is to make it easy to ask and easy to say yes. This lesson turns the change request into a pipeline.

## Quote everything, including the no-charge items

The best scope control in the client board doctrine is also the most counter-intuitive: give every request a price, even when the price is zero. Every client request lands on a second list next to the delivery board and comes back within two business days with three answers: what it costs, what it does to the end date, and what you would do instead if it replaces something already scoped.

A quote of zero keeps the ritual intact: every change is acknowledged, priced and approved, without setting the precedent that changes cost nothing. It also removes a quiet failure: the client who never asks because they fear it will cost them. Those requests do not vanish. They turn into disappointment at the end.

## The scope card

For a client with no seat on our project tool, the dashboard shows what we are building, with the features locked after a final discovery call. Below it is a request form with two paths: a change order for this build, or save it for the next version. Requests become tasks on a change requests list with a status of new request, and tags marking where they came from and which path they took. Each carries the same sections: the request, the quote, the effect on the end date, what it displaces and when it is done.

## The procedure

1. Lock the feature list after discovery and show it on the dashboard.
2. Give the client one place to request changes.
3. Acknowledge within the response window and quote within two business days.
4. Offer the choice: change order now, or next version.
5. Keep declined or parked ideas visible in a not-doing column. A parked idea that stays visible reads as deferred. A deleted one reads as ignored.
6. Review the list monthly for patterns that suggest a larger offer.

## Worked example

| Client request | Quote | Path |
| --- | --- | --- |
| Small copy change | Zero, noted | Included |
| New integration | Priced, end date effect stated | Change order |
| Mobile app idea | Parked with a note | Next version |

## Checklist

- [ ] Feature list locked and visible.
- [ ] One request channel.
- [ ] Every request quoted in two business days, including zero.
- [ ] Parked ideas visible, not deleted.
- [ ] Monthly review of request patterns.

## Common mistakes

- Doing small changes without a quote and setting a no-charge precedent.
- Refusing with "out of scope" instead of pricing.
- Deleting declined ideas.
- Never reading the request list for patterns.""",
                },
                {
                    "title": "The expansion ladder: continuity, phase two and the clean exit",
                    "duration": "22 min",
                    "body_md": """Enterprise accounts expand along a path you can plan. The path has three parts: continuity while the first system runs, a second phase that builds on it, and an exit that is so clean it makes the client want to come back. This lesson sets out each part and the proof that earns the next conversation.

## Continuity without forcing a subscription

For our own build proposals, continuity is not a monthly fee. It is the list of ways a client moves up: a tier upgrade where they pay the difference, a rollover credit toward a second phase, and the next build. A client who wants to own and run the system in house is not pushed into a plan. A client who wants help can sign a separate support or growth agreement. Pick the stance that fits your agency and state it consistently.

## Phase two grows from phase one's evidence

An expansion proposal should cite what the first project did, in the client's own measures. Proof must be real and attributed. Our approved enterprise claims include Rockefeller Center, with 1.2M active users in 90 days and 38M events in 90 days, and Plentiful, which connected 1.2M people to food resources, with a reservation system for 576 pantries across New York City and more than 7.5M visits. In each case Cristiano Varriale served as technical lead. Never invent a number for a client you are talking to. If you lack a figure, describe the method for finding it.

## The exit as a sales asset

The Transition and Handoff program is a fixed fee over two months. Month one is execution: sweep, transfer and stand up. Month two is support, with the incoming team's access to ours. The promise is that nothing is handed over until their team can run it. A fixed fee removes the argument at the moment goodwill is most valuable. Clients who experience a calm exit remember it, and often return.

## The procedure

1. During the first project, record outcomes in the client's own measures.
2. At the review, present a short list of next options and a recommendation.
3. Price each option as a separate, clear offer. Allow a credit toward the next phase where it fits.
4. Offer continuity choices, not a single required plan.
5. If the engagement ends, run the transition as a fixed-scope program and hold a closing review.
6. Keep the relationship warm with a dated check-in.

## Worked example

| Stage | Offer | Client benefit |
| --- | --- | --- |
| Run | Support or growth agreement | Fast response and steady improvement |
| Build more | Phase two with credit | Faster start, no re-discovery |
| Own it | Transition program | A team that can run it alone |

## Checklist

- [ ] Outcomes recorded in the client's own measures.
- [ ] Next options presented with one recommendation.
- [ ] Continuity offered as choices.
- [ ] Proof limited to approved, attributed claims.
- [ ] Exit program scoped as fixed fee with a definition of done.

## Common mistakes

- Pitching phase two before showing phase one's evidence.
- Quoting a result you cannot source.
- Pushing a plan on a client who wants to own the system.
- Treating the exit as billable ad hoc work.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "Why quote a request at zero instead of just doing it?",
                                "options": [
                                    "To avoid paperwork",
                                    "To keep every change acknowledged and approved without setting a no-charge precedent",
                                    "To hide the work",
                                    "To delay the project",
                                ],
                                "correct_index": 1,
                                "explanation": "A zero quote preserves the ritual of pricing and approval and avoids teaching the client that changes cost nothing.",
                            },
                            {
                                "prompt": "What should happen to an idea you will not do now?",
                                "options": [
                                    "Delete it",
                                    "Park it visibly, so it reads as deferred",
                                    "Ignore it",
                                    "Promise it at no charge later",
                                ],
                                "correct_index": 1,
                                "explanation": "A parked idea that stays visible reads as deferred. A deleted one reads as ignored.",
                            },
                            {
                                "prompt": "What is the safest way to use proof in an expansion proposal?",
                                "options": [
                                    "Round numbers up",
                                    "Use only approved, attributed claims and describe method where there is no number",
                                    "Quote competitors' results",
                                    "Leave proof out",
                                ],
                                "correct_index": 1,
                                "explanation": "Never invent a number. Use sourced claims, or describe how you would measure.",
                            },
                            {
                                "prompt": "What defines done on a transition program?",
                                "options": [
                                    "The checklist is complete",
                                    "The incoming team can actually run the system",
                                    "A fixed date passes",
                                    "The invoice is paid",
                                ],
                                "correct_index": 1,
                                "explanation": "Nothing is handed over until the client's team can run it. Done is the client's capability.",
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": "Module 5: Scope Disputes",
            "lessons": [
                {
                    "title": "Reconcile before you argue",
                    "duration": "24 min",
                    "body_md": """Sooner or later an enterprise client will refuse to approve a quote because they say the work was already in the original scope. Money is gated on your answer. The temptation is to defend your estimate. Do not. The answer lives in three places the client can also check, so any spin gets caught.

## Rule zero: use the document that binds you hardest

The client will cite the document they have to hand, often a thin specification. There is usually a signed scope exhibit that is more specific and concedes more. Reconcile against that one, and say that you are doing so. Conceding on the stronger document turns a price cut into a demonstration of rigour.

Find every candidate, then check which copy was actually executed. Filenames lie. Check each file for a signature envelope, since the unnumbered file is often the unsigned template. An exhibit may also live off disk, in a document tool or an email attachment. Then check who authored it. If the client wrote and requested the exhibit, a single email thread is a stronger rebuttal than the clause. Read the precedence clause and quote it, because it says which document wins.

## The three inputs, in order

1. What was committed: the signed exhibit, clause by clause, verbatim.
2. What was paid: the invoice ledger, separated by line description and not by date, because two workstreams can share an amount and a week.
3. What ships: search the real code per disputed item, on the active branch and not just the main one.

If the original scope was paid to term, anything that was committed and is still missing cannot be re-billed. That sentence often decides the negotiation.

## The procedure

1. Do not reply from your estimate. Pause the quote.
2. Collect every candidate scope document and confirm which is signed.
3. Read the precedence clause.
4. Extract commitments, ledger lines and code evidence into one table.
5. Reprice honestly: concede what was committed, quote what is new.
6. Send the table, not an argument.

## Worked example

| Item | Committed? | Paid? | In the code? | Verdict |
| --- | --- | --- | --- | --- |
| Feature A | Yes, signed exhibit | Yes | Yes | Included |
| Feature B | Yes | Yes | No | Owed, not re-billable |
| Feature C | No | No | No | New, quoted |

## Checklist

- [ ] All candidate documents found and signature checked.
- [ ] Precedence clause quoted.
- [ ] Ledger split by line description.
- [ ] Code searched on the active branch.
- [ ] Reply is a table with a verdict per line.

## Common mistakes

- Arguing from your own estimate.
- Using the document the client cited instead of the stronger one.
- Judging the ledger by date proximity.
- Searching only the main branch for work done elsewhere.""",
                },
                {
                    "title": "Prevent the dispute: a symmetric clock and a written record",
                    "duration": "20 min",
                    "body_md": """The cheapest dispute is the one that never starts. Most enterprise disputes come from the same cause: one party quietly banking grievances and producing them at the end, when nothing can be fixed and the only available response is a fight. Three habits from our client board doctrine stop that.

## Make the response clock symmetric

Set two business days each way. A miss on either side moves the end date by the same amount, and both parties acknowledge it in writing at the time. Some agencies attach escalating fines. The important part is that you apply them to yourself, crediting the invoice when the delay is yours. The symmetry turns it from a punishment into a trust instrument. At smaller engagement sizes you can skip the money and keep the mechanism.

The problem it solves is real. Projects delayed by the client, where nobody recorded it at the time, are remembered months later as agency failures.

## Keep a compliance register

Our service agreement for the Scalewright method includes a rule that a failure not reported in the weekly report at the time it happened cannot be raised later. Both clauses, the response clock and the register, exist to prevent the same thing: a grievance that surfaces only at the end. Record it when it happens, in writing, or you do not have it.

## Front-load what needs the client

Every task that depends on the client, such as a decision, an asset, calendar time or an approval, goes into week one and stays visible from day one, whether or not you need it yet. Have them present those items at the sync. Asking for their calendar in week three is how a week disappears.

## The procedure

1. Put the two-day response clock in the agreement.
2. Add the client's dependencies to week one of the plan.
3. Record every delay, on either side, in the weekly update at the time it occurs.
4. Have both parties acknowledge a date movement in writing.
5. Summarise open acknowledgements at each quarterly review.
6. Close the engagement with a reconciliation, not a surprise.

## Worked example

| Event | Written record | Effect |
| --- | --- | --- |
| Client approval arrives two days late | Weekly update notes the delay | End date moves two days |
| Our review arrives one day late | Weekly update notes it, invoice credited | End date moves one day |
| Grievance raised at month six, never recorded | None | Cannot be raised |

## Checklist

- [ ] Two-day response clock in the agreement.
- [ ] Client dependencies visible from week one.
- [ ] Every delay recorded the day it happens.
- [ ] Date moves acknowledged in writing by both sides.
- [ ] Open items reviewed at each QBR.

## Common mistakes

- Writing a clock that only binds the client.
- Recording delays weeks later from memory.
- Treating the register as a weapon rather than a shared record.
- Asking for client time only when you need it.""",
                },
                {
                    "title": "Payment disputes and the invoice gate",
                    "duration": "22 min",
                    "body_md": """Some disputes are not about scope. They are about money: an invoice that sits unpaid, or a card payment the client's bank is reversing. Both have a disciplined response. Neither involves anger. This lesson covers the two tools we use: the invoice gate for unpaid work, and dated evidence for card disputes.

## The invoice gate

When an invoice is overdue, you can switch off the client's hosted deliverables, such as proposals, audits, handoff sites and agreements, and replace every address with a notice. The notice says please pay the invoice to view the information and opens the hosted invoice. When payment arrives, you restore everything with one command.

The procedure:

1. Find every project. Page through all of them, because the memory of what exists is usually incomplete. One client had six projects when our notes listed four.
2. Find the open invoice and confirm it is unpaid and past due.
3. Record the pre-gate production deployment of each project and write one restore line per project before you deploy anything.
4. Build the notice with a rewrite that sends every path to it, set not to be indexed or cached. The rewrite is what stops deep links and file downloads.
5. Deploy per project from a scratch copy, never from the deliverable's own source.
6. Verify by request that the root, a known deep path and a fake file path all return the notice.
7. After payment, confirm in the payment system, run the restore and verify again.

Use this tool sparingly and calmly. It is a clear consequence, not a threat.

## Card disputes

When a bank reverses a payment, submit evidence that is dated and honest. Include the signed agreement, the delivery record, the communication thread and the policy as it stood on the date of purchase. Identify the weak point in your own case before you submit. In one dispute the customer had asked by email to cancel before the charge, which made a loss likely, and the right move was to submit accurate evidence, not to exaggerate.

## Verify disputed facts

If a client says the wrong file was published or uploaded, do not assume either side is right. Compare a checksum of the local file against the remote object, or file size and duration for video, and state the literal values.

## Worked example

| Situation | Response |
| --- | --- |
| Invoice overdue past reminders | Gate, then restore on payment |
| Card payment reversed by bank | Dated evidence, honest weak points |
| Dispute over which file shipped | Checksum comparison |

## Checklist

- [ ] All projects found, not just the ones remembered.
- [ ] Restore lines written before deploying the gate.
- [ ] Gate verified on root, deep path and fake file path.
- [ ] Restore run and verified after payment.
- [ ] Card dispute evidence dated and accurate.

## Common mistakes

- Gating some projects and missing others.
- Deploying the gate from the deliverable's own folder.
- Overstating a weak card dispute.
- Arguing about a file instead of comparing checksums.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "A client cites a thin spec, but a signed exhibit is more detailed. Which do you reconcile against?",
                                "options": [
                                    "The client's thin spec",
                                    "Your own estimate",
                                    "The signed exhibit that binds you hardest, and say so",
                                    "Whichever is cheaper",
                                ],
                                "correct_index": 2,
                                "explanation": "Conceding on the stronger document turns a price cut into a demonstration of rigour.",
                            },
                            {
                                "prompt": "If the original scope was paid to term, what follows for a committed but missing item?",
                                "options": [
                                    "It can be re-billed",
                                    "It cannot be re-billed",
                                    "It is dropped from the contract",
                                    "It becomes a new project",
                                ],
                                "correct_index": 1,
                                "explanation": "A paid-to-term scope means committed work that is still missing is owed, not re-billable.",
                            },
                            {
                                "prompt": "What makes a response clock a trust instrument rather than a punishment?",
                                "options": [
                                    "It is secret",
                                    "It binds both parties, and you credit the invoice when the delay is yours",
                                    "It only applies to the client",
                                    "It carries large fines",
                                ],
                                "correct_index": 1,
                                "explanation": "Symmetry is what makes it a trust instrument.",
                            },
                            {
                                "prompt": "Before deploying an invoice gate, what must you record?",
                                "options": [
                                    "The client's passwords",
                                    "The pre-gate production deployment of each project, with a restore line",
                                    "Nothing",
                                    "A press release",
                                ],
                                "correct_index": 1,
                                "explanation": "A restore line per project, written before the gate deploys, makes restoring a single step.",
                            },
                        ],
                    },
                },
            ],
        },
    ],
}
