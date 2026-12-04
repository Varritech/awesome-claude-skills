# Varritech University — doctrine course 3
# Source of truth: ~/Desktop/Varritech-Branded-Docs/Playbook/guide1.md
# Live artifact: https://varritech-product-playbook.vercel.app/guide-1

COURSE = {
    'slug': 'product-strategy-and-discovery',
    'title': 'Product Strategy & Discovery',
    'subtitle': 'Guide 1 of the Playbook — research, the interview script, the SRS, and the board it becomes',
    'category': 'Business',
    'badge': 'Playbook',
    'badge_color': 'purple',
    'level': 'Intermediate',
    'level_color': 'green',
    'instructor': 'Varritech Product',
    'initials': 'VP',
    'duration': '7h',
    'price': None,
    'cta_label': 'Start Course',
    'cta_color': 'green',
    'sort_order': 20,
    'published': True,
    "modules": [
        {
            "title": 'Module 1: Research & Discovery Before Code',
            "lessons": [
                {
                    "title": 'Why discovery is a separate phase',
                    "duration": '10 min',
                    "body_md": """Phase 1 exists to answer one question before a line of code is written: *are we about to build the right thing?* If you run an agency, this is the phase that protects your client, your margin and your reputation at the same time.

The failure it prevents is not building badly. It is building competently, on time, to spec, the wrong product. That failure is invisible until launch, and by then the whole budget has been spent proving it. Enterprise clients remember that. They rarely blame the idea. They blame the vendor who did not challenge it.

## What discovery produces

At Varritech, discovery is a structured phase with named outputs, not a conversation. You finish it holding four things:

- A researched view of the market and the competitive gap.
- A clear statement of the job the user is hiring the product to do.
- A prioritised feature set with a defensible ranking.
- A definition of the smallest thing that validates the riskiest assumption.

This same phase is the **Map** stage of a Scalewright Installation. The difference is scope: on an Installation, discovery covers the surrounding business machine as well as the product.

## The procedure

1. **Open a shared research canvas.** Varritech uses FigJam with six sections: Personas, User Journeys, Competitive Landscape, Technical Constraints, Feature Map, Open Questions.
2. **Run a two-hour founder workshop.** The founder fills in Personas and User Journeys. The technical lead maps Technical Constraints. Everyone contributes to the Feature Map.
3. **Run a 48-hour competitive sprint.** Sign up for every competitor, screenshot their flows, map their pricing, and name the gap.
4. **Hold the discovery interview.** This is a 45-60 minute technical deep-dive, covered in Module 3. Record it, with permission.
5. **Synthesise into a one-page brief.** Write a crisp problem statement, the target user and the top five features. That page becomes the seed of the PRD.

## Worked example: PortableTenant

PortableTenant is a tenant screening platform that lets a renter keep one reusable screening report. The FigJam board for it mapped user journeys for three personas (renter, landlord, partner developer), a competitive matrix, a revenue model canvas, technical constraints such as data portability and compliance, and an integration architecture.

The key insight was not technical. Both renters and landlords needed agreements with the platform for it to work. That two-sided adoption problem shaped the go-to-market strategy and the phased rollout plan. A team that skipped discovery would have started building screens and met this problem in month three.

## Phase outputs at a glance

| Output | Question it answers | Who signs off |
| --- | --- | --- |
| Market and gap view | Is this market worth entering? | Founder and tech lead |
| Job statement | What is the user hiring this for? | Founder |
| Ranked feature set | What do we build first? | Founder |
| Riskiest-assumption test | What is the smallest proof? | Founder and tech lead |

## Record the interview

One practical note shapes everything downstream: **record the discovery interview, with permission.** The exact language the client uses becomes the raw material for user stories, marketing copy and success metrics. Paraphrased notes lose the phrasing that was the most valuable part. Feed the raw transcript into your PRD template rather than a summary.

## Checklist

- [ ] The one-sentence question for the phase is written down.
- [ ] A shared canvas exists with the six sections.
- [ ] The founder workshop is booked for two hours.
- [ ] The interview will be recorded and consent is confirmed.
- [ ] The four outputs have named owners.
- [ ] A one-page brief is the stated exit gate.

## Common mistakes

- Treating discovery as a sales call. It is a technical deep-dive.
- Skipping it because the client "already knows what they want".
- Writing summaries of the interview instead of keeping the transcript.
- Ranking features by who spoke loudest in the workshop.
- Ending the phase without naming the riskiest assumption.
- Letting discovery bleed into build with no one-page brief to sign.""",
                },
                {
                    "title": 'Running a FigJam discovery session',
                    "duration": '10 min',
                    "body_md": """The collaborative half of discovery happens on a shared board, live with the client, before anything is written up formally.

What the session is for: getting the founder's mental model out of their head and into an artifact both sides can point at. Founders hold an enormous amount of context that never surfaces in a linear conversation because nothing prompts it. A board prompts it.

What tends to go on the board:
- The current user journey, as it exists today, including the manual and embarrassing parts.
- The competitor landscape, plotted rather than listed.
- The feature wishlist, unfiltered at first — you cannot prioritise a list you have not fully surfaced.
- The constraints: regulatory, integration, timeline, budget.

The most valuable moment in these sessions is usually the same one: the founder describes a step in the current journey that they do manually every week and have never mentioned, because to them it is not part of the product. On an Installation, that step is often the whole automation layer.

Two live case studies run through Guide 1 — **PortableTenant** (tenant screening, two-sided marketplace) and **TutorAssist AI** (gamified learning) — and both are worth reading for the shape of what a finished discovery looks like.""",
                },
            ],
        },
        {
            "title": 'Module 2: The Discovery Frameworks',
            "lessons": [
                {
                    "title": 'RICE — prioritisation without gut feel',
                    "duration": '10 min',
                    "body_md": """RICE, from Intercom's product team, scores every candidate feature on four dimensions and removes gut feel from the ranking. For an agency, it also gives you a neutral artifact to put in front of a client who wants everything in version one.

## The four dimensions

| Dimension | Question | Scale |
| --- | --- | --- |
| Reach | How many users does this affect per quarter? | A count, e.g. 500 users per quarter |
| Impact | How much does it move the needle? | 3 massive, 2 high, 1 medium, 0.5 low, 0.25 minimal |
| Confidence | How sure are you of the estimates? | 100% high, 80% medium, 50% low |
| Effort | How much work is it? | Person-months |

**RICE score = (Reach × Impact × Confidence) / Effort.** The highest scores get built first.

## Why Confidence does the real work

Confidence is the dimension people quietly skip. It is the mechanism that stops a feature with enormous claimed Reach and Impact from winning on numbers that were invented. Scoring a feature at 50% halves it, which is exactly right: an uncertain big win is worth less than a certain medium one.

## The procedure

1. **List candidates.** Pull them from the discovery brief and the Feature Map, one line each.
2. **Agree the scales before scoring.** Write down what a "3" means for this product so everyone scores the same way.
3. **Score Reach and Impact from evidence.** Use interview language, analytics or competitor data. If you have none, say so.
4. **Set Confidence honestly.** No evidence means 50%. Do not round up to be polite.
5. **Take Effort from the estimate.** Use person-months from your Development SOP baseline, not a hopeful guess.
6. **Calculate and sort.** Highest score first.
7. **Sanity check the top five.** If the order feels wrong, find which input is soft rather than overriding the maths.

## Worked example: a tenant screening product

Take two candidate features for a platform like PortableTenant. Feature A is a landlord report export. Feature B is a partner API with webhook events. The numbers below are teaching figures, not client data.

| Feature | Reach | Impact | Confidence | Effort | Score |
| --- | --- | --- | --- | --- | --- |
| A: Report export | 400 | 1 | 80% | 1 | 320 |
| B: Partner API | 900 | 2 | 50% | 3 | 300 |

Feature B looks bigger on Reach and Impact. Once Confidence and Effort apply, the two are close, and the export ships first because the team is surer about it. The real discussion then moves to how to raise B's Confidence cheaply, for example with two partner interviews.

## Connect Effort to your estimates

Effort in person-months connects directly to the estimation baseline in the Development SOP. If your Effort figures are optimistic, your whole ranking is skewed toward large speculative features. Estimate first, then score.

## Checklist

- [ ] Every candidate is one line with an owner.
- [ ] Scales for Impact are written down and shared.
- [ ] Each Reach figure has a named source.
- [ ] Any score without evidence uses 50% Confidence.
- [ ] Effort comes from the estimation baseline.
- [ ] The top five were sanity checked with the client.

## Common mistakes

- Setting Confidence to 100% on everything.
- Scoring in a meeting where the loudest voice sets the numbers.
- Using Effort figures that ignore testing and deployment.
- Treating the score as a verdict instead of a conversation starter.
- Mixing time horizons, such as annual Reach against quarterly Reach.
- Re-scoring after the client reacts, to reach the answer they wanted.""",
                },
                {
                    "title": 'Jobs-to-Be-Done — the discovery lens',
                    "duration": '12 min',
                    "body_md": """Clayton Christensen's Jobs-to-Be-Done (JTBD) reframes the question from *"what features do users want?"* to *"what job is the user hiring this product to do?"* It is the single most useful lens in a discovery interview, and it keeps your agency from building a feature list nobody asked for.

## The core sentence

Fill this in for the primary user: *"When you [situation], you want to [motivation] so you can [expected outcome]."* It is a better test of understanding than any feature list. If you cannot complete it with the client's own words, you are not done with discovery.

## The Four Forces of Progress

These decide whether someone actually switches to something new.

| Force | Meaning | Direction |
| --- | --- | --- |
| Push | The pain of the current situation | Toward the new product |
| Pull | The appeal of the new solution | Toward the new product |
| Anxiety | Fear of the change itself | Away from it |
| Habit | Comfort with the status quo | Away from it |

Most product thinking only addresses Pull. The other three are why a demonstrably better product does not get adopted, and they are usually cheaper to fix. A clearer onboarding screen can reduce Anxiety more cheaply than a new feature adds Pull.

## The Switch Interview

The practical technique is to ask about the last time someone switched away from a competitor. Real switching stories contain the four forces already weighted by reality, which no hypothetical question produces.

1. **Find a recent switcher.** Someone who moved in the last few months remembers the detail.
2. **Start at the trigger.** Ask what happened the day they began looking.
3. **Walk the timeline.** Ask what they tried, what they compared and who they talked to.
4. **Ask what almost stopped them.** This surfaces Anxiety and Habit.
5. **Ask what they would tell a friend in the same position.** This surfaces the outcome in their words.
6. **Record it, with permission,** and keep the exact phrasing.

## Worked example: TutorAssist AI

TutorAssist AI is a gamified learning platform with AI tutoring. Discovery showed that students and parents were overwhelmed by generic learning apps that do not adapt. The top request was not more content. It was an AI companion that understands where the student is struggling.

In job terms: *"When I am stuck on a problem and nobody is around to help, I want a hint that fits where I am lost, so I can keep going instead of giving up."* That job led to Ace, a contextual AI tutor with real-time hints, personalised explanations and adaptive difficulty. The gamification layer (XP, badges, leaderboards) was the retention mechanism, but personalisation was the core value. The team knew which was which because the job statement made it plain.

## Use it in your own discovery

Write the job sentence for each persona, not once for the whole product. A renter, a landlord and a partner developer hire the same platform for three different jobs. Then list the four forces for each. The gaps in your evidence become your interview questions.

## Checklist

- [ ] One job sentence per persona, in the client's words.
- [ ] Each sentence names a situation, a motivation and an outcome.
- [ ] At least one switch interview is scheduled.
- [ ] All four forces are listed, not only Pull.
- [ ] Interview recordings are stored with consent.
- [ ] Features are traced back to a job.

## Common mistakes

- Asking "what features do you want?" and writing down the answers.
- Interviewing people who have never switched anything.
- Treating Pull as the only force.
- Writing one job for a multi-sided product.
- Hearing "it depends" and not asking for the last real example.
- Paraphrasing the interview and losing the phrasing.""",
                },
                {
                    "title": 'The Kano Model — classifying features',
                    "duration": '10 min',
                    "body_md": """The Kano Model, developed by Professor Noriaki Kano, classifies features by how they affect satisfaction. It prevents the common mistake of building things users expect but will not pay for, which is a quiet budget leak on most agency projects.

## The five categories

| Category | Effect | Example |
| --- | --- | --- |
| Must-Be (Basic) | Absence dissatisfies, presence adds nothing | A login page |
| One-Dimensional (Performance) | More is better, linearly | Page load speed |
| Attractive (Delighters) | Unexpected, disproportionate satisfaction | Superhuman's Undo Send countdown |
| Indifferent | Users do not care either way | Stop building these |
| Reverse | Actively drives users away | Forced onboarding tutorials |

## The category that changes roadmaps

**Indifferent** is the category that changes roadmaps, because teams rarely realise a feature is in it. It got built because someone asked for it in a survey, and surveys reliably produce polite interest in things nobody will use.

The second insight: **Must-Be features cannot win.** You must have them, and having them well earns nothing. So resourcing them beyond "correct and unremarkable" is waste. That budget belongs in the Attractive column, which is your competitive moat.

## The procedure

1. **List candidate features** from the discovery brief.
2. **Write a pair of questions per feature.** One functional: "How would you feel if this feature were present?" One dysfunctional: "How would you feel if it were absent?"
3. **Ask real users,** not only the client. Use the interviews already scheduled in discovery.
4. **Classify each feature** from the answer pairs into the five categories.
5. **Flag every Indifferent and Reverse feature** for removal or a hard conversation.
6. **Cap the Must-Be spend.** Agree a "correct and unremarkable" standard and write it down.
7. **Hand the survivors to RICE** for ranking.

## Worked example: PortableTenant feature set

The PortableTenant discovery used MoSCoW to sort 25 features: 12 Must-haves, 8 Should-haves and 5 Could-haves. Kano adds a second view on the same list. Account creation, secure login and a readable screening report are Must-Be: a renter expects them and gives no credit for them. Report load time is One-Dimensional: faster is always better. A reusable report a renter can share with many landlords is the Attractive feature, because it is the reason the product exists. Both lenses together tell the team where to polish and where to merely finish.

## How Kano and RICE fit

Kano and RICE are complementary. Kano tells you which category a feature is in. RICE ranks within the categories worth building. Run Kano first, so RICE never has to score a feature that should not exist.

## Client conversation

When a client insists on an Indifferent feature, do not argue taste. Show the answer pairs. Offer to build it later if evidence appears, and move the budget to an Attractive feature.

## Checklist

- [ ] Every candidate has a functional and a dysfunctional question.
- [ ] Real users answered, not only the client.
- [ ] Each feature has a category written next to it.
- [ ] Indifferent and Reverse items are flagged.
- [ ] A Must-Be quality standard is agreed in writing.
- [ ] Survivors are passed to RICE.

## Common mistakes

- Classifying by opinion instead of user answers.
- Over-polishing Must-Be features.
- Treating a survey request as proof of value.
- Forgetting that Attractive features decay into Must-Be over time.
- Skipping Reverse, then shipping a forced tutorial.
- Running Kano once and never again after launch.""",
                },
                {
                    "title": 'Competitive analysis — Five Forces and perceptual maps',
                    "duration": '10 min',
                    "body_md": """Do not just list competitors. Structure the analysis. A table of logos tells a client nothing they could not find themselves. A structured analysis tells them whether the market is worth entering and where to stand.

## Porter's Five Forces

The five forces are competitive rivalry, supplier power, buyer power, threat of substitution and threat of new entry. This answers a question founders rarely ask themselves: *is this market worth entering at all?* A market with low rivalry and high buyer power is not the opportunity it looks like.

## Perceptual maps

Plot competitors on two axes, such as price against complexity or enterprise against consumer, and look for the empty quadrant. That is the positioning opportunity. The discipline is in choosing axes that customers actually decide on, rather than axes that flatter your product.

## SWOT

SWOT is simple, and effective only when done honestly. The value is concentrated entirely in the Weaknesses box, which is the one that gets softened.

## The reframe: the real competitive alternative

April Dunford's point, covered in Module 7, is that your competitive alternative is **whatever the customer would use if your product did not exist.** That is very often a spreadsheet, a manual process or doing nothing, not a funded competitor. Analysing only the funded competitors means analysing the wrong opponent.

## The procedure

1. **List alternatives in three groups:** direct competitors, substitutes, and doing nothing.
2. **Run the 48-hour sprint.** Sign up for every product, screenshot every flow, record every price.
3. **Score the five forces** with a sentence of evidence each, not a colour.
4. **Choose two decision axes.** Test them with three customers: do these axes drive your choice?
5. **Plot every alternative,** including the manual process, on the map.
6. **Find the empty quadrant** and ask why it is empty. Either nobody wants it or nobody has built it.
7. **Write the SWOT last,** with one uncomfortable line in Weaknesses.

## Worked example: PortableTenant

The PortableTenant research board included a competitive analysis matrix covering TransUnion SmartMove, Experian RentBureau, Avail and Zillow Rental Manager. A second board benchmarked LeaseRunner, Zillow Rentals and Experian, with user stories for tenants and landlords, onboarding flow analysis and UX annotations across 129 research elements. The matrix compared how each product handled screening, who paid, and whether the report could be reused. The gap was the reusable report owned by the renter. The two-sided adoption risk, where both renters and landlords must agree to the platform, also showed up here as a force: buyer power sits with landlords who already use an incumbent.

## Output format

| Section | Content |
| --- | --- |
| Alternatives | Direct, substitute, do nothing |
| Five Forces | One evidence sentence per force |
| Perceptual map | Two customer-chosen axes, all alternatives plotted |
| SWOT | At least one hard Weakness |
| Verdict | Enter, enter with a niche, or do not enter |

## Checklist

- [ ] Alternatives include manual processes and doing nothing.
- [ ] Every competitor has been signed up for and screenshotted.
- [ ] Each force has a written evidence line.
- [ ] Axes were tested with real customers.
- [ ] The empty quadrant has an explanation.
- [ ] The verdict is stated in one sentence.

## Common mistakes

- Listing only funded competitors.
- Choosing axes where your product happens to win.
- Colouring the Five Forces without evidence.
- Softening the Weaknesses box.
- Copying a competitor's feature grid as the analysis.
- Delivering the analysis without a go or no-go verdict.""",
                },
                {
                    "title": 'Lean Canvas and market sizing',
                    "duration": '12 min',
                    "body_md": """**Lean Canvas** (Ash Maurya) is a one-page business model, completable in under 20 minutes. Nine blocks: Problem, Solution, Key Metrics, Unique Value Proposition, Unfair Advantage, Channels, Customer Segments, Cost Structure, Revenue Streams.

**Fill order matters:** Customer Segments → Problem → UVP → Solution. Not the reverse. Starting from Solution produces a canvas that rationalises a decision already made.

**If you cannot fill a box, that is the signal** — it means discovery is incomplete in that area, not that the box is unimportant.

**Pro tip:** one canvas *per customer segment*. A B2B SaaS serving both SMBs and enterprises needs two, because the problems, channels and pricing are fundamentally different. A single blended canvas describes a customer who does not exist.

**Market sizing — TAM / SAM / SOM**, bottom-up (more credible than top-down):
- **TAM** — total revenue at 100% capture. "Global tenant screening = $4.2B."
- **SAM** — the segment you can realistically reach. "US independent landlords = $1.1B."
- **SOM** — what you can capture in 2–3 years. "5% of US indie landlords = $55M."

The number that gets scrutinised in an investor conversation is SOM, because it is the only one that implies a claim about you rather than about the world.""",
                },
                {
                    "title": 'Personas, anti-personas and MVP strategy',
                    "duration": '12 min',
                    "body_md": """**Personas** go beyond demographics. Build *behavioural* personas capturing goals, frustrations and decision-making patterns — each should feel like a real person you interviewed, because ideally it is one.

**Anti-personas** — explicitly define who the product is **not** for. This is equally important, and it is the artifact that survives contact with a roadmap argument. "That request is from our anti-persona" ends a debate that "I don't think we should build that" does not.

**MVP strategy — an MVP is not a crappy v1.** It is the smallest experiment that validates your riskiest assumption. Four shapes, each suited to a different risk:

- **Concierge** — deliver the service manually before automating. Zappos bought shoes from stores and shipped them.
- **Wizard of Oz** — users see a product interface; humans do the work behind it.
- **Single-Feature** — build one feature exceptionally well. Linear launched with task management only: no roadmaps, no docs, no wikis.
- **Landing Page** — validate demand before writing code. Buffer got 100K signups from a page describing the product.

Choosing the shape is a function of what you are unsure about. If the risk is "will anyone want this", a landing page answers it for a fraction of the cost of the thing itself.""",
                },
            ],
        },
        {
            "title": 'Module 3: The Discovery Interview',
            "lessons": [
                {
                    "title": 'The four-block structure',
                    "duration": '10 min',
                    "body_md": """Varritech runs a structured discovery interview with every prospective client. It lasts **45-60 minutes** and has four blocks. The same script is used with every new engagement, which is what makes the results comparable across clients.

This is explicitly **not a sales call.** It is a technical deep-dive designed to surface hidden complexity, misaligned expectations and the real problem behind the stated request.

## The four blocks

| Block | Focus | Time |
| --- | --- | --- |
| 1 | The Vision | 10 min |
| 2 | The Market | 10 min |
| 3 | The Technical Reality | 15 min |
| 4 | Constraints and Expectations | 10 min |

## Why the order matters

The ordering is deliberate, and it is the part most people get wrong when improvising. Vision comes first, because a founder who has not been allowed to describe their product will keep steering back to it regardless of what you ask. Constraints come **last**, because asking about budget early reframes everything after it as a negotiation.

Technical Reality gets the largest block, because it is where the surprises are: a compliance requirement, an integration with a system that has no API, an existing codebase in an unexpected state.

## The procedure

1. **Send an agenda** the day before with the four blocks and the recording notice.
2. **Open with consent.** Ask permission to record and explain it is for accuracy.
3. **Block 1, Vision.** Ask for the product in one sentence "as if explaining it to a stranger at a coffee shop". Ask who the primary user is and what frustrates them today. Ask what success looks like in 12 months, and what happens if they do not build it.
4. **Block 2, Market.** Ask for the top three competitors, what each does well and badly, and the exact words potential users used. Ask how the first 100 users will find them, and how they chose their pricing.
5. **Block 3, Technical Reality.** Walk the core flow from first touch to the "aha" moment. Ask about integrations, compliance (HIPAA, GDPR, PCI-DSS, SOC 2), existing code or designs, and platforms.
6. **Block 4, Constraints.** Ask about budget range, hard deadlines, team and decision makers. Close with: what would make this engagement a failure, and what would make it a home run?
7. **Debrief within 24 hours** and feed the transcript into the PRD template.

## Worked example: why Block 3 is the longest

On a two-sided marketplace such as PortableTenant, the answer to "who are the user classes?" produced three: renter, landlord and partner developer. Each brought different integration and compliance needs, including FCRA and GDPR considerations. None of that would have appeared if the call had stayed at the vision level. The SRS later captured all of it in the Overall Description section.

## Record it

**Record it, with permission.** The client's exact words become user stories, marketing copy and success metrics. Varritech takes raw transcripts and feeds them into its PRD template.

## Checklist

- [ ] Agenda and recording notice sent the day before.
- [ ] Consent confirmed on the call.
- [ ] Timer set for each block.
- [ ] Budget question held until Block 4.
- [ ] The failure and home-run question asked.
- [ ] Transcript saved and linked to the project.

## Common mistakes

- Turning the call into a pitch.
- Asking about budget in the first ten minutes.
- Cutting Block 3 short because the client wants to talk vision.
- Taking notes instead of recording.
- Accepting "we will figure out compliance later".
- Leaving without naming the day-to-day contact and the final decision maker.""",
                },
                {
                    "title": 'Block 1 — The Vision, and Block 2 — The Market',
                    "duration": '12 min',
                    "body_md": """**Block 1: The Vision (10 min)**
1. *"Describe your product in one sentence as if explaining it to a stranger at a coffee shop."*
2. *"Who is the primary user? Paint me a picture of their day — what frustrates them right now?"*
3. *"If this product is wildly successful in 12 months, what does that look like? Revenue? Users? Impact?"*
4. *"What happens if you don't build this? What's the cost of doing nothing?"*

Question 4 is the highest-yield question in the entire script. It is the only one that tests whether the problem is urgent, and a vague answer to it is the single strongest predictor of a project that stalls.

**Block 2: The Market (10 min)**
1. *"Who are your top 3 competitors? What do they do well? What do they get wrong?"*
2. *"Have you talked to potential users? What exact words did they use to describe their pain?"*
3. *"What's your go-to-market strategy? How will the first 100 users find you?"*
4. *"What's your pricing model? How did you arrive at that number?"*

Question 2 is doing double duty — it asks whether they have done customer research at all, and if they have, it harvests the verbatim language. "How did you arrive at that number?" similarly reveals whether pricing is reasoned or inherited from a competitor's page.""",
                },
                {
                    "title": 'Block 3 — Technical Reality, and Block 4 — Constraints',
                    "duration": '12 min',
                    "body_md": """**Block 3: The Technical Reality (15 min)**
1. *"Walk me through the core user flow — step by step, first touch to 'aha' moment."*
2. *"Any third-party integrations required? Payment processors? APIs? Data sources?"*
3. *"What are the compliance or regulatory requirements? HIPAA? GDPR? PCI-DSS? SOC 2?"*
4. *"Do you have existing code, designs or documentation? Or are we starting from zero?"*
5. *"What platforms? Web only? iOS? Android? All three?"*

Question 3 is the one that most often changes the estimate by an order of magnitude, and founders routinely do not volunteer it because they do not think of compliance as a feature. Ask it explicitly, by name, every time.

**Block 4: Constraints & Expectations (10 min)**
1. *"What's your budget range? This helps us scope appropriately — MVP vs full platform."*
2. *"Is there a hard deadline? A launch event, investor demo, or seasonal window?"*
3. *"What does your team look like? Who is our day-to-day contact? Who makes final decisions?"*
4. *"What's the one thing that would make you say 'this engagement was a failure'? And what would make it a home run?"*

Question 3 identifies the decision-maker, which determines whether the engagement can move. Question 4 gives you the success criteria in the client's own words — write them down verbatim and put them in the SRS.""",
                },
            ],
        },
        {
            "title": 'Module 4: The Software Requirements Specification',
            "lessons": [
                {
                    "title": 'Why an SRS, and how it differs from an SOW',
                    "duration": '10 min',
                    "body_md": """The Software Requirements Specification (SRS) is the engineering contract between stakeholders and the development team. It converts discovery insight into precise functional requirements, system behaviours, technical constraints and acceptance criteria. If you sell development to enterprise clients, this is the document that keeps scope from drifting.

## SRS versus SOW

The distinction that matters:

- **An SOW defines what you will deliver and when.** It is commercial.
- **An SRS defines exactly how the system must behave**, down to every edge case, error state and integration point. It is technical.

| | SOW | SRS |
| --- | --- | --- |
| Nature | Commercial | Technical |
| Answers | What and when | How the system behaves |
| Contains | Milestones, deliverables, dates | Requirements, edge cases, acceptance criteria |
| Failure if missing | No agreed commercial scope | Behaviour is argued during the build |

Having both is not redundancy. An SOW alone leaves every behavioural question to be settled during the build, which is when settling them is most expensive and least neutral. An SRS alone has no dates or money attached.

## The Varritech template

The Varritech template has **8 sections, based on IEEE 830**, adapted for modern product development and evolved over 20+ engagements. Its stated purpose is to eliminate ambiguity before a line of code is written. It has been applied across verticals including AI telehealth, fleet management, payment platforms, AI crowdfunding, CRM systems, knowledge bases and mobile apps.

## The procedure

1. **Start from the discovery brief,** not from a blank page.
2. **Draft the scope boundary first.** Write in-scope and out-of-scope lists before anything else.
3. **Map user classes** and the operating environment.
4. **Write functional requirements by feature area,** each with a user story and acceptance criteria.
5. **Add non-functional requirements** for performance, security, usability, reliability and scalability.
6. **Link the SOW.** Every SOW milestone should have the requirements that satisfy it.
7. **Review with the client** line by line, then mark the version Approved.
8. **Trace forward.** Every requirement traces to a user story, and every user story to a test case.

## Worked example: PortableTenant

The reference implementation is the PortableTenant Integration Platform SRS v1.0, a two-sided marketplace with three user classes, approved in IEEE 830 / Varritech SRS format. It is a good example of the harder parts of the template: multiple user classes, partner integrations, affiliate tracking and compliance constraints all have to be written in language a landlord, a renter and a developer can each check. The project then ran on SOW-driven epics and stories in ClickUp, so each requirement had a home on the board.

## When to write the SRS

Write it after discovery and before the first sprint. If the client is not ready to fund a full SRS, write sections 1 to 3 and treat the rest as a paid next step.

## Checklist

- [ ] The discovery brief is attached.
- [ ] In-scope and out-of-scope lists exist.
- [ ] User classes are named.
- [ ] Each requirement has acceptance criteria.
- [ ] SOW milestones map to requirements.
- [ ] The client approved a numbered version.

## Common mistakes

- Treating the SRS as a longer SOW.
- Writing requirements as vague goals such as "fast" or "secure".
- Leaving out-of-scope blank.
- Letting the document drift after approval with no revision history.
- Skipping the SRS on "small" projects and arguing behaviour later.
- Writing it alone and not reviewing it with the client.""",
                },
                {
                    "title": 'The 8-section template, part 1',
                    "duration": '12 min',
                    "body_md": """The Varritech SRS template has eight sections. This lesson covers the first four, which carry the business context, the system description, the requirements themselves and the commercial considerations. Your job as an agency owner is to make each one specific enough to be checked.

## Sections 1 to 4

**1. Executive Summary and Introduction.** Project context, purpose, scope and stakeholder alignment, with explicit **in-scope versus out-of-scope** boundaries, definitions, acronyms and document references. For PortableTenant: *"a tenant screening platform enabling renters to maintain a single, reusable screening report."* The out-of-scope list is the most-read part of this section for the entire engagement.

**2. Overall Description.** Product perspective, system context diagrams, product functions, user classes and characteristics, operating environment, design constraints and assumptions. PortableTenant mapped three user classes (renter, landlord, partner developer), hardware and software dependencies, and the two-sided marketplace constraint.

**3. Specific Requirements.** The core. Functional requirements organised by feature area (user management, screening reports, landlord portal, affiliate tracking). Non-functional requirements: performance, security, usability, reliability, scalability. Also external interface requirements, system features with stimulus and response sequences, data requirements with entity schemas, UI specifications, and complete user stories with acceptance criteria.

**4. Project and Business Considerations.** Budget breakdown (development plus operational), phased timeline, success metrics (technical KPIs, business KPIs, engagement), risk analysis, competitive analysis, and marketing and analytics requirements.

## What each section protects

| Section | Protects against |
| --- | --- |
| 1 | Scope creep, because the out-of-scope list is on paper |
| 2 | Missed user classes and hidden dependencies |
| 3 | Argument over behaviour during the build |
| 4 | Surprises in budget, timeline and risk |

## The procedure

1. **Write Section 1 from the discovery brief.** Keep the scope statement to one paragraph.
2. **List out-of-scope items explicitly,** including the ones the client hopes are in.
3. **Draw the context diagram for Section 2.** Show every external system and every user class.
4. **Group Section 3 requirements by feature area.** Use one user story per requirement.
5. **Write acceptance criteria** a tester could run without asking you anything.
6. **Pull Section 4 from the SOW** and the RICE-ranked roadmap, then add risks in three groups: technical, business and market.
7. **Cross-check:** every Section 4 success metric must be measurable by something specified in Section 3.

## Worked example: an acceptance criterion

For a landlord portal, a weak requirement says "landlords can view reports." A checkable one says who, what, and what happens on failure: an authenticated landlord can open a screening report a renter has shared with them, and an unauthorised user sees a clear access error rather than report data. The second version names the user class from Section 2, the behaviour from Section 3, and the error state a tester can verify. The same pattern repeats across user management, screening reports and affiliate tracking.

## Checklist

- [ ] Out-of-scope list written and reviewed with the client.
- [ ] Every user class has a name and a description.
- [ ] Every requirement has a user story and acceptance criteria.
- [ ] Non-functional requirements are stated, not implied.
- [ ] Budget, timeline and risks are in Section 4.
- [ ] Each success metric can be measured by the system.

## Common mistakes

- Writing the out-of-scope list last, or not at all.
- Mixing business goals into Section 3.
- Describing screens instead of behaviour.
- Leaving error states and edge cases out.
- Listing risks with no owner or mitigation.
- Setting success metrics that nothing in the system can measure.""",
                },
                {
                    "title": 'The 8-section template, part 2',
                    "duration": '12 min',
                    "body_md": """**5. Technical Specifications** — architecture overview with system diagrams, the full technology stack decisions, API specifications with design principles and rate limiting, database schema with core table designs, and security architecture covering authentication flows.

This section exists to prevent *"I thought you were using Firebase"* moments. Write it even when the stack feels obvious to everyone in the room, because "everyone in the room" changes.

**6. Testing Requirements** — test strategy across levels (unit, integration, e2e, performance), test environments, feature-level acceptance criteria for **every** requirement, UAT protocols, and performance benchmarks with specific targets for response times, API latency and load.

**7. Deployment & Maintenance + Appendices** — deployment strategy and release process, support tiers and SLAs, update strategy with monitoring and maintenance plans, documentation deliverables. Appendices carry visual references (screen flow diagrams, key mockups), glossary and revision history.

**The traceability rule that ties it together: every requirement traces back to a user story, and every user story traces to a test case.** That chain is what makes the SRS auditable rather than decorative — and it is the same chain the ClickUp structure in Module 6 implements as SOW Milestone → Epic → Story → Task → PR → Deployment.""",
                },
            ],
        },
        {
            "title": 'Module 5: Branded Delivery Documents',
            "lessons": [
                {
                    "title": "Show, don't tell",
                    "duration": '10 min',
                    "body_md": """Clients do not only want working software. They want **confidence that the process is professional and documented**, and something tangible to show their own stakeholders. Branded delivery documents are how an agency turns invisible work into visible progress.

## The three jobs of a delivery document

Branded delivery documents do three jobs at once:

- They build trust.
- They create a paper trail.
- They give the client an artifact they can forward to a board, an investor or a co-founder without having to translate anything.

## The four types

| Type | Tool | What it contains |
| --- | --- | --- |
| Weekly Status Report | Canva and Notion | Sprint progress, blockers, demos |
| Video Proof and Feature Delivery Doc | Notion | Screen recording of each delivered feature |
| Technical Delivery Document | Notion | Implementation detail, edge cases, testing, deployment |
| SOW Cover Banner | HTML/CSS and Playwright | Branded banner, permanently hosted |

1. **Weekly Status Reports** are branded decks showing sprint progress, blockers and demos. Every active project maintains its own series. PortableTenant, Thunder and Ffreya each run 6-9 page weekly decks.
2. **Video Proof and Feature Delivery Docs.** For Thunder, each entry carries the feature name, a video walkthrough, the acceptance criteria met, and any known limitations.
3. **Technical Delivery Documents.** The Apple IAP integration document for PilotLogAi is the reference example: implementation details, edge cases handled, testing procedures and deployment instructions.
4. **SOW Cover Banners.** Every SOW and delivery document gets a custom Varritech-branded banner with a dark theme, purple gradients, lime accents and hex grid patterns.

## Why the "known limitations" field matters

Note the "known limitations" field in the video proof doc. Volunteering limitations in the delivery artifact is what makes the rest of it credible. A client who finds a limitation themselves will doubt every other line. A client who read it in your document will trust the rest.

## The procedure

1. **Create the document series on day one,** not at the first deadline.
2. **Fix the weekly cadence** and the day it lands. Keep it the same each week.
3. **Record each feature** as it passes QA, against its acceptance criteria.
4. **Write the entry** with the feature name, the video link, the criteria met and the limitations.
5. **Add the weekly summary** with sprint progress, blockers and next week.
6. **Check the brand,** then send it to the client's named contact.
7. **Store a copy** in the project Space so there is a paper trail.

## Worked example: Thunder

On Thunder, the Video Proof page accumulated one entry per delivered feature. By the end of a sprint the client could open one page, watch each feature working, and read the criteria it satisfied and what it did not yet do. That page, plus the weekly deck, was what the client's own stakeholders saw.

## Checklist

- [ ] Weekly deck template exists for this project.
- [ ] Video proof page created before the first feature ships.
- [ ] Every entry has a limitations line, even if it says none known.
- [ ] Technical delivery docs exist for integrations.
- [ ] SOW banner generated and hosted.
- [ ] Documents are stored where the client can reach them.

## Common mistakes

- Sending a status deck only when something goes wrong.
- Recording demos that skip the acceptance criteria.
- Hiding limitations to look polished.
- Producing documents the client cannot forward without explanation.
- Inconsistent branding between documents.
- Writing the delivery doc after the engagement ends.""",
                },
                {
                    "title": 'The weekly artifact as the primary channel',
                    "duration": '10 min',
                    "body_md": """The weekly status report is not a formality attached to the board. On client work it **is** the primary communication channel, and the board is the detail underneath it.

That ordering is the single most consequential decision in client communication, and the reasoning is covered in full in the *Running the Client Board* course. The short version: pushed, curated updates showing completed work reliably build trust. An uncurated board login does the opposite, because clients open it for the first time at the moment they are already worried, with no context to interpret what they see.

The structure that works, in order:
- **Traffic light** — on track / at risk / off track. One word.
- **What we learned** — the finding, not the activity.
- **Top issues and risks** — only the ones with a decision attached.
- **Decisions needed from you** — usually the shortest section, always the point of the document.
- **What's next**, plus every item from last week that slipped, named.

Then full detail below for anyone who wants it. **One document with a summary on top — never two versions for two audiences.** Two versions is how you end up telling two people different things.""",
                },
            ],
        },
        {
            "title": 'Module 6: Project Structure in ClickUp',
            "lessons": [
                {
                    "title": 'Workspace architecture',
                    "duration": '10 min',
                    "body_md": """Project management tooling is only as good as its structure. A messy workspace leads to lost tasks, missed deadlines and confused team members, and it makes it unsafe to let a client look inside. Varritech runs one workspace with a Space per client or product.

## The architecture

One workspace, *Varritech Development Services*, with a Space per client or product plus shared internal Spaces. The guide records 23 active project Spaces.

```
Varritech Development Services (Workspace)
├── Marketing      (company-wide)
├── Management     (internal ops)
├── Engineering    (shared standards)
├── Design         (shared assets)
├── PortableTenant (client project)
├── Thunder        (client project)
├── Ffreya         (client project)
├── PilotLogAi     (client project)
└── ... and more active spaces
```

Space-per-client keeps permissions, statuses and workflows isolated while preserving a bird's-eye view across everything.

## Permissions

The permissions consequence is the practical one: a client is added as a **Guest** to their own Space and can see nothing else. This is what makes client visibility safe to grant at all.

## Key patterns inside a Space

| Pattern | What it means |
| --- | --- |
| SOW-driven epics and stories | Every SOW milestone is an Epic, every deliverable a Story |
| Time-boxed sprint lists | One List per sprint, named with its date range |
| Separate support track | Bugs and enhancements live outside the sprint workflow |
| Marketing as a parallel track | Its own list in the same Space |
| Custom statuses | Sprint: To Do, In Progress, In Review, QA, Done |

This creates a traceability chain from contract to code: SOW milestone, Epic, Story, Task, PR, Deployment.

## Set up a Space step by step

1. **Create a Space** named after the project or client.
2. **Create a Sprint Folder** with the statuses To Do, In Progress, In Review, QA, Done.
3. **Add a Backlog list** inside it for unprioritised work.
4. **Create folderless lists** for client bugs and enhancements, and for SOW-based epics.
5. **Add people with the right roles:** Admin, Member, and Guest for the client.
6. **Set up automations,** such as assigning sprint tasks on status change and notifying Slack on blockers.
7. **Make sprint list templates** so a new sprint takes 30 seconds to set up.

## Worked example: PortableTenant versus PilotLogAi

PortableTenant is a larger project with 160+ active tasks across engineering, support and marketing, so it has a Sprint Folder, Support Sprints, a marketing list, a client requested bugs list, and epic and story lists. PilotLogAi uses a leaner structure with a Sprint Folder only, because it has a smaller team (two developers), a shorter engagement and clear scope from day one. Match structure to complexity. Start minimal and add structure only when it solves a real coordination problem.

## Two cautions from real incidents

- A misconfigured fallback list can silently route tickets into the wrong Space. Verify where a ticket actually landed, not just that creation succeeded.
- Billing-relevant estimates belong on the list the engagement bills from. On PortableTenant that is **Support Sprints**, not the dev folder.

## Checklist

- [ ] One Space per client or product.
- [ ] The client is a Guest in their own Space only.
- [ ] Epics and stories are built from the SOW.
- [ ] Support work has its own list.
- [ ] Billing estimates sit on the billing list.
- [ ] A ticket creation test confirms the landing Space.

## Common mistakes

- Putting several clients in one Space.
- Giving a client Member access to the workspace.
- Mixing support requests into the sprint list.
- Over-engineering a small project.
- Trusting that a ticket landed in the right place without checking.
- Logging billable estimates in the wrong folder.""",
                },
                {
                    "title": 'The five PM patterns',
                    "duration": '14 min',
                    "body_md": """**1. SOW-driven Epics and Stories.** Every SOW milestone becomes an Epic; every deliverable within it becomes a Story; Stories break into Tasks. This produces a traceability chain from contract to code: **SOW Milestone → Epic → Story → Task → PR → Deployment.** It is the SRS traceability rule (Module 4) implemented in the tool.

**2. Time-boxed sprint lists.** Each sprint is its own List inside the Sprint Folder, named with date ranges — "Sprint 1 (9/1 – 9/7)". Tasks are pulled from Backlog during planning. **Completed sprints become an immutable record of what was delivered**, which is what makes a billing conversation short.

**3. A separate support track.** Bugs and client-requested enhancements live in dedicated folderless lists, not the sprint workflow, so support does not derail planned feature work. PMs triage weekly and promote critical items into the next sprint.

**4. Marketing as a parallel track.** Marketing tasks run in their own folderless list in the same Space, giving the PM visibility into the full product lifecycle rather than just engineering.

**5. Custom statuses per workflow.** Sprint folders: To Do → In Progress → In Review → QA → Done. Support: New → Triaged → Scheduled → Fixed → Verified. Marketing: Ideation → Draft → Review → Published.

PortableTenant runs all five across 160+ active tasks. PilotLogAi runs a leaner structure — sprint folder only, bugs straight into the next sprint — because it has two devs and a clear scope.""",
                },
                {
                    "title": 'Setting up a Space, and matching structure to complexity',
                    "duration": '10 min',
                    "body_md": """The setup checklist:

- [ ] Create a Space named after the project/client.
- [ ] Create a Sprint Folder with statuses: To Do → In Progress → In Review → QA → Done.
- [ ] Create a Backlog list inside the Sprint Folder for unprioritised work.
- [ ] Create folderless lists: *Client Bugs/Enhancements* and *Epics (SOW-based)*.
- [ ] Add team members with roles — Admin, Member, **Guest for the client**.
- [ ] Set up automations: assign sprint tasks on status change, notify Slack on blockers.
- [ ] Create sprint list templates so a new sprint takes 30 seconds.
- [ ] Connect ClickUp to the Slack channel for task notifications.

**The governing lesson: your structure should match your project's complexity.** Do not over-engineer a simple project; do not under-engineer a complex one. Start with the minimal viable structure and add complexity only when it solves a real coordination problem.

That principle has a stricter form in the client-board doctrine, and it is worth adopting here: **an artifact with no recurring review should not exist.** Do not add a custom field unless something reads it. Do not wire 30 dependencies unless you will walk them every week. Four columns that are all true beat nine that are aspirational.""",
                },
            ],
        },
        {
            "title": 'Module 7: Validation, Positioning and Metrics',
            "lessons": [
                {
                    "title": 'Product-market fit is measurable',
                    "duration": '12 min',
                    "body_md": """Product-market fit (PMF) is not a feeling. It is measurable, and an agency that can measure it gives its clients a reason to keep investing. There are two measurements.

## Measurement 1: the Sean Ellis test

Sean Ellis, founder of GrowthHackers, created the simplest PMF test. Survey users with one question: *"How would you feel if you could no longer use [product]?"* The options are Very Disappointed, Somewhat Disappointed and Not Disappointed.

- **40%+ "Very Disappointed" means PMF is achieved.**
- **Below 25% means pivot or iterate.**
- **Sample:** a minimum of 40 responses, from users who used the product at least twice in the last two weeks.

That sampling rule is the part people break. Surveying your full signup list, including people who never activated, measures your marketing, not your product, and it reliably returns a discouraging number that means nothing.

## Measurement 2: retention curves

Retention is the stronger signal. If the curve **flattens** rather than decaying to zero, you have PMF. If it asymptotes at 20%+ monthly, you have strong PMF. Track cohort retention over 8-12 weeks. Good SaaS retention is **90%+ monthly for B2B** and **40%+ for B2C**.

Retention beats the survey because it is behavioural. People overstate disappointment in surveys and understate it by leaving. When the two disagree, believe the curve.

| Signal | Source | Strength |
| --- | --- | --- |
| Sean Ellis score | Survey of active users | Fast, stated |
| Retention curve | Cohort analytics | Slower, behavioural |

## The procedure

1. **Define "active".** Use the product at least twice in the last two weeks.
2. **Build the sample.** Pull active users only and aim for at least 40 responses.
3. **Send the one question** with the three answer options and nothing else.
4. **Calculate** the share answering Very Disappointed.
5. **Chart cohorts.** Group users by signup week and plot the share still active at week 1, 2, 4, 8 and 12.
6. **Compare** the two signals. If they disagree, trust the curve.
7. **Ask the Very Disappointed group why.** Their answers are your positioning copy and your next roadmap.
8. **Decide:** scale, iterate, or pivot, with the numbers attached.

## Worked example: what to measure on a Varritech build

On a product like TutorAssist AI, where AI personalisation was the core value and gamification was the retention mechanism, the useful question is whether students who used the companion at least twice kept coming back. Survey that group only. Then plot weekly cohorts against the mechanism you built to hold them. If the curve flattens, the mechanism works. If it does not, the survey is the place to learn why. Analytics events from a Scalewright Installation supply the cohort data.

## What to tell a client

Never say "we have PMF" from a feeling. Say what the sample was, what the percentage was, and what the curve shows.

## Checklist

- [ ] "Active user" is defined in writing.
- [ ] At least 40 qualifying responses collected.
- [ ] Survey sent only to qualifying users.
- [ ] Cohort retention charted for 8-12 weeks.
- [ ] Both signals compared.
- [ ] Follow-up asked of the Very Disappointed group.

## Common mistakes

- Surveying the whole signup list.
- Calling it PMF at 30% because the team is hopeful.
- Reading one week of retention as a curve.
- Ignoring the curve when the survey looks good.
- Skipping the "why" follow-up.
- Reporting B2C retention targets for a B2B product.""",
                },
                {
                    "title": 'Positioning and opportunity solution trees',
                    "duration": '12 min',
                    "body_md": """Two frameworks help you connect a product to a market: April Dunford's positioning and Teresa Torres's opportunity solution trees. One tells you what the product is for and who it is for. The other keeps you from jumping to features before you understand the problem space.

## April Dunford's positioning

Dunford's framework has five components. Get them right and the messaging writes itself. Get them wrong and no marketing budget saves you.

| # | Component | Question |
| --- | --- | --- |
| 1 | Competitive alternatives | What would customers use if you did not exist? |
| 2 | Unique attributes | What do you have that the alternatives do not? |
| 3 | Value | What do those attributes enable for the customer? |
| 4 | Target customer | Who cares **most** about that value? Not "everyone." |
| 5 | Market category | What context makes your value obvious? |

Component 1 is where most positioning goes wrong, because teams benchmark against the competitor they fear rather than the alternative the customer actually uses. Include spreadsheets, manual processes and *doing nothing*. For market category, think "CRM" versus "sales acceleration platform": the label changes what the buyer compares you with.

## Teresa Torres: Opportunity Solution Trees

The structure is **Desired Outcome, then Opportunities (customer needs and pain points), then Solutions, then Experiments.** It prevents jumping to features without understanding the problem space.

**Key principle: generate at least 3 solutions per opportunity before committing to one.** The first solution to any opportunity is almost always the most obvious one, which is why every competitor has already built it.

## The procedure

1. **Write the desired outcome** as one measurable business result.
2. **List opportunities** from your discovery interviews, in the customer's words.
3. **Pick one opportunity** to work on first.
4. **Generate at least three solutions** for it. Force yourself past the obvious one.
5. **Turn each solution into a small experiment** with a pass or fail condition.
6. **Run the positioning pass** on the winner: alternatives, attributes, value, target, category.
7. **Write the one-sentence positioning** and test it with five target customers.

## Worked example: PortableTenant

For a tenant screening platform, the competitive alternatives were not only TransUnion SmartMove, Experian RentBureau, Avail and Zillow Rental Manager. They also included the landlord running their own check, and the renter paying for a fresh report at every application. The unique attribute was one reusable report. The value was fewer repeated fees and faster applications for the renter. The target customer was the renter who applies to many places. Because the platform needs both renters and landlords to agree, the opportunity tree had two branches, and experiments were designed for each side separately.

## Checklist

- [ ] Alternatives include "do nothing" and manual processes.
- [ ] The target customer is a specific group.
- [ ] The market category was chosen on purpose.
- [ ] Each opportunity has three or more solutions.
- [ ] Each solution maps to an experiment.
- [ ] Positioning tested with real customers.

## Common mistakes

- Positioning against the competitor you fear most.
- Naming the target customer as "everyone".
- Committing to the first solution you think of.
- Writing opportunities as solutions, such as "we need a dashboard".
- Skipping the desired outcome.
- Treating the tree as a one-time exercise.""",
                },
                {
                    "title": 'North Star and pirate metrics',
                    "duration": '10 min',
                    "body_md": """Metrics decide what a team builds next. Two frameworks keep an agency's clients honest: the North Star Metric tells you what to optimise, and AARRR tells you where in the funnel the problem is.

## The North Star Metric

The North Star is one metric capturing the core value delivered to users. It is **not revenue**. It is the leading indicator revenue follows.

- Airbnb: **nights booked** (not revenue, not signups).
- Spotify: **time spent listening** (not subscribers).
- Slack: **messages sent in channels** (not DAUs).
- PortableTenant: **screening reports delivered to landlords**.

The pattern in all four: the metric counts an instance of the value actually being delivered, not an instance of someone agreeing to try. Signups and subscribers are both easy to move without delivering anything.

## AARRR (Pirate Metrics)

Dave McClure's funnel has five stages, each with its own measures.

| Stage | Question | Example measures |
| --- | --- | --- |
| Acquisition | How do users find you? | Channels, CAC, traffic sources |
| Activation | Is the first experience good? | Onboarding completion, time-to-value |
| Retention | Do they come back? | DAU/MAU, cohort curves |
| Revenue | Do they pay? | ARPU, LTV, conversion rate |
| Referral | Do they tell others? | NPS, viral coefficient, referral rate |

## The procedure

1. **Describe the value moment** in one sentence: what happens when the user gets what they came for?
2. **Name the countable event** that marks it. This is the candidate North Star.
3. **Test it:** can it rise while real value falls? If yes, choose a stricter event.
4. **Map AARRR** with one primary measure per stage.
5. **Instrument the events** in analytics before launch, not after.
6. **Find the weakest stage** by comparing each to a target agreed with the client.
7. **Push the finding to the founder** with a recommended action.

## Worked example: PortableTenant

For PortableTenant, "screening reports delivered to landlords" counts the moment value lands, because a landlord actually receives a usable report. A signup count would not, since a renter can sign up and never share anything. Each AARRR stage then gets a concrete event. Acquisition is how renters and landlords arrive. Activation is the first report created. Retention is reuse across applications. Revenue is tenant fees and partner commissions. Referral is a landlord inviting another. Because both sides must adopt, each stage has a renter measure and a landlord measure.

## Connecting to a Scalewright Installation

Instrumenting these deliberately is what the **event-driven analytics** piece of a Scalewright Installation is built on. The discipline of pushing the finding to the founder, rather than leaving it in a dashboard, is what makes it get used.

## Checklist

- [ ] The value moment is written in one sentence.
- [ ] The North Star counts delivery, not agreement.
- [ ] Each AARRR stage has one primary measure.
- [ ] Events are instrumented before launch.
- [ ] Targets are agreed with the client.
- [ ] A named person receives the weekly finding.

## Common mistakes

- Choosing revenue as the North Star.
- Choosing signups, which move without delivering value.
- Tracking dozens of metrics per stage.
- Instrumenting after launch and having no baseline.
- Leaving findings in a dashboard nobody opens.
- Ignoring that two-sided products need measures for both sides.""",
                },
            ],
        },
    ],
}
