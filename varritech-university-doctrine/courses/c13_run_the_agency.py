# Varritech University: Enterprise Agency track, course C8
# Sources: contractor-seat-on-helper-mac, cash-basis-financial-statements-mercury-stripe,
#          mercury-spend-breakdown, client-deliverable-invoice-gate,
#          stripe-retainer-subscription-reminders, stripe-invoice-after-checkout-payment,
#          service-agreement-builder, memory (contractor agreements, AP inbox, hours bank,
#          every charge saves the payment method, retainer billing)

COURSE = {
    'slug': 'run-the-agency',
    'title': 'Run the Agency',
    'subtitle': 'Contractors and seats, hours banks, margins, cash basis finance, and billing and collections for an enterprise agency',
    'category': 'Business',
    'badge': 'Enterprise Track',
    'badge_color': 'purple',
    'level': 'Advanced',
    'level_color': 'purple',
    'instructor': 'Cristiano Varriale',
    'initials': 'CV',
    'duration': '3h',
    'price': None,
    'cta_label': 'Start Course',
    'cta_color': 'green',
    'sort_order': 30,
    'published': True,
    "modules": [
        {
            "title": 'Module 1: Contractors and Seats',
            "lessons": [
                {
                    "title": 'The contractor agreement',
                    "duration": '13 min',
                    "body_md": """An enterprise agency rarely runs on employees alone. You need specialists for a quarter, a timezone, or a single build. Contractors give you that flexibility. They also give you legal and security risk if you set them up carelessly.

This lesson covers the agreement. The next two cover access and payment.

## Why contractor, not employee

Varritech, Inc. has no entity or payroll in Brazil or the EU. Its team members there work as independent contractors, so the paper has to say so. A contract that reads like employment while you treat the person as a contractor is the worst of both.

## What a contractor agreement holds

Varritech's contractor agreements for team members follow one pattern.

| Clause | What it says |
|---|---|
| Role and scope | Client operations, customer success, marketing or engineering |
| Pay basis | An hourly rate in the contractor's currency |
| Hours cap | A weekly maximum, so cost cannot run away |
| Invoicing | A monthly invoice, paid within 15 days |
| Notice | 14 days either way |
| Governing law | Delaware |
| Client non solicit | 12 months, so a contractor cannot take your clients |
| Commission | Blank until agreed, then written in |

Two lessons come from the notes on these agreements. A commission percentage left blank is a trap, because a clause with no number cannot be enforced. And effective dates left blank mean a start date nobody agreed.

## Steps

1. Decide the arrangement: hourly with a cap, a fixed monthly scope, or a retainer.
2. Write the role in one sentence and list what is out of scope.
3. Set the weekly hours cap. Even a trusted contractor needs a ceiling.
4. Fill in every number. Rate, currency, commission, effective date. Blank means undecided.
5. Add the non solicit and a confidentiality clause. Enterprise clients will ask for both.
6. Use one source file in three forms: the plain text source, the branded print version and the signable PDF. Change all three together or they drift.
7. Send for signature. Do not send a draft with blanks.

## Worked example

Varritech drafted two contractor agreements on the same day, one for client operations at an hourly dollar rate and one for customer success at an hourly euro rate with a KPI ramp. The second still had a blank commission field, and the signing tool had no field to type it. The fix was to add a text field by hand or supply the number and re render the PDF.

Lesson: check the signing tool can capture every term before you send. A clause you cannot complete in the document is a clause you cannot enforce.

## Why enterprise buyers care

Large clients ask about subcontractors. They want to know who touches their data and under what terms. A clean contractor file lets you answer in one email.

## Checklist

- [ ] The agreement says independent contractor and matches how I work with them.
- [ ] Rate, currency, hours cap and notice period are filled in.
- [ ] The client non solicit is in writing.
- [ ] No field is blank or left to "we will discuss."
- [ ] All three file forms match.
- [ ] The signing tool can capture every term.

## Common mistakes

- Treating a contractor like staff while the paper says otherwise.
- Leaving the commission percentage blank.
- Setting no weekly cap.
- Editing the PDF without updating the source.
- Sending a draft to sign with empty effective dates.
""",
                },
                {
                    "title": 'A safe working seat for a contractor',
                    "duration": '13 min',
                    "body_md": """An enterprise client's data is on your machines. A contractor who works on it needs access, and you need to limit what that access reaches. This lesson shows the pattern Varritech uses to give an engineer a real working seat without exposing the founder's files.

## The principle

Give the contractor a seat that does the work and nothing else. Never the founder's main computer. Never a shared shell inside a team portal container, because that would hand over keys and cookies.

## What a seat is

A seat is a separate, standard user account on a helper computer, reachable over a private network, with its own login to your tools. The helper computer is not where you keep your personal files.

## Steps

1. Choose a helper machine, not your main one.
2. Lock the owner's home folder first. New users on macOS join a shared group, and an owner home may be readable by that group, which can expose configuration and secrets. Set the home folder to owner only, and check before and after.
3. Create the contractor as a standard user, not an admin, with a random password.
4. Allow remote login only for the people who need it, with key based access and no password logins.
5. Keep the machine awake and set to restart after a power loss.
6. Prefer remote control of the coding tool over giving a shell. The contractor signs in with their own account and drives the session from a browser or app. They do not need to log in over SSH.
7. If a shell is needed, give network access to that machine and that port only, never the whole private network.
8. Give the contractor their own keys and logins. Do not share the team's token, because one weekly limit outage then stops everyone.
9. Verify. As the contractor, try to list the owner's home. You must see Permission denied. Try to reach other machines on the private network. It must fail.

## Worked example

Varritech set up a seat for an engineer on a second Mac. The owner folder was locked first. The engineer got a standard user, key only remote login, and a remote control session tied to his own AI coding subscription. The rule was that the engineer should not have to SSH in at all.

One snag appeared with source control. A fine grained access token lists an organization as an owner only for real members. An outside collaborator cannot pick it. The fix was a classic token limited to the repositories he already had, or making him a member.

## Checklist

- [ ] The seat is on a helper machine, not my main one.
- [ ] My own home folder is owner only.
- [ ] The contractor is a standard user with key based access.
- [ ] They use their own account and keys.
- [ ] Network reach is limited to one machine and port.
- [ ] I tested Permission denied on my files.

## Common mistakes

- Sharing a team token across all contractors.
- Giving admin rights because it is faster.
- Forgetting to lock the owner's home before adding users.
- Opening the whole private network to one person.
- Never testing the lock from the contractor's side.
- Checking access once and never again after a reboot.
""",
                },
                {
                    "title": 'Paying contractors on a clear path',
                    "duration": '12 min',
                    "body_md": """Contractors who are paid late or confusingly leave. Contractors who are paid through your personal inbox create a mess. This lesson sets a payment path that scales.

## One inbox, one path

Varritech sends every team and contractor invoice to a single accounts payable inbox, set up in the bank's AP tool, which processes payment. It is not the founder's personal or work mailbox. The rule has a history: an onboarding note once told a contractor to send invoices to the founder's address, and the founder corrected it. A search of old email had only shown older invoices sent to the founder, and that was wrongly taken as the answer.

The lesson is general. The place your history lives is not the place the rule lives. Write the rule down once and put it in every template.

## The invoice you ask for

A contractor invoice that is easy to pay holds:

| Field | Why |
|---|---|
| Contractor name and entity | Matches the agreement |
| Invoice number | Prevents duplicates |
| Period and hours | Ties to the cap |
| Rate and currency | Matches the agreement |
| Total | One number |
| Payment details | Where to send funds |

Ask for a monthly invoice. Pay within the agreed window, 15 days in Varritech's agreements.

## Steps

1. Pick the AP inbox and test it with a small real invoice.
2. Put the address in the onboarding note, the agreement and the invoice template.
3. Send each contractor a template with the fields above.
4. Receive the invoice, check hours against the cap and the work delivered.
5. Pay inside the window. Late payment loses good people.
6. Record the payment in the ledger under cost of delivery, not general expenses.
7. Keep owner draws separate. The founder paid personally is not a contractor cost.

## A note on invoice templates

When you hand a contractor a spreadsheet template, check the file. In one case the draft script labelled an XLSX file with the wrong type when it attached it. A template that opens badly is a small embarrassment that costs trust.

## Worked example

A new customer success contractor needed an invoice template. The first draft pointed to the wrong inbox, still left the bill to entity open and the commission percentage open. The right version named the AP inbox, named which entity is billed and showed the commission line only once the percentage was agreed.

## Why enterprise delivery depends on it

A client with a long engagement needs the same people month after month. Reliable pay is how you keep them. It is also how you can pass a vendor review, because you can show who was paid, when and under what agreement.

## Checklist

- [ ] One AP inbox, written in every template.
- [ ] Contractors know the invoice fields.
- [ ] I check hours against the cap.
- [ ] I pay inside the agreed window.
- [ ] Payments land in cost of delivery.
- [ ] Owner draws are on their own line.

## Common mistakes

- Telling contractors to invoice a personal mailbox.
- Paying from memory with no invoice on file.
- Mixing owner draws with contractor cost.
- Leaving the billed entity unspecified.
- Paying late and apologizing instead of fixing the process.
""",
                    "quiz": {
                        "title": 'Knowledge Check',
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": 'Why does a contractor agreement need a weekly hours cap?',
                                "options": ['It keeps cost from running away even with a trusted person', 'It lowers the hourly rate', 'It replaces the invoice', 'It is required by Delaware law'],
                                "correct_index": 0,
                                "explanation": "Varritech's agreements set a weekly maximum so spend stays predictable.",
                            },
                            {
                                "prompt": "You lock the owner's home folder before adding a contractor user. Why?",
                                "options": ['It speeds up the machine', "New users join a shared group that may read the owner's files and secrets", 'It is required by the signing tool', 'It makes backups smaller'],
                                "correct_index": 1,
                                "explanation": 'On macOS new users join a shared group, and a group readable home exposes configuration. Lock first, then verify Permission denied.',
                            },
                            {
                                "prompt": "Where do Varritech's contractor invoices go?",
                                "options": ["The founder's inbox", 'The shared support mailbox', 'The accounts payable inbox that processes payment', 'The client'],
                                "correct_index": 2,
                                "explanation": "All team invoices go to the bank's AP inbox, never a personal mailbox.",
                            },
                            {
                                "prompt": 'A contractor agreement still has a blank commission percentage. What is the problem?',
                                "options": ['It voids the non solicit', 'Nothing, it can be filled in later', 'The contract becomes employment', 'A clause with no number cannot be enforced, and the signing tool may have no field to capture it'],
                                "correct_index": 3,
                                "explanation": 'Blanks mean undecided terms. Check the tool can capture every term before sending.',
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": 'Module 2: Hours Banks',
            "lessons": [
                {
                    "title": 'Design the bank and its rules',
                    "duration": '13 min',
                    "body_md": """An enterprise client wants a predictable monthly cost and a team that is always available. You want your hours protected from endless requests. An hours bank serves both, if the rules are plain.

## What an hours bank is

An hours bank is a fixed number of hours of support included in a monthly fee. The client sees how many hours are used and how many remain. It turns "can you just do this" into a visible trade.

## The rule that matters most

Varritech's rule for its support plans is a flat monthly bank of hours, for example 40, with no rollover. Unused hours do not carry over. That protects you from a client banking months of hours and then asking for a whole project in one week. It also keeps the price per hour honest.

A public price point shows the math: a Growth tier of $2,590 a month for 40 hours is $64.75 an hour at full use. The bank also bills only work in delivered statuses. A ticket that is not delivered does not consume billable hours.

## Steps to set up a bank

1. Choose the monthly hours and the monthly price. Divide to get the effective hourly rate.
2. Write "no rollover" in the agreement, in plain words.
3. Set the overage rate for hours past the bank. Write it down.
4. Define which statuses count as billable. Delivered only, for example.
5. Pick the start date of the bank and record it. Work before that date is not in the bank.
6. Give the client a view of the bank: hours included, used and remaining.
7. Add a way to pay for extra hours at any time, and to apply hours to other work.

## What the client dashboard holds

| Item | Purpose |
|---|---|
| Plan card | Monthly hours and fee |
| Bank balance | Used and remaining hours |
| Pay any amount link | Top up when the bank runs out |
| Apply hours menu | Put hours toward a proposal or a redesign |

Varritech builds this view as a shared client dashboard with a plan card, a bank and a payment link that lets the client pay any amount from a minimum.

## Worked example

Illustrative example: a bank of 40 hours for $2,590 with an overage rate of $50 an hour. If the agreement prints one overage rate and you quietly charge another, you have a quiet source of disputes. Write the rate the client truly pays, or amend the document.

Start the bank on a chosen date, not on the first day of the contract. That keeps old work from showing as back overage on day one.

## Checklist

- [ ] Monthly hours, fee and effective rate are written.
- [ ] No rollover is stated plainly.
- [ ] Overage rate matches what the client actually pays.
- [ ] Billable statuses are defined.
- [ ] The bank has a start date.
- [ ] The client can see the balance and top up.

## Common mistakes

- Rolling hours over and creating a liability.
- Printing one overage rate and charging another.
- Billing tickets that are not delivered.
- Starting the bank so far back that it shows old overage.
- Giving the client no view and expecting trust.
""",
                },
                {
                    "title": 'Catch drift and handle overage',
                    "duration": '13 min',
                    "body_md": """Hours banks fail quietly. The work runs past the hours, nobody bills the overage, and a year later the effective rate has collapsed. This lesson shows how to catch it, and what to do when you already missed it.

## What drift looks like

Take an illustrative support plan: $2,590 for a bank of 40 hours. Suppose the team works 80 hours in a month and nobody bills the overage. Repeat that for a year and the effective rate has collapsed.

Divide the fee by hours worked. At 40 hours the effective rate is $64.75. At 80 hours it is about $32.38. At 120 hours it is about $21.58. The same fee buys a very different margin.

| Hours worked (example) | Effective rate on $2,590 |
|---|---|
| 40 | $64.75 |
| 60 | $43.17 |
| 80 | $32.38 |
| 120 | $21.58 |

## Steps to monitor a bank

1. At month end, total delivered hours per client from the board, not from memory.
2. Compare to the bank. Mark any client over 100% of the bank.
3. Compute the effective hourly rate for the month.
4. Decide per overage month: bill, absorb on purpose, or reset scope. Write down the decision.
5. If you bill, use the agreed overage rate and send an itemized invoice.
6. If you absorb, say so to the client in one line so it counts as goodwill, not as a precedent.
7. Review client by client every month, not once a year.

## The honest fix

If you find missed overage, do not spring months of back billing on the client. Start the bank on a clean date, and let the owner decide whether to surface the past. Overage you do bill uses the agreed rate. For example, 4 hours at a $50 overage rate is $200.

A related rule applies when you find an unbilled gap: flag the missed months to the owner. Do not back bill them on your own.

## Applying hours to other work

Letting a client apply banked or paid hours to a proposal, a redesign or another service turns overage into a sale. A client who regularly needs more hours is telling you the plan is the wrong size. Offer a larger plan or a project, using the hours already paid as credit.

## Worked example

If a client's bank is used up by the 20th, the dashboard shows it. The client taps the pay any amount link and tops up, or applies hours to a redesign proposal. You never have to write the awkward email, because the page asked for you.

## Checklist

- [ ] I total delivered hours monthly from the board.
- [ ] I compute the effective rate per client.
- [ ] Each overage month has a written decision.
- [ ] Overage invoices are itemized at the agreed rate.
- [ ] Missed months are flagged to the owner first.
- [ ] Heavy users are offered a bigger plan.

## Common mistakes

- Never totalling hours until the renewal.
- Absorbing overage with no word to the client.
- Back billing months without the owner's decision.
- Using estimates instead of delivered work.
- Treating a repeat overage client as a problem and not a sale.
""",
                    "quiz": {
                        "title": 'Knowledge Check',
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": "What does 'no rollover' protect you from?",
                                "options": ['A client banking months of hours and demanding a whole project in one week', 'Currency swings', 'Contractor churn', 'Late payment'],
                                "correct_index": 0,
                                "explanation": 'Unused hours expire each month so the bank cannot become a large liability.',
                            },
                            {
                                "prompt": 'A client pays $2,590 for a bank of 40 hours and you work 80 hours. About what is the effective hourly rate?',
                                "options": ['$50.00', '$32.38', '$17.56', '$64.75'],
                                "correct_index": 1,
                                "explanation": '$2,590 divided by 80 hours is about $32.38 an hour.',
                            },
                            {
                                "prompt": 'The agreement prints one overage rate but the client actually pays another. What should you do?',
                                "options": ['Nothing', 'Charge the higher rate later', 'Write the rate the client truly pays or amend the document', 'Hide the rate'],
                                "correct_index": 2,
                                "explanation": 'A mismatch between the paper and practice is a quiet source of disputes.',
                            },
                            {
                                "prompt": 'You discover months of unbilled overage. Who decides what happens next?',
                                "options": ['The bank', 'The newest team member', 'The client', 'The owner, who decides whether to surface or bill the past'],
                                "correct_index": 3,
                                "explanation": 'Flag missed months to the owner. Do not back bill on your own.',
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": 'Module 3: Margins',
            "lessons": [
                {
                    "title": 'Cost of delivery and gross margin',
                    "duration": '13 min',
                    "body_md": """Revenue is not the number that tells you whether the agency is healthy. Margin is. This lesson shows how to separate the costs of delivering work from the costs of running the company, so you can see a gross margin that means something.

## Two kinds of cost

| Type | What it holds | Example |
|---|---|---|
| Cost of delivery | Costs that exist because a client work exists | Contractors, partner revenue share, freelance marketplaces |
| Operating costs | Costs of running the company | Ads, software, cloud, sales tools, professional fees |

Cost of delivery moves with work. If you win a client you add it. Operating costs are mostly fixed month to month. Mixing the two hides which one is the problem.

## An illustrative example

Example agency: revenue $100K, cost of delivery $35K, operating costs $55K. Gross margin is ($100K minus $35K) divided by $100K, or 65%. Net income is $10K, a 10% net margin. These are round teaching numbers, not any real company's results.

Two things follow. A healthy gross margin can still leave a thin net margin if operating costs creep. And a single large line in cost of delivery, such as a partner revenue share on one big project, can swing a month into a loss.

## Steps

1. List every payment out for the period.
2. Tag each as cost of delivery or operating. Contractors and revenue share go in the first.
3. Sum revenue from the payment processor, not from invoices sent.
4. Gross margin is revenue minus cost of delivery, divided by revenue.
5. Check the margin by client where you can, using contractor hours per account.
6. Look at the largest single cost lines. Ask whether each is variable or should be fixed.
7. Repeat monthly and look at the trend, not one month.

## Owner draws are not costs

Keep owner draws separate from business expenses. Money the owner takes out is equity, not a cost of delivery or an operating cost. Decide the policy for anything personal paid on a company account, write it in the notes and apply it consistently. If a lender reads your statements, the same books can tell very different stories depending on where those lines sit.

## Worked example

You have a client paying $5,000 a month. Two contractors spend 30 and 20 hours on that account. Add their cost at their agreed rates, plus any revenue share owed to a partner who introduced the client. Subtract from $5,000. The result is the account's contribution. If it is thin, the fix is price, scope or hours, not more clients.

## Checklist

- [ ] I split cost of delivery from operating cost.
- [ ] Revenue comes from cash received.
- [ ] I computed gross margin for the period.
- [ ] I flagged any single line that swings a month.
- [ ] Owner draws sit on their own line, with a note.

## Common mistakes

- Putting contractors in general expenses and hiding the margin.
- Counting invoices sent as revenue.
- Ignoring a partner revenue share until it hits one big month.
- Leaving owner draws in operating cost, then reporting a loss.
- Looking at one month and ignoring the trend.
""",
                },
                {
                    "title": 'Price per hour and pricing rules',
                    "duration": '12 min',
                    "body_md": """You can only protect margin if you know what an hour costs and what the client pays per hour. This lesson turns the bank and the cost of delivery into pricing rules for enterprise work.

## The three numbers

| Number | How to find it |
|---|---|
| Cost per delivered hour | Contractor rate plus overhead share |
| Price per delivered hour | Fee divided by hours worked |
| Contribution per client | Fee minus cost of delivery |

When price per hour falls below cost per hour, the client loses you money. The support bank in the last module shows how: the same $2,590 fee at 40 hours is $64.75 an hour, and at 120 hours it is about $21.58.

## Pricing rules

1. Price on outcome and scope where you can, not raw hours. Hours are your cost, not the client's value.
2. When you do sell hours, sell a bank with a cap and a no rollover rule.
3. Set the overage rate above your blended cost, and write it in the agreement.
4. Quote enterprise work with a minimum and a term. For example, a 70 hour estimate with a monthly minimum and a one year term.
5. Put the cost of the senior person's time in. A founder as technical lead is the most expensive hour in the company.
6. Never absorb scope silently. If scope grows, say so and reprice.

## Steps to check a price

1. Estimate hours by role: delivery, management, review.
2. Multiply by cost per hour for each role.
3. Add revenue share or referral fees.
4. Add a buffer for rework.
5. Compare to the fee. The gap is your contribution.
6. Ask whether the fee is also right for the client's value, since you may be underpricing.
7. Record the estimate so you can compare to actuals later.

## Worked example

Take a 70 hour project estimate with a monthly minimum and a one year term. If the work in month one runs 90 hours, your price per hour is lower than planned. The agreement then does its job: the minimum protects the floor and the term spreads setup cost across the year.

Without the minimum and the term, you would carry the overrun alone.

## Honest rate cards

Keep a current rate and a "honored" earlier rate for clients who joined under older pricing. Keep a written list of which client has which rate. When rates drift apart, you cannot tell which clients are profitable.

## Checklist

- [ ] I know my cost per delivered hour by role.
- [ ] Every engagement shows fee, hours and contribution.
- [ ] The overage rate is above blended cost.
- [ ] Enterprise quotes carry a minimum and a term.
- [ ] I list each client's honored rate.
- [ ] I compare estimates to actuals every quarter.

## Common mistakes

- Pricing from what competitors charge instead of from cost.
- Quoting with no minimum and no term.
- Forgetting the founder's hours.
- Letting honored rates multiply with no list.
- Never comparing estimate to actual.
""",
                },
                {
                    "title": 'The monthly margin review',
                    "duration": '12 min',
                    "body_md": """A margin number is only useful if the books behind it are right. Most agencies have no bookkeeping software in the early years. They have a bank and a payment processor. That is enough, if you build the statements carefully. This lesson covers what to look for in the margin review.

## A monthly margin review

Hold it on a fixed day. It takes under an hour once the pull is automated.

| Question | Where the answer comes from |
|---|---|
| What came in? | Payment processor transactions on the date created |
| What was refunded? | Refunds as a separate line |
| What did processing cost? | Fees, net of any credit adjustments |
| What did delivery cost? | Contractors, revenue share, freelance marketplaces |
| What did operating cost? | Vendor categories, then bank category as a fallback |
| What did the owner take? | Draws, on their own line |

## Steps

1. Pull the period from the bank and the processor.
2. Remove internal transfers so nothing is counted twice. A card bill paid from checking appears on both accounts.
3. Remove failed transactions, keep pending ones and note them.
4. Tag costs with vendor patterns first, then the bank's own category.
5. Print the vendors that matched nothing. A new recurring vendor should never hide in "Other."
6. Compute gross margin and operating margin.
7. Compare with the prior three months and ask why each large line moved.

## Where margin leaks

- Revenue share to a partner that grows faster than revenue.
- Contractor hours not matched to billed hours.
- Ad spend with no pipeline behind it (see the advertising course).
- Software that stacked up across tools.
- Refunds and disputes.

Example: a month shows a loss, and most of it traces to one revenue share line. Without a monthly review that would show up as a surprise at year end.

## Worked example

Suppose your review shows gross margin down eight points in a month. Contractor cost is flat, and revenue is flat. The difference is a partner share that jumped. You check the agreement. The share is owed on a one time project that closed. It is a one off, not a trend. You note it, and you do not change pricing.

Without the review you might have raised prices or cut a contractor. The review prevents the wrong fix.

## Checklist

- [ ] The review has a fixed day.
- [ ] Internal transfers are removed.
- [ ] Unmatched vendors are printed and tagged.
- [ ] I compare to three prior months.
- [ ] Each large move has a one line reason.
- [ ] Decisions are written down.

## Common mistakes

- Counting a card payment as spend twice.
- Leaving a growing vendor in "Other."
- Fixing a one off with a permanent price change.
- Skipping the review in a busy month.
- Reviewing margin only at year end.
""",
                    "quiz": {
                        "title": 'Knowledge Check',
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": 'Which costs belong in cost of delivery?',
                                "options": ['Contractors and partner revenue share', 'Owner draws', 'Bank fees', 'Ads and cloud hosting'],
                                "correct_index": 0,
                                "explanation": 'Cost of delivery moves with client work. Contractors, revenue share and freelance marketplaces belong there.',
                            },
                            {
                                "prompt": 'An example agency has revenue of $100K and cost of delivery of $35K. What is its gross margin?',
                                "options": ['50%', '65%', '90%', '35%'],
                                "correct_index": 1,
                                "explanation": '($100K minus $35K) divided by $100K is 65%.',
                            },
                            {
                                "prompt": 'Why remove internal transfers like a card bill paid from checking?',
                                "options": ['They are tax deductible', 'They are always refunds', 'They appear on both accounts and double count the spend', 'They are fees'],
                                "correct_index": 2,
                                "explanation": 'A payment between your own accounts is not an expense. Counting it twice doubles the total.',
                            },
                            {
                                "prompt": 'Margin dropped eight points. Contractor cost and revenue are flat, and a one time partner share jumped. What is the right response?',
                                "options": ['Ignore it forever', 'Raise prices at once', 'Cut a contractor', 'Note it as a one off after checking the agreement'],
                                "correct_index": 3,
                                "explanation": 'A review shows the cause so you do not make a permanent change for a one time item.',
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": 'Module 4: Cash Basis Finance',
            "lessons": [
                {
                    "title": 'Statements from a bank and a processor',
                    "duration": '13 min',
                    "body_md": """A lender, an investor or an enterprise procurement team may ask for financial statements. Most small agencies have no accounting software. They have a bank and a payment processor. Cash basis statements built from those two sources are accurate and defensible, as long as you state the basis.

## Cash basis in one line

You record revenue when money lands and expense when money leaves. It is simple, and it ties to your real balances.

## What the workbook holds

Varritech builds one spreadsheet with an income statement, a month end balance sheet and a cash flow statement. It adds a ledger, the processor transactions and a notes sheet that explains the basis. Each month ties to the live balances. The balance check row and the cash flow check row must equal zero every month.

| Sheet | Purpose |
|---|---|
| Income statement | Rolling monthly revenue, cost of delivery, operating cost |
| Balance sheet | Cash, payouts in transit, card payable, equity |
| Cash flow | Indirect method from net income |
| Notes and basis | Plain statement of method and gaps |
| Ledger | Every bank line, tagged |
| Processor transactions | The source of revenue |

## Steps

1. Pull every bank account, including the card account, in short date windows. Deduplicate by transaction id, because windows overlap at month boundaries.
2. Pull processor balance transactions for the whole period.
3. Revenue is processor charges and payments on the created date. Refunds are a separate line.
4. Processing fees are fees minus any credit adjustments the processor gave you.
5. Tag cost of delivery and operating cost.
6. Build the balance sheet. Assets are checking, processor balance and payouts in transit.
7. Add the payout in transit line. Without it, month ends that fall mid payout will not tie.
8. Write values, not formulas, if the receiving system reads cached values.
9. Check that both check rows are zero.

## Say what you do not have

If a lender asks for two years and your accounts are only 15 months old, the notes should say so plainly. Never pad. State the period you actually have.

## Worked example

On the first run, the processor showed a payout that left the processor in one month and landed at the bank the next. The balance sheet did not tie until the payout in transit line was added: cumulative processor payouts minus cumulative bank receipts from the processor. Once added, every month tied to the cent.

## Checklist

- [ ] Every account is pulled and deduplicated.
- [ ] Revenue is dated by the processor created date.
- [ ] Refunds and fees are separate lines.
- [ ] Payouts in transit are included.
- [ ] Both check rows are zero every month.
- [ ] The notes sheet states the basis and the gaps.

## Common mistakes

- Using invoice dates instead of cash dates.
- Forgetting payouts in transit and wondering why it does not tie.
- Writing formulas that a parser cannot read.
- Claiming 24 months when you have 15.
- Leaving out the notes sheet.
""",
                },
                {
                    "title": 'Data traps and how to handle them',
                    "duration": '12 min',
                    "body_md": """The best cash basis work fails on small data problems. This lesson is a field guide to the ones that cost the most time, and how to handle each.

## Problems and fixes

| Problem | What you see | Fix |
|---|---|---|
| Internal transfers | Totals look double | Remove the card bill payment markers |
| Marker changes | A payment marker name changes mid year | Check totals when a new marker appears |
| Overlapping windows | Duplicates at month ends | Deduplicate by transaction id |
| Failed transactions | Spend that never happened | Drop failed rows, keep pending and note them |
| Bad category codes | A retail shop coded as software | Accept, note if material |
| Control characters | The spreadsheet write fails | Strip illegal characters from descriptions |
| A second processor account | Small income in another name | Book as other income and note it |

One real trap: the bank once changed the text marker on card bill payments mid year. A large payment would have doubled spend if the filter had not been updated.

## Steps for a reliable run

1. Cache the merged pull to a file, so follow up questions do not hit the bank again.
2. Strip internal transfers and company to company moves.
3. Categorize by vendor patterns in priority order. The first match wins, so check ads before a general search engine pattern that would also catch ads.
4. Put owner draws on their own line. Do not let them hide in "Other."
5. Print everything unmatched.
6. Run the checks.
7. Write the notes.

## Tools you can lean on

Use a plain command line tool to call the bank and processor interfaces rather than a script library that fails on your machine's certificates. Keep the secret keys out of the output.

## Worked example

You ask "how much did we spend on cloud last quarter?" With the pull cached and the categories set, you answer in a minute: total, by vendor, and what moved. Without them, you rebuild from scratch each time and get a different answer.

## The owner draw rule

Owner contributions are equity. Owner draws are equity. A transfer to the founder's personal name is a draw, not a contractor payment. Keep that line clean, because a lender will look for it.

## Checklist

- [ ] The pull is cached and deduplicated.
- [ ] Internal transfer markers are current.
- [ ] Categories run in priority order.
- [ ] Owner draws have their own line.
- [ ] Unmatched vendors are reviewed every run.
- [ ] Failed and pending rows are handled and noted.

## Common mistakes

- Trusting last quarter's filter after a marker changed.
- Letting a general pattern catch ads spend.
- Booking an owner draw as a contractor.
- Not printing unmatched vendors.
- Re pulling the bank for every question.
""",
                },
                {
                    "title": 'The monthly close and the procurement pack',
                    "duration": '12 min',
                    "body_md": """You now have the statements. This lesson turns them into a monthly rhythm the owner can run in an hour, and a short answer for the enterprise client who asks for proof of stability.

## The monthly close

| Step | Output |
|---|---|
| Pull and tie | Both check rows at zero |
| Review margin | Gross margin and trend |
| Review cash | Cash, payouts in transit, card payable |
| Review receivables | Open invoices past due |
| Decide | Three written actions |

## Steps

1. Run the pull on the same day each month.
2. Confirm the balances tie to the live bank and processor balances.
3. Read the income statement against the prior three months.
4. Read cash and card payable. A card payable growing faster than cash is a warning.
5. List open invoices past due and hand them to the collections process (next module).
6. Write three actions: one on price, one on cost, one on collections.
7. File the workbook with its notes in a fixed folder.

## Answering an enterprise procurement request

Large clients and lenders ask for financials. Prepare a short pack:

- The three statements for the period you have, with the notes sheet.
- A plain note of the basis: cash, from bank and processor records.
- A short line on any gap, such as the months that exist.
- No invented comparatives.

Honesty carries more weight than polish. A buyer who sees that you state your basis and gaps will trust the rest of your numbers.

## What the numbers teach

Reading the statements monthly shows trends a bank balance hides, such as a stretch of profitable months followed by losses. It also shows how presentation changes the story: where you put owner draws moves net income while the bank balance stays the same. Both lessons come from reading the statements, not from guessing.

## Worked example

On the 3rd of each month you run the pull, tie it, and read the margin. You see card payable up and cash flat. You trace the rise to ad spend. You check pipeline results for those ads, as in the advertising course, and cut the weakest source. That is a decision driven by the close, not a reaction to a bad week.

## Checklist

- [ ] The close runs on a fixed day.
- [ ] Balances tie to live accounts.
- [ ] I read three months of trend.
- [ ] Past due invoices go to the collections list.
- [ ] I wrote three actions.
- [ ] A procurement pack is ready to send.

## Common mistakes

- Closing only when a lender asks.
- Reading one month in isolation.
- Hiding gaps in the period.
- Skipping the three written actions.
- Sending statements with no basis note.
""",
                    "quiz": {
                        "title": 'Knowledge Check',
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": 'Which entry is needed so month ends tie when a payout is in flight?',
                                "options": ['Payouts in transit', 'Refunds', 'Failed transactions', 'Owner draws'],
                                "correct_index": 0,
                                "explanation": 'Cumulative processor payouts minus cumulative bank receipts from the processor is the missing balance sheet line.',
                            },
                            {
                                "prompt": 'A lender asks for two years of statements and you have 15 months. What do you do?',
                                "options": ['Refuse to share', 'Provide 15 months and state that clearly in the notes', "Use last year's numbers", 'Estimate the other nine'],
                                "correct_index": 1,
                                "explanation": 'Never pad. State the period that exists.',
                            },
                            {
                                "prompt": 'Why drop failed transactions but keep and note pending ones?',
                                "options": ['Pending ones are always refunds', 'Failed ones are tax deductible', 'Failed transactions never moved money, pending ones may still land', 'It is a bank rule'],
                                "correct_index": 2,
                                "explanation": 'Failed rows are spend that never happened. Pending rows are real but small, so note them.',
                            },
                            {
                                "prompt": "A transfer goes to the founder's personal name. How is it booked?",
                                "options": ['Cost of delivery', 'Contractor cost', 'Operating cost', 'Owner draw in equity'],
                                "correct_index": 3,
                                "explanation": 'Owner draws are equity and sit on their own line.',
                            },
                        ],
                    },
                },
            ],
        },
        {
            "title": 'Module 5: Billing and Collections',
            "lessons": [
                {
                    "title": 'Retainer billing that runs itself',
                    "duration": '13 min',
                    "body_md": """A retainer is only as good as its collection. Enterprise clients pay on their own schedule, and a loose process leaves money waiting for months. This lesson sets up retainer billing that runs with little effort.

## The structure

Varritech bills a monthly retainer as a subscription that sends invoices, not as an automatic card pull. The client gets an invoice with a due date and pays by card or bank transfer. Reminders go out on a fixed schedule. This keeps the relationship out of the founder's inbox.

## Steps

1. Find or create the client's single customer record in the payment processor. One customer per client. Reuse the existing one.
2. Check old subscriptions and schedules are cancelled or completed.
3. Create a product and a recurring monthly price.
4. Create the subscription as send invoice, with a due window, for example seven days, and card and bank transfer allowed.
5. Set the subscription to save the payment method on its first payment.
6. The first invoice starts as a draft and finalizes automatically in about an hour. Finalize and send it yourself to send it now.
7. Add the subscription to the shared reminder job. It re sends open invoices before and after the due date on a fixed ladder.
8. Send a cover email with the pay link, the PDF, what the plan covers and the date it bills.

## The reminder ladder

| Timing | Action |
|---|---|
| 3 days before due | Reminder |
| 1 day before | Reminder |
| Due date | Reminder |
| 2, 5, 9 days after | Reminder |
| 14, 21, 30 days after | Reminder |

These reminders come from the payment processor, not the founder's mailbox. Varritech's rule is that nothing automated sends from the founder's main mailbox.

## Worked example

Take a client on a monthly growth retainer. The subscription goes live as a send invoice subscription. The first invoice was finalized and sent with a pay link and a due date a week out. A shared launchd job re sends reminders and a client was added by appending the subscription id to a list, with no new job.

A gotcha: the invoice PDF shows only the product name, and the subscription description does not render. So the services included go in the cover email.

## Before you bill

Check for months already owed but never invoiced. In one case support had run for a month and was never billed. The right move is to flag the gap to the owner and let them decide. Do not back bill on your own.

## Checklist

- [ ] One customer record per client.
- [ ] The subscription sends invoices with a due window.
- [ ] The payment method is saved on first payment.
- [ ] The subscription is in the reminder job.
- [ ] The cover email lists the services.
- [ ] I checked for unbilled past months.

## Common mistakes

- Creating a second customer for the same client.
- Letting the first invoice sit as a draft.
- Listing services only in the subscription description.
- Sending reminders from a personal mailbox.
- Billing a new plan without checking old gaps.
""",
                },
                {
                    "title": 'Saved payment methods, chasing and gating',
                    "duration": '14 min',
                    "body_md": """Collections is where relationships and cash meet. A few firm, polite rules protect both. This lesson covers saving the payment method, chasing overdue invoices, and gating deliverables when a client does not pay.

## Save the payment method on every charge

This is Varritech's most important billing rule. Every charge must leave a reusable payment method on the client's single customer record. The cost of missing it is real: if a client pays by bank transfer with nothing saved, the next plan cannot be charged on file.

| How you charge | What to set |
|---|---|
| Subscription | Save the default payment method on subscription |
| One off payment | Set up for future off session use |
| Checkout session | Attach the customer and set future use |
| Payment link | Set future use and create the customer |

After payment, check the customer's payment methods and the default. If nothing is saved, fix it before you say it is done.

## Charging what is on file

Do not assume a saved card is yours to use. Pick the method from the last succeeded charge, since the same card can be saved twice with one copy declining. A card saved from an unrelated one off purchase is not consent for a retainer, and using it risks a dispute. Keep sending invoices unless the client agrees, and charge only on the owner's go.

## Chasing an overdue invoice

1. Confirm the invoice is truly unpaid and past due.
2. Send the hosted invoice link. A failed automatic invoice cannot be re sent by the usual command, so send the link yourself.
3. The chase comes from a contracts or billing identity, not the founder. Varritech sends overdue notices as its contracts team, signed that way, with a phone number.
4. Keep the message short: the amount, the due date, the link.
5. Escalate on the reminder ladder, not by tone.

## Gating deliverables

If an invoice stays unpaid, you can replace the client's hosted deliverables with a notice that links to the invoice. Page through all of the client's projects before you start, because your own notes may list fewer than actually exist.

Steps in short: find the open invoice, record each current deployment so you can restore it, deploy the notice with a catch all rewrite, verify by request that deep links and downloads show the notice, and restore the moment payment clears.

Do not gate pages on a client's own domain, and do not gate a shared app that serves other clients.

## Contracts

Varritech's agreements carry a paid confirmation line under the payment clause: "I confirm that I paid at the link above," one per amount due on signature.

## Worked example

A client on a monthly support plan pays late. The reminder ladder runs. At day 14 the contracts team sends the hosted link. At day 30 you review with the owner. If the owner approves a gate, you gate and record restore commands first.

## Checklist

- [ ] Every charge saves a payment method.
- [ ] I verified the saved method after payment.
- [ ] I only charge a saved card with agreement.
- [ ] Chases come from the contracts identity.
- [ ] Gating has a recorded restore step.
- [ ] The agreement has a paid confirmation line.

## Common mistakes

- Taking a payment with nothing saved.
- Charging a card saved for a different purpose.
- Chasing from the founder's personal address.
- Gating a shared app that serves other clients.
- Forgetting to restore after payment.
""",
                    "quiz": {
                        "title": 'Knowledge Check',
                        "pass_pct": 70,
                        "questions": [
                            {
                                "prompt": 'A client pays by bank transfer and nothing is saved for later. What went wrong?',
                                "options": ['The charge did not set up the payment method for future use', 'Bank transfers cannot be saved', 'The customer record was duplicated on purpose', 'The invoice was too large'],
                                "correct_index": 0,
                                "explanation": "Every charge should be set up to save a reusable method on the client's single customer record.",
                            },
                            {
                                "prompt": 'Which saved payment method do you pick when charging on file with consent?',
                                "options": ['The oldest card', 'The method from the last succeeded charge', 'Any card on any record', 'The default method no matter what'],
                                "correct_index": 1,
                                "explanation": 'The same card can be saved twice and one copy may decline. Use the last succeeded method.',
                            },
                            {
                                "prompt": 'An overdue chase should come from which sender?',
                                "options": ["The founder's personal mailbox", 'No sender', 'The contracts team identity', "The client's own address"],
                                "correct_index": 2,
                                "explanation": "Varritech sends overdue notices as its contracts team. Nothing automated comes from the founder's mailbox.",
                            },
                            {
                                "prompt": "Before gating a client's deliverables, what do you record?",
                                "options": ['Nothing, restoring is easy', 'Their phone number', 'The invoice colour', 'The current deployment of each project so you can restore it'],
                                "correct_index": 3,
                                "explanation": 'Record each pre gate deployment before you deploy the notice. Then restore in one command once paid.',
                            },
                        ],
                    },
                },
            ],
        },
    ],
}
