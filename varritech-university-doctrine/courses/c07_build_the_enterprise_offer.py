# Varritech University: Enterprise Agency track, course 7 (sort_order 24)
# Frameworks: Alex Hormozi, $100M Offers (Grand Slam Offer) and $100M Money Models.
# Facts: Varritech skills (grand-slam-offer, money-model, proposal-pricing-escalator,
# stripe-retainer-subscription-reminders) and memory files named in the task.

COURSE = {
    "slug": "build-the-enterprise-offer",
    "title": "Build the Enterprise Offer",
    "subtitle": "Turn your position into a priced, guaranteed, well-named offer with a paid diagnostic, a pilot, and a retainer, using Hormozi's Grand Slam Offer and Money Model",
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
    "sort_order": 24,
    "published": True,
    "modules": [
        {
            "title": "Module 1: The Value Equation for Enterprise Buyers",
            "lessons": [
                {
                    "title": "Dream outcome and likelihood across a buying committee",
                    "duration": "18 min",
                    "body_md": """Alex Hormozi's value equation says value rises with the dream outcome and the perceived likelihood of getting it, and falls with time delay and effort. For a small buyer, one person feels all four. In enterprise, four or five people feel them differently. This lesson shows you how to run the top half of the equation for a committee.

## The equation

Value = (dream outcome x perceived likelihood) divided by (time delay x effort and sacrifice).

You raise the top with a bigger outcome and more proof. You lower the bottom with speed and with work the client does not have to do.

## Each person on the committee wants something different

| Role | Dream outcome | What raises their sense of likelihood |
| --- | --- | --- |
| Executive sponsor | A visible win with their name on it | Named clients like theirs |
| Operator who uses it | Less repetitive work | A demo on their own data |
| Security or IT reviewer | No new risk | A clear data and access description |
| Procurement | A defensible choice | Standard terms, a clear scope, comparable pricing |
| Finance | A number that pays back | A cost against an existing cost |

## Build the committee version of your outcome

1. List the four to five people who sign off in your target accounts.
2. For each, write what they personally want in one sentence, in their words.
3. Write one core outcome that all of them can accept. It is usually the sponsor's.
4. Write a supporting outcome for each other role.
5. Next to each, list the proof that makes it believable. Use only claims from your proof library.
6. Cut anything that no role asked for.

## Worked example: recruiting

For a staffing firm, the sponsor wants more revenue per recruiter. The recruiter wants better calls with less prep. The IT reviewer wants client and candidate data handled safely. Varritech's proof for the first two is Mitchell Martin, a $200M staffing firm established in 1984, which uses Gene, a live AI copilot for sales calls built by Varritech. The offer for that buyer type therefore leads with the sales-call copilot, and handles data questions in a separate paragraph.

Notice what the offer does not say. It does not promise a revenue number. A result guarantee belongs only where you control the whole funnel. The outcome is stated as the capability delivered, and the proof is a named case.

## Raise likelihood without hype

- Show a named case from a similar firm.
- Show a working prototype or a recorded demo.
- State the plan in dated milestones.
- Name who on your team will do the work.

## Checklist

- [ ] I listed the committee roles in my target accounts
- [ ] I wrote each role's dream outcome in their words
- [ ] I chose one core outcome the whole committee can accept
- [ ] I attached proof from my library to each outcome
- [ ] I removed anything no role asked for

## Common mistakes

- Writing one outcome for one person and ignoring the rest of the committee.
- Using the technology as the outcome, such as an AI platform.
- Promising a result you do not control.
- Burying the proof in an appendix.
- Treating security and procurement as obstacles instead of buyers with their own outcomes.""",
                },
                {
                    "title": "Shrink time delay and effort",
                    "duration": "18 min",
                    "body_md": """Most agencies work on the top of the value equation, with more proof and bigger promises. The bottom is where enterprise offers win. Large buyers are tired and short of time. An offer that shows value in weeks and asks little of them beats a bigger promise that needs a lot of their effort.

## Time delay: the clock the buyer feels

Time delay is the gap between signing and the first real benefit. Shorten it in three ways.

1. Show a first result early, even a small one, such as a working prototype on their data.
2. Put dated milestones in the offer so the buyer can see the path.
3. Start work before the final contract when the risk is low, with a paid first step.

## Effort and sacrifice: what you ask of them

Effort is every meeting, approval, file and decision the buyer has to supply. Lower it by taking on the work.

| Effort the buyer fears | How the offer removes it |
| --- | --- |
| Writing a detailed brief | You run a structured discovery call and write the brief for them. |
| Many stakeholder meetings | You schedule two fixed sessions and send a short written summary. |
| Learning a new tool | You deliver it done for them, with a short training. |
| Managing a vendor | One named lead and a weekly written update. |

## Rewrite your offer for speed and ease

1. Write the buyer's date: when do they feel the first benefit?
2. Cut that date by changing the first deliverable, not by cutting quality.
3. List every ask you make of the client. Mark each as required or convenient.
4. Take on the convenient ones.
5. Write the speed and ease into the offer headline, not the fine print.

## Worked example: the Varritech install

The Varritech 6-Week CTO Installation design (July 2026) treated time and effort as the core of the offer. The build ran in weeks one to four, training the founder inside their own repository ran in weeks three to six, and a 90-day decision layer followed. The client's effort was limited to two working sessions a week on their own app. The whole sequence was stated up front with dates, so the buyer could picture the finish line.

For a different Varritech build, the AI workforce, the sale sells a stated number of agents rather than an open timeline: a current package of $8,000 for 10 agents, one time. The clear boundary is itself a way of reducing the buyer's effort, because there is nothing to scope.

## Checklist

- [ ] I wrote the date the buyer feels the first benefit
- [ ] I shortened it with an early deliverable
- [ ] I listed every ask I make of the client
- [ ] I took on the convenient asks
- [ ] I put speed and ease in the offer headline

## Common mistakes

- Promising speed you cannot deliver, which breaks trust on day one.
- Asking the client to write the brief.
- Leaving the timeline vague so the buyer fills in the worst case.
- Hiding the effort you ask for until after signature.
- Cutting quality to cut time.""",
                },
                {
                    "title": "Problem, solution and the stack",
                    "duration": "20 min",
                    "body_md": """A strong offer is a list of problems, each paired with a solution, then stacked into one offer with a name. Hormozi calls the method problems to solutions to the value stack. For an enterprise buyer, this is how a vague capability turns into a purchasable package.

## The method in plain steps

1. Start with a market that has money, urgent pain and a way to reach them. Hormozi's rule is that the market matters more than the offer.
2. List every problem a buyer in that market meets on the way to the outcome. Include small ones, such as data access, approvals and training.
3. Turn each problem into a solution, and name it.
4. Decide how each solution is delivered: you do it, you do it with them, or you give them a tool.
5. Order the solutions by the buyer's timeline.
6. Add a price to the whole, not to each piece.

## A worked table: Varritech for Recruiting

| Problem the firm has | Solution in the offer |
| --- | --- |
| Recruiters walk into sales calls under-prepared | A live AI copilot for sales calls |
| Their sales system does not connect to the AI | Integration with their existing systems |
| Staff do not trust or use new tools | Training sessions on their own data |
| IT worries about data handling | A written description of data flow and access |
| Nobody owns the system after launch | A handoff plan with named responsibilities |

The Mitchell Martin case behind this table is public in the proof library: a $200M staffing firm established in 1984 using the Gene copilot Varritech built. The offer reuses the pattern.

## Price the stack, not the parts

Buyers compare the whole to the cost of the alternative, not to each piece. Show them what the stack replaces. For Varritech's CTO offer design, the value stack was framed as skipping five hires, each with its own monthly cost, against one fixed price. The comparison is against the buyer's alternative, not against competitors' hourly rates.

## Keep to the rules

1. Price from the standard package outward, never below it.
2. Do not claim a revenue outcome in the stack.
3. Do not inflate reference prices. Use real ones.
4. State what is excluded.

## Checklist

- [ ] I listed ten problems in my target buyer's path
- [ ] I paired each with a named solution
- [ ] I decided who delivers each solution
- [ ] I ordered them by timeline
- [ ] I priced the whole stack against the buyer's alternative

## Common mistakes

- Listing features instead of problems.
- Naming every small step so the stack becomes noise.
- Pricing each item separately and inviting line-by-line negotiation.
- Using inflated reference prices to look generous.
- Leaving out what is excluded, which causes scope disputes later.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "In the value equation, which two factors sit in the denominator?",
                                "options": [
                                    "Time delay and effort and sacrifice",
                                    "Dream outcome and likelihood",
                                    "Price and discount",
                                    "Proof and brand",
                                ],
                                "correct_index": 0,
                                "explanation": "Value rises with outcome and likelihood and falls with time delay and effort, so those two are the bottom of the fraction.",
                            },
                            {
                                "prompt": "Why does an enterprise offer need more than one outcome?",
                                "options": [
                                    "It makes the proposal longer",
                                    "Competitors do it",
                                    "Several people on the committee each want something different",
                                    "Procurement requires it",
                                ],
                                "correct_index": 2,
                                "explanation": "The sponsor, operator, security reviewer, procurement and finance each judge the offer by a different outcome.",
                            },
                            {
                                "prompt": "What is the best way to lower the buyer's effort?",
                                "options": [
                                    "Ask them to write a clear brief",
                                    "Add more weekly meetings",
                                    "Send a longer contract",
                                    "Take on the work: run discovery, write the brief and deliver done for them",
                                ],
                                "correct_index": 3,
                                "explanation": "Done-for-you delivery and structured sessions remove the effort the buyer fears.",
                            },
                            {
                                "prompt": "How should the value stack be priced?",
                                "options": [
                                    "Each item priced separately",
                                    "As one price for the whole, compared with the buyer's alternative",
                                    "Below the standard package to win",
                                    "By the hour",
                                ],
                                "correct_index": 1,
                                "explanation": "Buyers compare the whole to what it replaces. Separate prices invite line-by-line negotiation.",
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": "Module 2: The Paid Diagnostic",
            "lessons": [
                {
                    "title": "Why the first step should be paid",
                    "duration": "18 min",
                    "body_md": """Many agencies start enterprise relationships with an unpaid proposal, an unpaid audit or an unpaid pilot. It feels like generosity and it fails in three ways. It attracts buyers who are not serious, it teaches the client that your thinking has no price, and it leaves you doing work with no commitment. A paid diagnostic fixes all three.

## What a paid diagnostic is

A paid diagnostic is a short, fixed-scope engagement in which you study the client's situation and deliver a written plan. It has a price, a date and a deliverable. It is a real product, not a sales call in disguise.

## Why it works for enterprise

| Reason | Effect |
| --- | --- |
| Commitment | A buyer who pays is a buyer who intends to act. |
| Access | A paid engagement gets you real data and real stakeholders. |
| Authority | A written diagnosis positions you as the expert. |
| Qualification | You find out fast whether the account can buy, before building. |
| Cash | Under the money model, early cash funds the next step. |

## The money model view

Hormozi's money model has stages: first get cash from strangers, then get more cash from them, then keep them paying. The paid diagnostic is a Stage I attraction offer. The 30-day check is that gross profit in the first 30 days should exceed twice the cost to acquire and serve the customer. A paid diagnostic that covers its own cost is a first step toward passing that test.

## Decide to charge

1. Write what the diagnostic produces: a written plan, a prioritised list, a cost estimate and a recommended build.
2. Estimate your real hours and who does the work.
3. Set a price that covers the cost with margin. Research on AI build vendors shows paid audits priced in the low to high single-digit thousands, credited against the build. Check the market in your own niche before setting yours.
4. Decide the credit rule: the fee counts toward the build if they proceed.
5. Write it as a short, standard agreement.

## Worked example: the pattern Varritech studied

In the November 2026 research for the recruiting and agencies positioning, one packaging pattern kept appearing on vendor pages: a paid audit, credited to the build, followed by a fixed-price build. That pattern fits Varritech's own rule that every offer needs a next step, because a single price with no next step is an unfinished offer.

## Checklist

- [ ] I wrote the deliverables of my diagnostic
- [ ] I estimated hours and cost
- [ ] I checked market prices in my niche
- [ ] I decided the credit rule toward the build
- [ ] I drafted a one-page agreement

## Common mistakes

- Calling a sales call a diagnostic.
- Doing an unpaid audit to win trust, then discovering the buyer has no budget.
- Pricing so low the buyer does not take it seriously.
- Forgetting to credit the fee, which makes the next step feel like a second charge.
- Offering a diagnostic with no end date.""",
                },
                {
                    "title": "Scope the diagnostic so it finishes",
                    "duration": "20 min",
                    "body_md": """The risk with a paid diagnostic is scope creep. It expands into unpaid consulting, drags on for months and dies. A good diagnostic has a fixed window, a short list of inputs and an exact deliverable. This lesson gives you the procedure.

## The five parts of the scope

| Part | What to write |
| --- | --- |
| Question | The one decision the diagnostic will help the client make |
| Inputs | The people, data and access you need, with dates |
| Method | The steps you will run, in order |
| Deliverable | The document and the readout, in plain words |
| Window | Start date, end date and the readout date |

## Run it in six steps

1. Open with a kickoff call. Confirm the question and name the decision maker.
2. Request inputs in one list, with a due date for each. Ask for read-only access where possible.
3. Interview three to five people in the client's team. Use the same questions with each.
4. Review the systems, data and current workflow. Note where work repeats or stalls.
5. Rank the opportunities by value, effort and risk. Pick the first build.
6. Deliver a written plan and run a readout meeting with the committee.

## What the written plan contains

1. A one-paragraph summary a sponsor can forward.
2. The ranked opportunities and the reasons.
3. The recommended first build with scope, timeline and price.
4. The risks, including data and security.
5. The next step and its date.

## Worked example: scope from a real agreement

Varritech's agreement practice shows how clearly scope must be written. The house rule is that scope comes from the agreement, not from the board or a chat thread, and that an agreement carries the full proposal scope. For the AI outbound workforce, the agreement states what is delivered, how the fees work, term and exit, what the client provides, and what changes are handled how. A diagnostic should use the same structure in a shorter form.

If a stakeholder asks for extra work during the window, write it down and treat it as a change, not as part of the diagnostic.

## Handling delays

If the client misses an input date, the end date moves by the same number of days, and the fee does not change. Write that into the agreement.

## Checklist

- [ ] I wrote the one decision the diagnostic supports
- [ ] I listed inputs with due dates
- [ ] I set a start, end and readout date
- [ ] I wrote what the written plan contains
- [ ] I added a rule for missed inputs

## Common mistakes

- Leaving the question open so the work never ends.
- Taking inputs by email thread instead of one list.
- Interviewing only the sponsor.
- Ending without a readout meeting.
- Letting new requests join the scope without a written change.""",
                },
                {
                    "title": "Credit the fee and convert to the build",
                    "duration": "18 min",
                    "body_md": """A paid diagnostic is only half a product. The other half is the bridge to the build. If the client reads your plan and then has to start a new sales process, you lose the momentum you paid to create. The bridge is a credit, a decision date and a ready proposal.

## The credit rule

State in the diagnostic agreement that the fee is credited toward the build if the client signs within a set window. It does three things. It lowers the perceived cost of the build. It rewards fast decisions. It keeps the diagnostic from looking like a toll.

## Build the bridge in five steps

1. At kickoff, tell the client what the next step is. Never spring it on them at the end.
2. In the written plan, include the recommended build with a price and a timeline.
3. Run the readout, and ask for the decision on the call or by a fixed date.
4. Apply the credit and the proposal ladder: a dated price with real step-ups.
5. If they say no, ask what would make it a yes, and then offer a smaller scope.

## Use the downsell rule

The money model's iron rule is that a downsell is something different for less, not the same thing for less. If the full build is too large, offer a smaller first phase or a different payment structure. Do not cut the price on the same scope. Floors still apply: no price in a custom build may go below the standard package.

## Worked example: the proposal ladder

Varritech proposals carry a dated ladder. With a list price of $10,000 as the example, delivery starts a 24-hour window at 10% off, week one is list plus 10%, week two rises another 10%, and day fifteen closes. A reopening fee applies afterwards. The ladder is real: the dates are shown, the price moves on those dates, and it is described as a time schedule, never as demand.

Applied to a diagnostic bridge, the readout is the delivery time. The credit and the ladder together give the client a clear reason to decide this week.

## What to record

Track four numbers across your diagnostics: how many were sold, how many were delivered, how many converted to a build, and how long conversion took. They tell you whether the diagnostic is working as a product.

## Checklist

- [ ] My agreement states the credit rule and its window
- [ ] I tell clients the next step at kickoff
- [ ] My written plan includes a priced recommended build
- [ ] I ask for a decision at the readout
- [ ] I track sold, delivered and converted

## Common mistakes

- Letting weeks pass between the readout and the proposal.
- Giving the credit with no deadline.
- Cutting price on the same scope to win.
- Skipping the readout and emailing the plan.
- Not tracking conversion, so you never learn if the diagnostic works.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "Which is a reason to charge for a diagnostic?",
                                "options": [
                                    "It guarantees a sale",
                                    "A paying buyer shows commitment and gives you real access",
                                    "It replaces the contract",
                                    "It removes the need for proof",
                                ],
                                "correct_index": 1,
                                "explanation": "Payment signals commitment, opens access to data and stakeholders, and helps qualify the account.",
                            },
                            {
                                "prompt": "Which element belongs in every diagnostic scope?",
                                "options": [
                                    "An open end date",
                                    "A list of all possible future work",
                                    "A fixed window with start, end and readout dates",
                                    "A guarantee of a revenue result",
                                ],
                                "correct_index": 2,
                                "explanation": "A fixed window keeps the diagnostic from turning into open-ended consulting.",
                            },
                            {
                                "prompt": "What happens if the client misses an input due date?",
                                "options": [
                                    "The fee is refunded",
                                    "The scope doubles",
                                    "You work through the weekend",
                                    "The end date moves by the same number of days and the fee stays the same",
                                ],
                                "correct_index": 3,
                                "explanation": "A written rule for missed inputs protects your delivery and your fee.",
                            },
                            {
                                "prompt": "If the full build is too large for the client, what should you offer?",
                                "options": [
                                    "A smaller first phase or a different payment structure",
                                    "The same build at a lower price",
                                    "A longer proposal",
                                    "Nothing, and end the talks",
                                ],
                                "correct_index": 0,
                                "explanation": "A downsell is something different for less. Cutting price on the same scope trades trust for a dollar.",
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": "Module 3: Pilot to Retainer",
            "lessons": [
                {
                    "title": "Design a pilot the buyer can approve",
                    "duration": "20 min",
                    "body_md": """In enterprise, few buyers approve a large build on a first meeting. A pilot gives them a small, bounded purchase that fits inside a single manager's authority. Done well, it proves your work and creates the path to a larger contract. Done badly, it becomes a long unpaid experiment.

## What a pilot must be

A pilot is a real, paid, short project with a defined success test. It is not a trial period and not a demo. It has a price, a scope, a date and a way to judge it.

## The five design rules

| Rule | Why |
| --- | --- |
| One use case | A pilot with several goals proves none. |
| One team | Fewer approvals and a clear owner. |
| Fixed window | Four to eight weeks keeps attention. |
| Paid | Unpaid pilots rarely convert. |
| Success test written in advance | Prevents moving goalposts. |

## Design it in seven steps

1. Pick the first build from the diagnostic. Choose the one that shows value fastest.
2. Name a single owner on the client side with authority to say yes.
3. Write the success test as something observable, such as the system is used on a defined share of calls, or a task is completed by the system rather than by staff.
4. Set the price below the large approval threshold at the client, but never below your standard package floor.
5. Set the window and the weekly update format.
6. Write the next step into the pilot agreement: if the test is met, the client moves to the full build or the retainer at stated terms.
7. Hold a close-out meeting that reviews the test result, not feelings.

## Worked example: Mitchell Martin

The Mitchell Martin work centred on Gene, a live AI copilot for sales calls, built for a $200M staffing firm established in 1984. The point for your own pilots is the shape: a single, specific tool for a specific team, built for a firm that could judge it by use. The firm and the tool are in Varritech's approved claims. No price or outcome figure is published, and your pilot materials should keep the same discipline: say what was built, for whom, and nothing you cannot show.

## What to avoid promising

Do not promise a business result you do not control. Guarantee the build: delivery on the dates, and defects fixed. Results guarantees belong only where you control the whole funnel.

## Checklist

- [ ] My pilot has one use case and one team
- [ ] A named client owner can approve it
- [ ] The success test is written and observable
- [ ] The price respects my floor
- [ ] The next step is in the pilot agreement

## Common mistakes

- Running a pilot with no price.
- Choosing a use case that takes months to show value.
- Letting the success test change halfway.
- Promising a business result in the pilot.
- Ending the pilot without a decision meeting.""",
                },
                {
                    "title": "The money model: upsell, downsell and continuity",
                    "duration": "22 min",
                    "body_md": """Every Varritech offer is designed with its upsells, downsells, continuity and the cadence for all of them. A single price with no next step is an unfinished offer. This is Hormozi's money model, and it fits enterprise work well when you apply it with care.

## The three stages

| Stage | Job | Offers |
| --- | --- | --- |
| I. Get cash | Turn strangers into buyers | Attraction offer, such as the paid diagnostic or pilot |
| II. Get more cash | Earn more from the same client, faster | Upsell, and downsell after a no |
| III. Get most cash | Keep them paying | Continuity, such as a retainer or support plan |

The build order matters: get customers reliably, make them pay reliably, then raise lifetime value. Perfect one offer at a time and measure in quarters, not weeks.

## Offers for an agency, in order

1. Attraction: the paid diagnostic, credited to the build.
2. Core: the fixed-price build or pilot.
3. Upsell: more capacity or a second use case, offered when the first goes live.
4. Downsell: a smaller scope or a payment plan, offered only after a no.
5. Continuity: a retainer or support plan, offered once the system is running.

## Set the cadence

1. At the yes: offer the upsell that fits right now, such as extra agents or capacity.
2. After a no: offer a feature downsell or a payment structure, never the same thing for less.
3. At the halfway point of the project: raise the next phase, framed as built on what they already have.
4. At handover: offer continuity, with a clear description of what it covers.
5. Each quarter: review results and propose the next build.

## The Varritech rule for continuity

On build offers, Varritech's standing approach is a one-time price with volume and capacity built into tiers. Continuity inside the build is then tier upgrades (pay the list difference), rollover credit toward a Phase 2 build, and the next build. Running costs such as proxies, APIs and cloud bill to the client's own accounts at cost. A separate monthly plan can sit after delivery for clients who want it, covered in the next lesson.

## Check the math

The money model's gate: gross profit in the first 30 days should be greater than twice the cost to acquire and serve the customer. If your first offer cannot pass it, strengthen Stage I before adding more stages.

## Checklist

- [ ] I listed my attraction, core, upsell, downsell and continuity offers
- [ ] I wrote the cadence with a trigger for each offer
- [ ] My downsell changes the offer, not just the price
- [ ] I checked every price against my floor
- [ ] I tested the 30-day gross profit gate

## Common mistakes

- Adding every stage at once instead of building in order.
- Using a downsell as a price cut on the same scope.
- Pitching continuity before the system is running.
- Bundling running costs into the build price and losing margin.
- Skipping the cadence, so offers appear at random.""",
                },
                {
                    "title": "Retainers and support plans that get paid",
                    "duration": "20 min",
                    "body_md": """A retainer or support plan is the continuity step. It is also where many agencies lose money, because the plan is sold but not billed with care. This lesson covers how to define one and how to collect on it.

## Define the plan in one page

| Part | What to write |
| --- | --- |
| What is covered | The exact services, for example ads creation and scaling, strategy, executive advisory and team support |
| What is not | Anything outside the list, which becomes a separate scope |
| Price and date | A monthly price and a billing day |
| Term | Month to month, or a minimum term |
| Response | How fast you reply and through which channel |

## Two live examples

On 2026-12-04, Varritech billed a client a Growth Partner Retainer of $1,000 a month covering ads creation and scaling, Varritech strategy, and executive advisory and team support. It was set up as a Stripe subscription that sends an invoice, with seven days to pay and card or bank payment, billed on the fourth.

The AI outbound workforce agreement for Social Growth Engine pairs a one-time build with a $799 a month maintenance plan. The build fee was split in two halves, with the second paid after three months of running only if the system was worth it, and the client keeps the agents either way.

## Set up billing in six steps

1. Create the product and a monthly price in your billing system.
2. Create a subscription that sends an invoice, with a set number of days to pay.
3. Send the first invoice at once and attach a PDF with the covered services listed, because the invoice may show only the product name.
4. Set automatic reminders on a schedule around the due date, such as three days before, on the day, and several times after.
5. Run the reminders from one shared job so every retainer is covered.
6. Stop the reminders automatically once the invoice is paid.

## The payment-method rule

Every charge must leave a reusable payment method saved on the client's one customer record. This matters. In one case a client paid the build fee by bank transfer and nothing was saved, so the monthly plan could not be charged on file. Set the save option on every checkout, payment link, invoice and subscription, then check the customer after payment.

## Checklist

- [ ] My plan lists what is covered and what is not
- [ ] I set a price, a billing day and a term
- [ ] I created a subscription that sends invoices
- [ ] I set automatic reminders
- [ ] I check that a payment method was saved after the first payment

## Common mistakes

- Selling a plan with no list of what it covers.
- Relying on memory to chase late invoices.
- Forgetting to save the payment method on the first charge.
- Mixing plan work and new project work under one price.
- Starting the retainer pitch before the system runs.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "Which feature must every pilot have?",
                                "options": [
                                    "Several use cases for broad proof",
                                    "A success test written in advance",
                                    "No price, to remove friction",
                                    "An open end date",
                                ],
                                "correct_index": 1,
                                "explanation": "A written, observable success test prevents moving goalposts and makes the close-out decision clear.",
                            },
                            {
                                "prompt": "In the money model, which stage does a paid diagnostic belong to?",
                                "options": [
                                    "Stage III, continuity",
                                    "Downsell",
                                    "Stage I, attraction",
                                    "Upsell",
                                ],
                                "correct_index": 2,
                                "explanation": "A paid diagnostic turns a stranger into a buyer with cash up front, which is Stage I.",
                            },
                            {
                                "prompt": "What does continuity mean inside a Varritech one-time build?",
                                "options": [
                                    "A monthly subscription added to every build",
                                    "A year of support at no charge",
                                    "A lower price each month",
                                    "Tier upgrades, rollover credit toward a Phase 2 build, and the next build",
                                ],
                                "correct_index": 3,
                                "explanation": "Build prices are one time. Continuity inside them is tier upgrades, rollover credit and the next build, with a separate monthly plan after delivery if wanted.",
                            },
                            {
                                "prompt": "Why must every charge save a reusable payment method?",
                                "options": [
                                    "So the monthly plan can be charged on file later",
                                    "It makes the receipt shorter",
                                    "It lowers fees",
                                    "It removes the need for invoices",
                                ],
                                "correct_index": 0,
                                "explanation": "In one case a bank payment saved nothing, so the support plan could not be charged on file. Saving the method on every charge avoids that.",
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": "Module 4: Risk Reversal Procurement Accepts",
            "lessons": [
                {
                    "title": "Guarantees you control",
                    "duration": "18 min",
                    "body_md": """A guarantee moves the buyer's risk onto you. In enterprise it also has to survive legal and procurement review. A guarantee that sounds bold in a pitch but cannot be written into a contract will do harm. The rule that works is simple: guarantee only what you control.

## Why this matters

If you do not know the client's business deeply, never guarantee business results such as leads produced or sales closed. Those depend on things you do not control. A guarantee also magnifies a weak offer, because it raises conversion and raises refunds. Fix the offer first.

## Guarantees you can control

| Guarantee | What it promises | Bound |
| --- | --- | --- |
| On-time delivery | Milestones met on the dates in the plan | The milestone fee is waived if it slips for reasons on your side |
| Bug warranty | Defects in shipped work fixed for a period after handoff | Fixed at no charge for 90 days, with a stated acknowledgment time |
| Service level | A technical measure you own, such as uptime or delivery time | A defined remedy |
| Keep-the-work | The client keeps what was built if they stop at a checkpoint | Defined checkpoint and a payment structure |
| Enablement | The client team can run the system by a date | Training continues until the stated test is met |

## Write a guarantee in five steps

1. Choose the buyer's biggest fear from the committee map: delay, defects, wasted spend, dependence on you.
2. Pick a guarantee from the table that answers that fear.
3. Bound it: a number, a date and a remedy.
4. Check that it lowers the buyer's difficulty, not that it describes work the buyer must do.
5. Remove any promise of a business outcome.

## Worked example: Varritech's guarantee designs

The 6-Week CTO Installation design (July 2026) used a triple guarantee on things Varritech controls: delivery on time or the work continues at no charge, production-grade or rebuilt, and the founder ships a feature alone by day 45 or the training continues at no charge. Each is bounded and each answers a real fear.

The Social Growth Engine agreement used a keep-the-work structure. Half was paid on signature, the second half after three months of running only if it was worth the investment, and the client keeps the agents either way.

## Checklist

- [ ] I named the buyer's biggest fear
- [ ] I chose a guarantee on something I control
- [ ] I bounded it with a number, a date and a remedy
- [ ] It makes the buyer's job easier, not harder
- [ ] It promises no business result

## Common mistakes

- Guaranteeing results you do not control.
- Writing a guarantee with no bound.
- A guarantee that depends on work the buyer must do.
- Adding a bigger guarantee to rescue a weak offer.
- Writing it in marketing language that a contract cannot repeat.""",
                },
                {
                    "title": "Put it in the agreement procurement will sign",
                    "duration": "20 min",
                    "body_md": """A guarantee on a slide is a promise. A guarantee in the agreement is a term. Procurement and legal read the agreement, not the pitch, so your risk reversal has to live there in plain words.

## What procurement looks for

| Concern | What you provide |
| --- | --- |
| Clear scope | A defined list of deliverables and exclusions |
| Payment terms | Dates, amounts and conditions |
| Exit | How either side ends the engagement |
| Ownership | Who owns the work product |
| Liability and warranty | What you stand behind, and for how long |
| Changes | How scope changes are priced and approved |

## House format for the agreement

Varritech's lean agreement has six sections: what is delivered, fees, term and delivery and exit, what the client provides, changes and support, and legal. Parties are named by entity. Payment is set per deal, as a lump sum or two halves, with a payment link. There is one continuous engagement with no stages, and no address block in the footer.

## Write it in six steps

1. Copy your last signed agreement as the base. Do not start from a blank page.
2. Put the full proposal scope in the agreement, not in a separate document, because the agreement is what governs.
3. Write each guarantee as a clause with its bound and its remedy.
4. State what the client provides and by when, so delays on their side move your dates.
5. Add a short change clause: written request, written price, written approval.
6. Produce the document in the formats you send and keep them in step. If one changes, all change.

## Worked example: the offer page as the agreement

Varritech's approach to offers is that the offer page can serve as the agreement. A buyer who pays confirms a checkbox, and the page states the scope, the guarantee and the terms. The point for you is consistency: what the buyer sees when they decide and what they sign are one document.

## Handle security questions

Enterprise buyers often send a security questionnaire. Prepare a short standard answer set about data flow, access, storage and who on your team can see what. Answer only what is true, and never improvise.

## Checklist

- [ ] My agreement contains the full scope
- [ ] Each guarantee is a clause with a bound and a remedy
- [ ] I stated what the client provides and when
- [ ] I added a written change process
- [ ] I prepared standard security answers

## Common mistakes

- Keeping the guarantee in the proposal but not the agreement.
- Using scope from a board or chat message instead of the agreement.
- Letting two versions of the same agreement drift.
- Improvising answers to a security questionnaire.
- Starting work before the agreement is signed.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "Which guarantee follows the rule of guaranteeing only what you control?",
                                "options": [
                                    "Leads will double in 60 days",
                                    "Sales will increase by a set percentage",
                                    "Your competitors will fall behind",
                                    "Milestones are delivered on the dated plan, or the milestone fee is waived",
                                ],
                                "correct_index": 3,
                                "explanation": "On-time delivery is within your control and can be bounded with a remedy. Business results are not.",
                            },
                            {
                                "prompt": "Why does a guarantee need a bound?",
                                "options": [
                                    "A number, a date and a remedy make it enforceable and procurement can accept it",
                                    "It makes the pitch shorter",
                                    "It removes the need for a contract",
                                    "It hides the cost",
                                ],
                                "correct_index": 0,
                                "explanation": "An unbounded guarantee cannot be written into a contract and exposes you to open-ended risk.",
                            },
                            {
                                "prompt": "Where must a risk reversal promise live to be effective in enterprise?",
                                "options": [
                                    "In the pitch deck only",
                                    "In a chat message",
                                    "In the agreement, as a clause",
                                    "On the website footer",
                                ],
                                "correct_index": 2,
                                "explanation": "Procurement and legal read the agreement, so the guarantee must appear there in plain words.",
                            },
                            {
                                "prompt": "If a client delays providing their inputs, what should the agreement say?",
                                "options": [
                                    "The project is cancelled",
                                    "Your dates move accordingly",
                                    "You must refund the fee",
                                    "Nothing, since it is understood",
                                ],
                                "correct_index": 1,
                                "explanation": "A clause on what the client provides, and when, protects your delivery dates and your guarantee.",
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": "Module 5: Naming and Packaging",
            "lessons": [
                {
                    "title": "Name the offer with MAGIC",
                    "duration": "18 min",
                    "body_md": """A strong offer deserves a name that tells the buyer who it is for and what they get. A weak name, such as Premium Package, makes a good offer sound like everyone else's. Hormozi's naming method is MAGIC: Magnetic reason, Avatar, Goal, Interval and Container. You use three to five of the five elements.

## The five elements

| Letter | Element | Example idea |
| --- | --- | --- |
| M | Magnetic reason | Why now: a launch, a season, a limited cohort that is real |
| A | Avatar | The exact buyer, such as staffing firms or marketing agencies |
| G | Goal | The outcome in their words |
| I | Interval | The time frame, such as 6-week or 90-day |
| C | Container | The type of thing, such as sprint, system, install or accelerator |

## Name the offer in six steps

1. Write your avatar from the position work: the vertical and the buyer.
2. Write the goal as the committee's core outcome.
3. Write the interval from your delivery plan. Only use a time frame you can meet.
4. Pick a container word that matches the format: a diagnostic, a sprint, an install.
5. Combine three to five elements. Keep it short.
6. Test it: could a stranger tell who it is for and what they get?

## Worked example: Varritech's names

Varritech's own naming already follows the pattern. Varritech for Recruiting and Varritech for Marketing Agencies put the avatar in the name. The 6-Week CTO Installation puts an interval and a container in the name: six weeks, and an installation. The outbound product is described by what it is, an AI outbound workforce, rather than by a vague plan tier.

The line from the CTO offer design that carries the idea is that the buyer does not get an app, they get a business that runs itself. Whatever you borrow, the claims behind it should be about mechanisms, not income.

## Cautions on names

1. Do not put income or weight-style claims into names that go into ads.
2. Do not use a scarcity word in the name unless the scarcity is real.
3. Do not use a client's name or a celebrity name without clearance.
4. Avoid generic words such as solutions.

## Checklist

- [ ] My name contains the avatar
- [ ] My name contains an interval I can meet
- [ ] My name contains a container word
- [ ] A stranger can tell who it is for
- [ ] I removed income claims and generic words

## Common mistakes

- Naming the offer after yourself instead of the buyer.
- Using a time frame you cannot meet.
- Adding too many elements so the name is a sentence.
- Using fake scarcity in the name.
- Changing the name every month, which resets recognition.""",
                },
                {
                    "title": "Package the menu and run the final check",
                    "duration": "22 min",
                    "body_md": """You now have the pieces: a position, a value stack, a diagnostic, a pilot, a retainer, guarantees and a name. The last step is to assemble them into a menu a buyer can read in two minutes, and to run the final check before you sell.

## The menu structure

| Rung | Purpose | Example shape |
| --- | --- | --- |
| Diagnostic | Paid first step, credited to the build | Fixed price, fixed window |
| Pilot or core build | The main purchase | Fixed scope and price, dated milestones |
| Capacity upgrade | Upsell when the first goes live | Pay the list difference |
| Support plan or retainer | Continuity after delivery | Monthly price, listed coverage |
| Next build | Phase 2 | Credit toward it from the first |

Keep the menu to the smallest number of rungs that makes a path. Varritech's standing stance is to sell from a packaged menu, not to write a custom proposal for every prospect. A custom proposal is written when a client asks for one or when an existing client needs scoping, and the price ladder rides with it.

## Run the final check in eight steps

1. Value: does each rung answer the committee's outcomes and lower time and effort?
2. Proof: is every claim in your approved library?
3. Price floor: is every price, including the lowest downsell and the first-24-hour price, above your standard package?
4. Money model: does every offer have an upsell, downsell, continuity and a cadence?
5. 30-day math: does first-month gross profit exceed twice the cost to acquire and serve the customer?
6. Guarantee: is it on something you control and bounded?
7. Honesty: are all deadlines, scarcity and reference prices real?
8. Agreement: does the signed document match the offer page word for word?

## Worked example: the ladder on a Varritech proposal

Every Varritech proposal carries the same time schedule: a discount for the first 24 hours, a step-up in week one and week two, then close. A closed proposal reopens at a fee. The schedule is shown in full on a hosted page, and the dates are real. This is how a price becomes a structure instead of a negotiation.

## Hand the menu to your team

1. Write a one-page version with names, prices and what each includes.
2. Write the cadence: who offers what, and when.
3. Write the floor and the rule that custom work sits above it.
4. Review it every quarter against what actually closed.

## Checklist

- [ ] My menu has a clear path from first step to continuity
- [ ] Every price clears my floor
- [ ] Every claim is in my proof library
- [ ] Each offer has an upsell, downsell, continuity and cadence
- [ ] I scheduled a quarterly menu review

## Common mistakes

- Offering ten rungs so the buyer cannot choose.
- Pricing the lowest downsell below the standard package.
- Writing a custom proposal for every lead.
- Letting the offer page and the agreement differ.
- Skipping the quarterly review.""",
                    "quiz": {
                        "title": "Knowledge Check",
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "What do the letters in MAGIC stand for?",
                                "options": [
                                    "Market, Audience, Growth, Income, Cost",
                                    "Magnetic reason, Avatar, Goal, Interval, Container",
                                    "Message, Angle, Guarantee, Impact, Close",
                                    "Margin, Access, Gate, Intent, Cash",
                                ],
                                "correct_index": 1,
                                "explanation": "MAGIC names the five elements of an offer name: magnetic reason, avatar, goal, interval and container.",
                            },
                            {
                                "prompt": "Why is Varritech for Recruiting a good offer name by this method?",
                                "options": [
                                    "It names a celebrity",
                                    "It includes an income claim",
                                    "It puts the avatar in the name so a stranger knows who it is for",
                                    "It contains a scarcity word",
                                ],
                                "correct_index": 2,
                                "explanation": "The name states the buyer type directly, which is the avatar element.",
                            },
                            {
                                "prompt": "Which check confirms a price is acceptable in a Varritech money model?",
                                "options": [
                                    "It is lower than competitors",
                                    "It is round",
                                    "It is higher than last year",
                                    "It is above the standard package price, including the lowest downsell",
                                ],
                                "correct_index": 3,
                                "explanation": "No price in the model, including the lowest downsell and the first-24-hour price, may go below the standard package.",
                            },
                            {
                                "prompt": "What is the 30-day gate in the money model?",
                                "options": [
                                    "First-month gross profit should exceed twice the cost to acquire and serve the customer",
                                    "The customer must pay within 30 days",
                                    "The offer must expire in 30 days",
                                    "Ads must run for 30 days",
                                ],
                                "correct_index": 0,
                                "explanation": "The gate is 30-day gross profit greater than twice the cost to acquire and serve a customer, which lets one customer fund more.",
                            },
                        ],
                    },
                },
            ],
        },
    ],
}
