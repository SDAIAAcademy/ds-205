---
course: "Designing and Reading Experiments"
code: "DS-205"
version: "2027.6.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-205/"
---

# Designing and Reading Experiments

Design a randomised experiment a public office can act on, size it, check it and read its result without fooling yourself

Participants design randomised experiments for a fictional municipal permits office and read the results without fooling themselves. They turn a decision question into a pre-registration with a hypothesis, primary and guardrail metrics, a stop rule and a unit of randomisation, compute sample size by formula and by simulation, analyse a synthetic experiment log, check that randomisation worked, and measure how peeking, a mismatched unit and the choice of extreme units inflate false wins. Variance reduction and sequential tests are left to DS-302.

- **Audience:** Practitioners. Graduates and early-career analysts who have completed the FN courses or passed the placement test, and analysts moving into data science.
- **Prerequisites:** DS-201 Statistical Inference by Simulation; Computes a proportion, a difference in means and a confidence interval; Writes a simulation loop in Python or R; Pre-work: about two hours on proportions, intervals and simulation, in the pre-work notebook of the labs folder (its name starts with P0), before the supervised entry quiz; Setup: a laptop with uv, or Google Colab. Nothing calls or downloads a model. Run 00_setup_check before Day 1; see labs/README.md.
- **Case study:** A municipal permits office: The case organisation is a municipal permits office in a fictional city (مكتب للتصاريح البلدية في مدينة خيالية) that issues resident parking, market stall, outdoor seating and building works permits. Its director wants three changes tested before they are adopted: a reminder message for renewals, a redesigned online form and a new way of serving visitors at the counters of 24 branches. All data are synthetic and generated with a fixed seed: 26 weeks of notice traffic with a weekly cycle and a month-end peak, a reminder test on 60,000 notices over 28 days whose platform export has a planted fault, a form test logged page view by page view, and four baseline weeks of counter visits in branches of which three pairs share staff. Participants work as the office's junior analyst; holders, applicants and visitors appear only as pseudonymised keys and every result is reported in aggregate.

## Outcomes

- LO1 (Awareness): Distinguish a randomised experiment, a quasi-experiment and an observational comparison, and explain the causal claim each supports, given six study descriptions from public services
- LO2 (Applied): Draft a pre-registration stating the decision, hypothesis, unit of randomisation, primary and guardrail metrics, stop rule and analysis plan, given the office's question about renewal reminders
- LO3 (Applied): Compute the sample size and run time needed to detect a minimum effect of interest and check it by simulation, given baseline renewal rates, daily traffic and the office's minimum effect
- LO4 (Applied): Analyse a completed two-arm experiment as assigned (intention to treat), with a difference in proportions, a confidence interval and checks for missing units and differential dropout, given a synthetic log of 60,000 renewal notices
- LO5 (Applied): Measure by simulation the false wins produced by peeking, by analysis at the wrong unit and by choosing extreme units (regression to the mean), given simulated tests with no true effect
- LO6 (Performance): Review a reported experiment and decide whether it supports the decision it claims to support, given write-ups with seeded flaws, one in class and one in the capstone

## Day 1: Design

A question becomes a design: what to compare, what to measure, whom to randomise, written down before any data exist

#### [day1#title] Design

*SDAIA Academy · Designing and Reading Experiments*

Day 1: A question becomes a design: what to compare, what to measure, whom to randomise, written down before any data exist

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-205

#### [day1#agenda] Design

*Today*

- **Session 1 · Which claims need an experiment**: What a randomised experiment, a quasi-experiment and an observational comparison can each claim, and why
- **Session 2 · Decision, hypothesis and metrics**: From the director's question to a decision, a hypothesis, one primary metric, guardrails and a stop rule
- **Session 3 · Choosing the unit of randomisation**: The unit that is randomised, the unit that is analysed, and what happens when units affect each other
- **Session 4 · Pre-registration**: What a pre-registration fixes before the data exist, how personal data are handled, and how a reviewer reads it

#### [day1#course-map] The course at a glance

*Designing and Reading Experiments*

### Session 1: Which claims need an experiment

#### [day1#s1] Which claims need an experiment

*Session 1*

- Explain what random assignment removes from a comparison
- Classify a study as a randomised experiment, a quasi-experiment or an observational comparison
- State the causal claim a study supports and the assumption it rests on

Course map: Day 1 of 3, session 1 of 4

#### [day1#course-assumes] Five ideas this course takes as known

*A refresher*

- A gap between two percentages is counted in percentage points, or points, not in per cent of the first.
- A seed fixes where a random generator starts, so a simulation repeats exactly.
- The typical miss of an estimate from sample to sample is its standard error; larger samples shrink it.
- A 95% confidence interval, the estimate ± about 2 standard errors, is built to catch the truth in 95% of samples.
- A p-value is the chance of a gap at least this large if nothing differed; below 0.05 the result is called significant.

#### [day1#works-is-a-causal-claim] What does "it works" claim?

*The word on every report*

- The office's director has six studies. All end with "works".
- "Works" means: holders did better **than they would have done** without the change.
- Nobody sees one holder both with and without a reminder, so studies compare groups.
- The question is how the groups came to differ.

- **The case of this course.** A fictional city's permits office weighs three changes: a renewal reminder, a new online form, a new counter routine in 24 branches. You are its analyst; data are synthetic.

#### [day1#groups-that-chose] An app's effect, measured two ways

*Volunteers against a coin*

- **+3.0** points: the true effect, set in the simulation
- **+17.0** points: the gap when holders choose the app
- **+2.5** points: the gap when a coin decides who gets the app

- Organised holders install the app more and renew on time more, app or no app.
- A hidden trait that drives both the choice and the outcome mixes into the gap: confounding.

#### [day1#what-a-coin-buys] A coin makes the groups alike, seen and unseen

*Why toss a coin*

1. **1 · One pool** every holder due a notice in the window
2. **2 · A seeded coin** per holder, not per clerk, branch or weekday
3. **3 · Two arms** groups with the same mix of holders, apart from chance
4. **4 · One difference** the change itself, plus chance of a known size

Letting a coin decide who gets the change is random assignment: it cannot favour a trait nobody measured.

#### [day1#bias-is-not-noise] Two comparisons, each repeated 200 times

*200 repeated studies*

| Comparison | Mean gap | Smallest | Largest | True effect |
| --- | --- | --- | --- | --- |
| Holders choose | +18.1 points | +16.0 | +20.2 | +3.0 |
| A coin decides | +3.0 points | +1.0 | +4.8 |  |

- **Bias.** All 200 volunteer gaps miss by about 15 points. A miss that more data do not shrink is bias.
- **Noise.** Coin comparisons scatter around the truth; more data shrink the scatter.

#### [day1#three-designs] Three designs support three different claims

*Reading a study*

| Design | Groups formed by | Claim it supports | At the office |
| --- | --- | --- | --- |
| **Randomised experiment** | Chance alone | The change caused the difference, for the units tested | A seeded coin per holder; a slot lottery |
| **Quasi-experiment** | A rule or a date nobody chose | Caused, *if* a stated assumption holds | A fee from 10 square metres; booking in six branches |
| **Observational comparison** | People or managers chose | The groups differ; the study cannot say why | App users against the others; volunteer branches |

> **Assignment makes the design, not intention.** A fairness lottery is still an experiment.

#### [day1#quasi-rests-on-an-assumption] A quasi-experiment is as strong as the assumption you can defend

*Reading a quasi-experiment*

- **The fee line at 10 square metres.** Stalls of 9.9 and 10.0 square metres are alike, so the renewal gap is the fee. **If** nothing else changes at the line and holders cannot pick their side.
- **Online booking in six branches.** Compare the change in missed appointments there and elsewhere. **If** both would have moved in parallel without it.

> **Ask for the "if" sentence.** Unsaid, the result reads as if a coin was tossed.

#### [day1#when-not-to-randomise] Some questions should not be answered with an experiment

*Before you propose a test*

- **The benefit is already known.** Withholding it from half the citizens is not acceptable.
- **No decision depends on it.** The office will adopt the change anyway.
- **There are too few units.** A test cannot read three randomised regions.
- **The harm cannot be undone.** Nothing could stop the test in time.

> **Every design answers four questions.** Who is in each arm? Why is withholding acceptable? Which data are used? What stops the test if a group is harmed?

#### [day1#check-which-design] Which study lets the office say "caused"?

*Checkpoint*

**Question:** The head of branch services asks whether evening opening shortens waits. Which study supports "evening opening caused shorter waits" without a further assumption?

- A. Compare the branches whose managers asked for evening opening with the rest
- B. Draw 12 of the 24 branches by a recorded lottery for evening opening and compare with the other 12
- C. Open all branches in the evening from June and compare waits before and after
- D. Compare the waits of evening visitors with those of daytime visitors

#### [day1#lab-1-1] Six studies, three designs

Lab 1.1 · 25 min

Classify six studies from public services by design and by the causal claim each supports, mark the sheet, then simulate a comparison of volunteers beside a randomised one.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-205/blob/main/labs/D1_1_six_studies.ipynb)

- [ ] Read the six studies and name each design (7 min)
- [ ] Name the claim each one supports (6 min)
- [ ] Mark the sheet against the key (3 min)
- [ ] Simulate volunteers beside a coin (6 min)
- [ ] Write the claim the app survey supports (3 min)
- [ ] ✱ Stretch: Make the hidden trait stronger and watch which of the two gaps moves

### Session 2: Decision, hypothesis and metrics

#### [day1#s2] Decision, hypothesis and metrics

*Session 2*

- Write the decision an experiment informs, with the action for each result
- Choose one primary metric and set a minimum effect of interest from costs
- Write guardrails with thresholds and a stop rule that protects holders

Course map: Day 1 of 3, session 2 of 4

#### [day1#decision-first] Start from the decision the result will change

*Where a design starts*

> **The director's question.** "Would a reminder seven days before expiry get more holders to renew on time?" Today holders get one notice, 30 days before expiry.

1. **1 · Decision** who decides what, for each result
2. **2 · Hypothesis** the change, the measure, the direction
3. **3 · Measures** what decides, what must not get worse, the smallest gain worth having
4. **4 · The end** when it stops, and what may stop it sooner

All four go on one dated page, written before the test: its pre-registration.

#### [day1#hypothesis-and-estimand] The estimand says exactly which number the test estimates

*One number in a named population*

- **Hypothesis:** holders sent the reminder renew on time more often than the **control** arm, sent only the standard notice.
- **Estimand:** the difference in on-time renewal share, reminder minus control, among holders sent a notice in the test window.

- **What it leaves out on purpose.** Other offices, other seasons, holders with no notice in the window: the result is about the test's holders only.

#### [day1#one-primary-metric] One metric carries the decision; the others explain or protect

*Three jobs*

| Kind | Its job | In the reminder test |
| --- | --- | --- |
| **Primary** | Decides. Exactly one, defined with its time window. | On-time renewal: renewed on or before the expiry date; today 61.6%. |
| **Secondary** | Explains the result. Reported whatever it shows. | Counter visits within 30 days of the notice. |
| **Guardrail** | Must not get worse. Has a threshold and an action. | Complaint rate; on-time renewal in each group. |

> **What goes wrong.** Two "primary" metrics, and the report leads with whichever improved: two chances of a win produced by luck.

#### [day1#minimum-effect-from-costs] The minimum effect is the smallest gain that changes the decision

*Costs set the number*

- **0.40** riyals per holder: the reminder, replies and complaints
- **20** riyals: staff time to process one late renewal
- **2 points** break-even: 0.40 / 20. Below it, the reminder loses money

- It comes from costs and the director's decision, not from what data can detect.

#### [day1#guardrails-with-thresholds] A guardrail has a metric, a threshold and an action

*What must not get worse*

- **Complaint rate.** **Threshold:** reminder arm above control by more than 0.5 points.
  **Action:** stop the test and review the wording.
- **On-time renewal in each group.** **Groups:** channel and holder type.
  **Threshold:** a group falls over 3 points below control.
  **Action:** stop the reminder there and tell the data protection officer.

> **An average can hide a harmed group,** so the groups are named before anyone looks.

#### [day1#stop-rule-before-start] The stop rule fixes the end and what may end the test sooner

*Written before the first notice*

- The test runs 28 days and ends as planned.
- One analysis of the primary metric, at the end.
- One safety look on day 14 reads the guardrails only.
- No early stop for a good result.

> **What goes wrong.** "We stop when the result is significant." Day 3 counts the wins it makes when nothing differs.

#### [day1#check-primary-metric] Which metric should carry the decision?

*Checkpoint*

**Question:** The online application form was redesigned so that more applicants finish it. Which is the test's primary metric?

- A. Mean time spent on each page of the form
- B. Validation errors per page view
- C. Whichever of completion, errors and time improves most
- D. The share of applicants who complete the application

#### [day1#lab-1-2] The first half of the pre-registration

Lab 1.2 · 25 min

Write the decision, hypothesis, primary metric, minimum effect, guardrails and stop rule of the reminder test as a record that a checklist can read.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-205/blob/main/labs/D1_2_decision_metrics.ipynb)

- [ ] Write the decision and the hypothesis (6 min)
- [ ] Choose the primary metric and measure its baseline (5 min)
- [ ] Set the minimum effect from the cost table (5 min)
- [ ] Write two guardrails with thresholds and actions (5 min)
- [ ] Write the stop rule and run the checklist (4 min)
- [ ] ✱ Stretch: Add a secondary metric and say why it is not a second primary metric

### Session 3: Choosing the unit of randomisation

#### [day1#s3] Choosing the unit of randomisation

*Session 3*

- Choose a unit of randomisation that keeps each person in one arm
- Distinguish simple, stratified and cluster assignment
- Recognise interference between units and choose a unit that contains it

Course map: Day 1 of 3, session 3 of 4

#### [day1#unit-is-the-coin] The unit of randomisation is whoever the coin is tossed for

*Two units that must agree*

- It lands in an arm as a whole: a holder, an applicant, a branch.
- The unit of analysis is what you count to compute the result.
- They should match: counting something smaller makes a test look larger.

- **The log tempts you.** Logs have one row per notice, page view or visit: what systems record, not what people experience.

#### [day1#notices-of-one-holder] Last year's notices, holder by holder

*20,000 past notices*

- **20.0%** of holders have several notices
- **38.5%** of all notices go to those holders
- **70.7%** of pairs share one outcome, against 52.9% if unrelated

- A coin per notice would send both versions to 60.3% of these holders.
- The unit is the **holder**, enrolled once, at the first notice in the window.

#### [day1#pages-of-one-applicant] 53,514 page views come from 5,068 applicants

*The form log*

| Per applicant | Page views |
| --- | --- |
| Median | 8 |
| Maximum | 70 |
| Share of all rows from the busiest tenth | 28.8% |

- Busy applicants differ: a quarter never see an error, a quarter see one on a fifth of views.
- A page view tells you mostly about its applicant.
- The unit is the **applicant**: one form, first page to last.

#### [day1#simple-stratified-cluster] Three ways to toss the coin answer different needs

*How the coin is tossed*

- **Simple.** One coin per unit. Right when units are many and independent: 60,000 holders.
- **Stratified.** Toss within groups that matter, such as channel; the arms then match on them. Worth it when units are few.
- **Cluster.** Toss for a whole group: a branch and its visitors. Needed when members affect each other; it costs precision.

> **Always seed and record the coin.** Alternating days or "the first half of the list" are not coins.

#### [day1#interference-between-units] When one unit's treatment changes another unit's outcome, that is interference

*When units touch each other*

- **Inside a branch.** The counter change is a triage desk. Visitors share one queue, so it changes everyone's wait.
- **Between branches.** B03 and B04 share counter staff, as do B11 and B12, B19 and B20. Clerks carry the routine next door.

> **The unit must contain the interference.** 24 branches, 21 staff pools: the staff pool is the unit.

#### [day1#rows-are-not-units] Rows in the log, units in the test

*Counting the test's size*

| Test | Rows in the log | Unit | Units | Rows per unit |
| --- | --- | --- | --- | --- |
| Reminder | 20,000 notices | Holder | 15,395 | 1.3 |
| Form | 53,514 page views | Applicant | 5,068 | 10.6 |
| Counter | 10,888 visits | Staff pool | 21 | 518.5 |

> **A test's size is its units, not its rows.** "Over ten thousand visits" is 21 coin tosses.

#### [day1#check-unit] Whom do you toss the coin for?

*Checkpoint*

**Question:** The office tests a shorter text on the queue machine's ticket. A branch's visitors share one hall and one display. What is the unit of randomisation?

- A. The branch, or the staff pool where branches share staff
- B. The visitor: each ticket printed gets a coin
- C. The day: the short text on alternate days in every branch
- D. The ticket: it is what the machine logs

#### [day1#lab-1-3] Three tests, three units

Lab 1.3 · 25 min

Choose the unit for the reminder test, the form test and the counter test from evidence in the data: notices per holder, page views per applicant and branches that share staff.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-205/blob/main/labs/D1_3_three_units.ipynb)

- [ ] Reminder test: notices per holder and how alike they are (7 min)
- [ ] Form test: page views per applicant (5 min)
- [ ] Counter test: branches and shared staff (6 min)
- [ ] Record the unit of each test with its reason (4 min)
- [ ] Count the units each test really has (3 min)
- [ ] ✱ Stretch: If the coin were tossed per notice, what share of holders with several permits would get both versions?

### Session 4: Pre-registration

#### [day1#s4] Pre-registration

*Session 4*

- Complete a one-page pre-registration with an analysis plan and planned checks
- State who is in each arm, why withholding is acceptable and how log data are minimised
- Review a pre-registration against a checklist and say what fails and why

Course map: Day 1 of 3, session 4 of 4

#### [day1#why-write-it-down] Choices made after seeing the data

*The reason for the page*

- Which metric leads the report? Which holders are excluded? When does the test stop? Which subgroup is shown?
- Each choice is reasonable. Made after seeing the data, each leans towards the hoped-for result.
- Nobody has to cheat. An honest analyst who chooses late still finds too many false wins: wins produced by luck.

- **The remedy.** The pre-registration, dated before the first unit is assigned, fixes every one of these choices.

#### [day1#analysis-plan] An analysis plan leaves you no choice later

*The analysis, fixed in advance*

- Here a z-test compares two shares; the plan names it, with a 95% interval.
- **The unit of analysis** is the unit of randomisation.
- **As assigned:** every holder counts in the arm the coin chose, reached or not.
- **Subgroups** are named now and labelled exploratory.

- **The paragraph.** "A two-proportion z-test and a 95% interval for the difference in on-time renewal. Holders are the unit, analysed as assigned. Subgroups by channel and prior lateness are exploratory."

#### [day1#planned-checks] Two checks are promised before anyone reads the result

*Checks before the result*

- **The counts.** A fair coin over 60,000 holders gives about 30,000 per arm. The sample ratio check tests the counts against 50/50 with a chi-square test and fails below p = 0.001.
- **The arms alike.** Arms that match on traits fixed before the test, such as channel and prior lateness, pass the balance check.

> **Why promise them in advance?** A check run only when the result disappoints is a search for an excuse.

#### [day1#data-paragraph] The page names the data and keeps holders unidentifiable

*The logs describe people*

| Question | On the reminder test's page |
| --- | --- |
| Which fields? | Notice key, send date, permit type, holder type, channel, prior lateness, tenure, arm, outcomes. Nothing else. |
| Can the analyst identify a holder? | No. Keys are pseudonymised, replaced by codes; no name, phone number or address leaves the messaging platform. |
| How are results reported? | In aggregate, never by holder; small groups are not shown. |

> **Who signs.** The data protection officer, who rules on this further use of the logs.

#### [day1#one-page-twelve-items] One page, twelve items

*The reviewer's checklist*

- **C1 Decision:** the action for each result
- **C2 Hypothesis:** change, metric, direction
- **C3 Unit:** nobody in both arms
- **C4 Primary metric:** exactly one, with its window
- **C5 Minimum effect:** a number with its reason
- **C6 Guardrails:** metric, threshold, action

- **C7 Stop rule:** a fixed end, no early stop for success
- **C8 Size and duration:** from the minimum effect; whole weeks and the month-end
- **C9 Analysis plan:** test, interval, unit, as assigned
- **C10 Checks:** sample ratio and balance, before the result
- **C11 Arms and fairness:** who, why withholding is acceptable, the group guardrail
- **C12 Data:** fields, pseudonymised keys, aggregate reporting

#### [day1#checklist-needs-a-reader] Two readers of the neighbour's page

*A script against a reader*

- The neighbour's page names a unit, the renewal notice. The script ticks it.
- A reader fails it: a holder with three permits sits in both arms.
- Its "primary metric" is two metrics; the script ticks that too.
- By the key, the page fails 8 of the 12 items.

- **The rule for reviews.** A script sees that a unit is written, not that it is right. Answer each item in your own words.

#### [day1#check-after-data] The test is running. What may still change?

*Checkpoint*

**Question:** On day 10 of the reminder test the team has four ideas. Which one is compatible with the pre-registration?

- A. Make counter visits the primary metric, because they are moving more clearly
- B. End the test today, because the difference is already significant
- C. Add days until renewal as an exploratory metric, labelled as added on day 10
- D. Drop holders whose reminder bounced from the reminder arm

#### [day1#lab-1-4] Complete and review a pre-registration

Lab 1.4 · 25 min

Complete the one-page pre-registration of the reminder test from a supplied first half, run the checklist on it, then review a neighbour's page against the same checklist.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-205/blob/main/labs/D1_4_pre_registration.ipynb)

- [ ] Load the first half; add the unit, the size and the duration (5 min)
- [ ] Write the analysis plan and the planned checks (6 min)
- [ ] Write the data paragraph (4 min)
- [ ] Run the checklist on your page (3 min)
- [ ] Review the neighbour's page against the checklist (7 min)
- [ ] ✱ Stretch: Rewrite the neighbour's primary metric and stop rule so that they pass

#### [day1#wrap-up] Three things to keep

*Day 1*

- **The coin makes the claim.** Only random assignment removes what you did not measure.
- **The unit is who lands in an arm.** Holders, applicants, staff pools. 10,888 visits are 21 units.
- **Decide before you look.** One primary metric, a reasoned minimum effect, guardrails with thresholds, a fixed end, an analysis plan, on one page read by someone else.

#### [day1#next] Is 9,200 per arm right?

*Before Day 2*

Your page says 9,200 holders per arm and 28 days. Tomorrow you check both numbers.

- Keep your completed pre-registration at hand.
- Reread the refresher: the standard error and the p-value.

## Day 2: Size and run

How many units, for how long: the size a minimum effect demands, checked by simulation, and the calendar a test must cover

#### [day2#title] Size and run

*SDAIA Academy · Designing and Reading Experiments*

Day 2: How many units, for how long: the size a minimum effect demands, checked by simulation, and the calendar a test must cover

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-205

#### [day2#agenda] Size and run

*Today*

- **Session 1 · Power and a not-worse margin**: Two errors, power, the minimum effect of interest and the sample-size formula for two proportions
- **Session 2 · Power by simulation**: Simulate the planned analysis many times to check power, draw a power curve and count false positives
- **Session 3 · Cluster randomisation**: When whole branches are randomised: intraclass correlation, the design effect, analysis at the branch level and pairing
- **Session 4 · Run time and seasonality**: Weekly cycles, the month-end peak, whole cycles and the outcome window decide how long a test runs

#### [day2#review-day1] Which page is ready to sign?

*Review of Day 1*

**Question:** Four pre-registrations for the reminder test differ in one line each. Which line is acceptable?

- A. Primary metric: on-time renewal or counter visits, whichever is clearer
- B. Unit: the renewal notice, since that is what the platform sends
- C. Stop rule: 28 days, one analysis at the end, a safety look at the guardrails on day 14
- D. Guardrail: we will keep an eye on complaints

### Session 1: Power and a not-worse margin

#### [day2#s1] Power and a not-worse margin

*Session 1*

- Explain power and the two errors a test can make
- Compute the sample size per arm for a minimum effect by formula
- Show how the minimum effect drives the size and the days of traffic needed
- Fix a not-worse margin in advance, size the test that can show it and read its interval against the margin

Course map: Day 2 of 3, session 1 of 4

#### [day2#power-is-about-many-tests] The same true effect, five simulated tests

*Five tests of one truth*

| Simulated test | Estimate | p-value |
| --- | --- | --- |
| 1 | +1.87 points | 0.0086 |
| 2 | +3.60 points | below 0.0001 |
| 3 | +1.75 points | 0.0144 |
| 4 | +1.90 points | 0.0077 |
| 5 | +0.83 points | 0.2466 |

- The truth is +2 points in all five. Four find it; test 5 is unlucky.
- The share of such tests that find the effect is the design's power.
- It belongs to a design and an effect, never to one result.

#### [day2#two-ways-to-be-wrong] A test can be wrong in two ways; you set both rates in advance

*Before any data*

|  | The test says "effect" | The test says "no clear effect" |
| --- | --- | --- |
| **The reminder does nothing** | *False win.* You accept 5% of these: the significance level, α. | Correct. |
| **The reminder adds 2 points** | Correct: the power, 80% by convention. | *Missed effect.* 20% of the time at 80% power. |

> **Both rates are prices.** A false win adopts a reminder that does not pay. A missed effect drops one that would.

#### [day2#what-drives-the-size] What drives the sample size?

*Two proportions, two arms*

```python
def n_per_arm(p1, delta,
              alpha=0.05, power=0.80):
    p2 = p1 + delta
    za = stats.norm.ppf(1 - alpha / 2)  # 1.96
    zb = stats.norm.ppf(power)          # 0.84
    spread = p1 * (1 - p1) + p2 * (1 - p2)
    return ceil((za + zb) ** 2
                * spread / delta ** 2)
```

- **The error rates** you accept: 1.96 and 0.84.
- **The spread** of a yes-or-no outcome, largest at 50%.
- **The minimum effect**, squared, in the denominator.
- Only the third is the director's to discuss.

#### [day2#size-for-two-points] How many holders does 2 points need?

*The reminder test's size*

- **61.58%** baseline on-time renewal, from 391,802 notices in 182 days
- **9,187** holders per arm for 2 points at 5% and 80%
- **18,374** holders in all: about 9 days at an average 2,153 notices a day

> **The page said 9,200.** It was this calculation, rounded.

#### [day2#halve-the-effect] The size for minimum effects of 4, 2 and 1 points

*Three minimum effects*

| Minimum effect | Holders per arm | Against 2 points | Days of average traffic |
| --- | --- | --- | --- |
| 4 points | 2,268 | a quarter | 3 |
| **2 points** | **9,187** | 1 | **9** |
| 1 point | 36,950 | four times | 35 |

> **This table is the conversation with the director.** She chooses the row; the size follows.

#### [day2#size-is-an-estimate] A sample size is an estimate, not a count to the last holder

*False precision*

| For 2 points | Per arm |
| --- | --- |
| The formula you wrote | 9,187 |
| statsmodels, same inputs | 9,189 |
| The formula at 90% power | 12,298 |

- Two honest methods differ by two holders; the baseline is itself a guess.
- Ten more points of power cost a third more holders.
- Say "about 9,200 per arm".

#### [day2#not-worse-question] Better, or not worse?

*A cheaper version*

> **Outdoor seating permits.** Stop posting paper notices to holders who also get them by text? 74% renew on time today.

|  | Is it better? | Is it not worse? (non-inferiority) |
| --- | --- | --- |
| **Set before the data** | The minimum effect | The margin: the largest loss the saving pays for, here 2 points |
| **What the test must rule out** | No difference | A loss of the margin or more |
| **A win says** | The interval lies above 0 | The interval lies above minus the margin |

#### [day2#not-worse-four-results] Four finished tests, one margin of 2 points

*Four verdicts*

| Test | New minus old, points (95% interval) | p, no difference | Verdict |
| --- | --- | --- | --- |
| A | −0.3 (−1.7 to +1.1) | 0.67 | Not worse |
| B | −1.2 (−2.6 to +0.2) | 0.09 | **Not shown** |
| C | −3.6 (−5.0 to −2.2) | < 0.001 | Worse |
| D | +1.6 (+0.2 to +3.0) | 0.02 | Not worse, better |

> **B is the trap.** "No significant difference" is not "not worse": its interval still holds a 2.6-point loss.

#### [day2#not-worse-size] Size a not-worse test with the margin where the minimum effect was

*The power to show it*

- **7,551** per arm to show "not worse by 2 points" when truly equal (2.5% false-win rate, 80% power)
- **13,507** per arm if truly 0.5 points worse: 1.5 points of margin left
- **80.8%** of 4,000 simulated tests at 7,551 showed "not worse" when equal; 2.5% when truly 2 points worse

> **The same formula, two changes:** (margin + true difference)² replaces the squared minimum effect, and the spread uses the planned rates.

#### [day2#check-halving] What does a smaller minimum effect cost?

*Checkpoint*

**Question:** A test needs 6,000 residents per arm to detect 3 points. The director would now act on 1.5 points. About how many per arm are needed?

- A. 24,000
- B. 12,000
- C. 6,000
- D. 1,500

#### [day2#lab-2-1] Sample sizes for three minimum effects

Lab 2.1 · 25 min

Compute the sample size of the reminder test for minimum effects of 1, 2 and 4 points by formula, check it against a library and turn each size into days of traffic.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-205/blob/main/labs/D2_1_sample_sizes.ipynb)

- [ ] Baseline rate and daily traffic from the history (4 min)
- [ ] The formula by hand for 2 points (7 min)
- [ ] Three minimum effects: 1, 2 and 4 points (5 min)
- [ ] Check against a library (4 min)
- [ ] Turn sizes into days of traffic (5 min)
- [ ] ✱ Stretch: Repeat for 90% power and say what the extra ten points cost

### Session 2: Power by simulation

#### [day2#s2] Power by simulation

*Session 2*

- Simulate a planned two-arm test and its analysis with a seed
- Estimate power by simulation and state its counting error
- Draw a power curve and read the sample size from it

Course map: Day 2 of 3, session 2 of 4

#### [day2#simulate-the-plan] To check a design, run it a thousand times in a world you built

*Rehearse the test*

1. **1 · Build a world** baseline 61.58%; the reminder truly adds 2 points
2. **2 · Run the plan** 9,187 holders per arm, the pre-registered test
3. **3 · Repeat** 1,000 times, with a seed
4. **4 · Count** the share of tests that say "significant"

> **That share is the power:** about 80%, if the formula is right.

#### [day2#one-simulated-test] One simulated test is two random draws and the planned analysis

*One test in code*

```python
def power_sim(gen, n, p1, delta, reps):
    x_c = gen.binomial(n, p1, size=reps)
    x_r = gen.binomial(n, p1 + delta,
                       size=reps)
    _, _, p = U.z_test(x_c, n, x_r, n)
    return (p < 0.05).mean()

power_sim(U.rng(22), 9187,
          0.6158, 0.02, 1000)
```

- Each draw counts on-time renewals among n holders in one arm.
- The analysis is the pre-registered one, not a shortcut.

> **Recap.** A t-test compares the means of two groups of numbers; Welch's version allows unequal spreads.

#### [day2#simulated-power] Does the simulation agree with the formula?

*Checking the formula*

- **80%** power by formula at 9,187 per arm
- **80.6%** of 1,000 simulated tests were significant
- **±2.5** points: two standard errors, counted over 1,000 tests

- A simulated share is an estimate too. Quote it with its error.

#### [day2#power-curve] A power curve plots a design's power against its size

*Power by size*

Figure: Power to detect 2 points; baseline 61.58%.

- 2,000 per arm: 23.6%. A real effect is missed three times in four.
- 9,187 per arm: 78.7% simulated, 80% by formula.
- 30,000 per arm: every simulated test found it.
- The first 9,000 buy 80 points of power. The next 21,000 buy 20.

#### [day2#false-positives-by-count] How often does a test win when nothing differs?

*A world with no effect*

**5.3%** of 1,000 simulated tests were significant with no effect

- That is the 5% you chose as the level.
- It holds for **one** planned analysis of **one** metric at **one** moment.

> **What goes wrong.** "Significant" is read as "true". Test twenty useless ideas at 5% and you adopt one.

#### [day2#when-the-formula-ends] The formula covers one design; a simulation covers the one you have

*What simulation is for*

- **The formula assumes.** Independent units. Two proportions. Equal arms. One look. The baseline you guessed.
- **Real designs break it.** Visitors inside branches. A true baseline of 50%: power 78.6%, not 80%. An effect that differs by weekday. An analysis on branch means.

> **The rule.** Use the formula for a first number and the minimum-effect talk. Put a simulation of the planned analysis on the page.

#### [day2#check-simulated-power] What does a simulated power of 81% tell you?

*Checkpoint*

**Question:** You simulate a planned test 1,000 times with a true effect of 2 points; 81% are significant. Which statement is correct?

- A. There is an 81% chance that the reminder works
- B. If the real test is significant, the effect is real with probability 81%
- C. The reminder will raise on-time renewal by 81% of 2 points
- D. If the effect is really 2 points, a test of this design finds it about 81 times in 100

#### [day2#lab-2-2] Power by simulation

Lab 2.2 · 25 min

Simulate the reminder test and its analysis 1,000 times at the planned size, compare the simulated power with the formula, draw a power curve and count false positives when nothing differs.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-205/blob/main/labs/D2_2_power_simulation.ipynb)

- [ ] Simulate one test and analyse it (5 min)
- [ ] 1,000 tests at the planned size (6 min)
- [ ] The counting error of the simulation (3 min)
- [ ] A power curve over sample sizes (7 min)
- [ ] No effect: the false-positive rate (4 min)
- [ ] ✱ Stretch: Keep the planned size and let the true baseline be 50% or 70%: what happens to power?

### Session 3: Cluster randomisation

#### [day2#s3] Cluster randomisation

*Session 3*

- Estimate the intraclass correlation and the design effect from baseline data
- Measure by simulation the power lost when branches are randomised in place of visitors
- Analyse a cluster-randomised test at the cluster level and improve it by pairing

Course map: Day 2 of 3, session 3 of 4

#### [day2#visitors-of-one-branch] How alike are visitors of one branch?

*The counter test*

- A triage desk at the entrance. Outcome: served within 15 minutes. Minimum effect: 5 points.
- Visitors share a queue, so **branches** are randomised: 12 with the desk, 12 without.
- Four baseline weeks: 10,888 visits, 62.2% served within 15 minutes.
- By branch the rate runs from 43.7% to 80.3%.

> **Recap.** The variance measures spread: the average squared distance of values from their mean.

- **Intraclass correlation (ICC).** The share of variance **between** branches. Here 0.033: 3% of the variation is which branch you walked into.

#### [day2#design-effect] What does a correlation of 0.033 cost?

*The price of clusters*

- **0.033** intraclass correlation of the 15-minute outcome
- **454** average visits per branch in four weeks
- **15.8** 1 + (454 − 1) × 0.0326

- The design effect is how many times the variance grows when branches, not visitors, are randomised.
- 10,888 visits in 24 branches carry the information of about 691 independent visits.

#### [day2#power-lost] Power for 5 points, visitors against branches

*The cost in power*

- **100%** power for 5 points if 10,888 visitors could be randomised one by one
- **22.8%** power with 12 branches against 12, analysed by branch

> **Same visits, same effect, same four weeks.** But the test has 24 units, and branches differ by far more than 5 points.

#### [day2#visit-level-analysis] Why not analyse all 10,888 visits?

*The tempting repair*

**68.9%** of tests "significant" with no effect, analysing visits as if each had its own coin

- The visit-level test reads the luck of the branch draw as an effect of the desk.
- It is not more powerful. It is wrong.

> **Analyse what you randomised.** One rate per branch, 24 numbers.

#### [day2#pairing-recovers-power] What does pairing like branches buy?

*Pairs of like branches*

| Design | Analysis | Power for 5 points | False wins, no effect |
| --- | --- | --- | --- |
| Visitors randomised (not possible here) | Visits | 100% | about 5% |
| 12 and 12 branches | Branch rates, t-test | 22.8% | 4.5% |
| 12 and 12 branches | Visits, z-test | meaningless | 68.9% |
| **12 pairs of like branches** | Pair differences, paired t-test | **62.2%** | 5.8% |

- Sort branches by baseline rate, pair neighbours, toss a coin inside each pair.
- The stable differences between branches cancel inside the pairs.

#### [day2#what-buys-power-in-clusters] What else buys power when units are few?

*When power is still short*

- **More units:** the strongest lever, but there are no more branches.
- **A longer test:** helps a little; the difference between branches stays.
- **Pairing or a baseline:** removes the stable part of that difference.
- **A larger minimum effect:** honest if the desk is only worth a large gain.

- **And fewer units than you think.** Three branch pairs share staff: 21 units, not 24. Randomised 10 against 11 without pairing, power is 20.6%.

#### [day2#check-clusters] How large is this test?

*Checkpoint*

**Question:** A ministry tests a new enrolment procedure in 16 schools, 8 with it and 8 without. Each enrols about 600 pupils. Outcome: a pupil's file is complete on the first day. What decides the test's power most?

- A. The 9,600 pupils
- B. The 16 schools and how much schools differ from each other
- C. The 600 pupils in each school
- D. The 5% significance level

#### [day2#lab-2-3] 24 branches, 12 and 12

Lab 2.3 · 25 min

Simulate the counter-service test with visitors randomised and with 24 branches randomised, measure the power lost, see what a visitor-level analysis does and recover power by pairing branches.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-205/blob/main/labs/D2_3_branch_clusters.ipynb)

- [ ] Intraclass correlation and design effect from baseline visits (5 min)
- [ ] Visitors randomised: power (5 min)
- [ ] Branches randomised, analysed by branch: power (7 min)
- [ ] The visitor-level analysis under no effect (4 min)
- [ ] Pair branches by baseline and measure power again (4 min)
- [ ] ✱ Stretch: Treat each pair of branches that share staff as one unit and measure the power of 21 units

### Session 4: Run time and seasonality

#### [day2#s4] Run time and seasonality

*Session 4*

- Describe the weekly cycle and the month-end peak in traffic and in the baseline rate
- Turn a sample size into a duration of whole weeks that covers the month-end
- Explain what a test estimates when it covers only part of a cycle

Course map: Day 2 of 3, session 4 of 4

#### [day2#two-cycles] The office's traffic has a weekly cycle and a month-end peak

*The calendar*

Figure: Notices sent per day, eight weeks of the synthetic history.

- Sunday to Thursday: about 2,300 notices a day.
- Friday and Saturday: about 1,100 and 1,400.
- From the 26th: about 1.5 times a normal day, as most permits fall due at month-end.

#### [day2#cycles-move-the-rate] Does the renewal rate move with the calendar too?

*Rates by day type*

| Notices sent on | Mean notices a day | Renewed on time |
| --- | --- | --- |
| Sunday to Thursday | 2,360 to 2,534 | 62.1% to 62.6% |
| Friday | 1,203 | 58.3% |
| Saturday | 1,505 | 58.4% |
| The 26th and later | 2,974 | 57.6% |
| Before the 26th | 1,978 | 62.9% |

> **Different days, different holders:** the baseline differs by 5 points, so the effect may too.

#### [day2#size-reached-on-day-nine] When does the test reach 18,374 holders?

*Size against the calendar*

- The test starts on Sunday 6 September; a forecast gives each day's traffic.
- 18,374 holders are reached on test day 9, a Monday.
- By then it has seen two Sundays, two Mondays, one Friday and no month-end.

- **What a 9-day test would estimate.** The reminder's effect for holders notified in early September, Sundays and Mondays counted twice. Nobody asked that.

#### [day2#whole-cycles] Run whole weeks, and cover the month-end

*Whole cycles*

- **28 days** four whole weeks from 6 September, month-end inside
- **60,694** holders expected, about 30,000 per arm
- **1.11** points: the effect such a test detects with 80% power

- The calendar set the duration; the formula set only its minimum.
- The extra holders narrow the interval around the estimate.

#### [day2#short-test-different-question] What does a short test estimate?

*A planning assumption*

> **Assume** the reminder adds 2 points on ordinary days, 4 at month-end, 1 at weekends.

| Test | Holders | Month-end days | Expected estimate | 95% interval |
| --- | --- | --- | --- | --- |
| 9 days from 6 September | 18,484 | 0 | 1.86 points | ±1.40 |
| 14 days from 6 September | 27,682 | 0 | 1.82 points | ±1.15 |
| **28 days from 6 September** | **60,694** | **5** | **2.35 points** | **±0.77** |
| 9 days from 24 September | 22,430 | 5 | 3.23 points | ±1.27 |

Two short tests report 1.9 and 3.2, both called "the effect": each answers for its own days.

#### [day2#outcome-window-and-novelty] The outcome window is the time each unit needs to complete the metric

*After the last notice*

- **For the reminder test.** Notices go out 30 days before expiry; on-time renewal is known only at expiry. The last holders complete the metric 30 days after day 28. Read earlier, a result misses late renewers.

A short test can also catch a first reaction to something new at its peak. DS-302 measures how it fades.

> **On the page:** the duration and the date on which the primary metric is complete.

#### [day2#check-stop-date] How long should this test run?

*Checkpoint*

**Question:** A new payment page is tested from a Sunday. The planned size is reached on day 11, the 16th of the month. Traffic is low at weekends; salaries arrive on the 27th and payments surge. What duration do you choose?

- A. 11 days
- B. 14 days
- C. 28 days
- D. As long as it takes to reach significance

#### [day2#lab-2-4] Choose the run time

Lab 2.4 · 25 min

Read the weekly cycle and the month-end peak in 26 weeks of traffic, turn the planned size into days, and choose a duration of whole weeks that covers the month-end.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-205/blob/main/labs/D2_4_run_time.ipynb)

- [ ] Traffic and renewal rate by weekday and at month-end (6 min)
- [ ] Days needed for the planned size (4 min)
- [ ] Whole weeks that cover the month-end (4 min)
- [ ] What tests of 9, 14 and 28 days would estimate (7 min)
- [ ] Record the duration and its reason (4 min)
- [ ] ✱ Stretch: Start the 9-day test on the 24th of the month and compare its estimate

#### [day2#wrap-up] Three things to keep

*Day 2*

- **The effect is squared.** 2 points need 9,187 per arm; 1 point needs 36,950. The minimum effect is the director's choice, made from costs.
- **Simulate the plan.** 1,000 runs of the planned analysis gave 80.6% power and 5.3% false wins. Beyond the formula, only simulation answers.
- **Units and calendars.** 24 branches gave 22.8% power; pairing gave 62.2%. Nine days reach the size; 28 cover the weeks and the month-end.

#### [day2#next] The test has run

*Before Day 3*

Tomorrow the 28 days are over. The platform has exported its log, and something in it is wrong.

- Reread the checks your page promised: sample ratio and balance.
- Reread the refresher: the confidence interval.

## Day 3: Read the result

The data are in: check the assignment, estimate with an interval, count the ways to fool yourself, review someone else's result

#### [day3#title] Read the result

*SDAIA Academy · Designing and Reading Experiments*

Day 3: The data are in: check the assignment, estimate with an interval, count the ways to fool yourself, review someone else's result

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-205

#### [day3#agenda] Read the result

*Today*

- **Session 1 · Missing units and analysis as assigned**: Before any result: counts, balance, who is missing, differential dropout and analysis as assigned
- **Session 2 · Estimate, interval and effect**: The difference in proportions with its interval, read against the minimum effect, with guardrails and one subgroup
- **Session 3 · False wins and regression to the mean**: How peeking, the wrong unit and choosing extreme units manufacture wins when nothing differs
- **Session 4 · Reviewing a reported result**: A review order for a reported experiment: from each flaw to its consequence to the decision the evidence supports

#### [day3#review-day2] Which plan gives the test a fair chance?

*Review of Day 2*

**Question:** A test needs 9,000 residents per arm for its minimum effect. Traffic is 2,000 residents a day, lower at weekends, with a surge at the month-end. Which plan do you accept?

- A. Run 9 days, until 18,000 residents are in
- B. Run 28 days: whole weeks, with the month-end inside
- C. Run 9 days with 4,500 per arm to finish sooner
- D. Run until the difference is significant

### Session 1: Missing units and analysis as assigned

#### [day3#s1] Missing units and analysis as assigned

*Session 1*

- Check the counts and the balance of the arms and locate where units went missing
- Recognise differential dropout and measure the bias it adds to an estimate
- Analyse as assigned (intention to treat) and explain how partial take-up dilutes the effect

Course map: Day 3 of 3, session 1 of 4

#### [day3#checks-before-result] Check the assignment before you look at the outcome

*The order of reading*

1. **1 · Counts** are the arms the size the coin gave?
2. **2 · Balance** do the arms look alike before the test?
3. **3 · Who is missing** is every assigned unit there?
4. **4 · The result** only now

> **Why this order.** After a pleasing result, any check that threatens it looks pedantic.

#### [day3#sample-ratio-check] Do the export's counts match a fair coin?

*The platform's export*

- **30,054** rows in the control arm of the export
- **28,932** rows in the reminder arm: 49.05%
- **0.000004** p-value against 50/50; the page's line: 0.001

- A fair coin lands this far from 50% about four times in a million.
- Counts a fair coin would almost never give are a sample ratio mismatch: something else decided who is in the export.

#### [day3#balance-names-a-suspect] Which trait differs between the arms?

*The arms alike?*

| Trait fixed before the test | Control | Reminder | p |
| --- | --- | --- | --- |
| Business holder | 38.57% | 38.34% | 0.56 |
| Late at the previous renewal | 21.95% | 21.96% | 0.97 |
| Tenure, years | 4.63 | 4.60 | 0.17 |
| **E-mail channel** | **15.04%** | **12.02%** | **below 0.0001** |

> **Reading it.** One p-value near 0.05 among four would mean little; one far beyond chance says where to look.

#### [day3#one-empty-cell] The export, split by channel and week

*Locating the fault*

| Channel | Week | Control rows | Reminder rows | Reminder share |
| --- | --- | --- | --- | --- |
| **E-mail** | **1** | **1,071** | **0** | **0.0%** |
| E-mail | 2 | 1,017 | 1,075 | 51.4% |
| E-mail | 3 | 1,087 | 1,056 | 49.3% |
| E-mail | 4 | 1,345 | 1,347 | 50.0% |
| Text message | 1 to 4 | 25,534 | 25,454 | 49.9% |

> **What happened.** In week 1 the reminder job failed for e-mail. Those holders vanished from the export.

#### [day3#differential-dropout] A faulty coin, or holders lost afterwards?

*Who is missing*

- The assignment record is sound: 30,054 and 29,946 holders.
- 1,014 holders are missing: all reminder-arm e-mail holders of week 1.
- 49.6% of them renewed on time, against 63.5% of all holders.

- **Differential dropout.** Units lost after assignment from one arm, and unlike the rest. The arms stop being comparable.

#### [day3#what-the-fault-would-claim] The export's effect against the effect as assigned

*The cost of the fault*

- **+2.69** points: the effect computed from the export
- **+2.17** points: the effect as assigned, on all 60,000 holders
- **+0.53** points of bias from 1,014 missing rows

> **The export did by accident what a per-protocol analysis does on purpose:** it kept only the holders the reminder reached.

#### [day3#intention-to-treat] One test, three numbers

*Three analyses*

| Analysis | Effect, points | What it estimates |
| --- | --- | --- |
| **Intention to treat**: all 60,000 as assigned | **+2.17** | The effect of deciding to send reminders, failures included |
| Divided by take-up, the share reached: 96.6% | +2.24 | The effect on holders reached, if the reminder changes nothing for the others |
| Per protocol: the unreached dropped | +2.69 | No clear quantity: the arms now hold different holders |

> **Partial take-up dilutes the effect. Dropping people biases it.**

#### [day3#after-a-failed-check] When units are missing, stop reading until you know who and why

*What to do*

- **Stop reading results.**
- **Find the cell.** Split by segment and time until the loss is located.
- **Go back to the assignment record.** If it is sound and outcomes exist for everyone, analyse as assigned.
- **If the assignment was faulty** or outcomes are missing, fix the cause and rerun the test.
- **Write it in the result note.**

#### [day3#check-as-assigned] Which estimate answers the director?

*Checkpoint*

**Question:** A training was offered at random to 400 of 800 counter staff; 240 attended. Error rate after 3 months: 10.0% not offered, 8.0% offered, 6.5% among attenders. The director asks what the decision to offer it does.

- A. 2.0 points fewer errors: offered against not offered, everyone as assigned
- B. 3.3 points fewer: the 2.0 points divided by the 60% who attended
- C. 3.5 points fewer: attenders against the staff not offered
- D. 3.75 points fewer: attenders against offered staff who stayed away

#### [day3#lab-3-1] Who is missing, and what to analyse

Lab 3.1 · 25 min

Count and balance the arms of the platform's export, locate the holders it lost, show that they differ from the rest, and set the export's estimate beside the estimate as assigned and its scaling by take-up.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-205/blob/main/labs/D3_1_ratio_balance.ipynb)

- [ ] Count the arms of the export (4 min)
- [ ] A balance table of four covariates (5 min)
- [ ] Locate the loss by channel and week (5 min)
- [ ] Who is missing: compare with the test as assigned (5 min)
- [ ] Three estimates: the export, as assigned, and per holder reached (6 min)
- [ ] ✱ Stretch: Drop 1,014 reminder-arm holders at random instead: how much bias is left?

### Session 2: Estimate, interval and effect

#### [day3#s2] Estimate, interval and effect

*Session 2*

- Compute a difference in proportions with its standard error and 95% interval
- Read an interval against the minimum effect and separate statistical from practical significance
- Report guardrails and a subgroup without overstating either

Course map: Day 3 of 3, session 2 of 4

#### [day3#estimate-and-interval] What did the reminder do?

*60,000 holders as assigned*

| Arm | Holders | Renewed on time | Rate |
| --- | --- | --- | --- |
| Control | 30,054 | 18,772 | 62.46% |
| Reminder | 29,946 | 19,353 | 64.63% |

- **+2.17** points: the difference
- **0.39** points: its standard error
- **1.40 to 2.94** the 95% interval

#### [day3#two-questions] "Is there an effect?" and "Is it large enough?" are different questions

*Two questions*

Figure: As assigned, and from the faulty export.

- **Is there an effect?** Yes: zero is far outside the interval.
- **Is it at least 2 points?** Not settled: the interval runs from 1.4 to 2.9.

#### [day3#reading-against-the-minimum] An interval can sit in four places, and each has its own sentence

*The interval against the minimum effect*

| Where the interval lies | What to say |
| --- | --- |
| Wholly above the minimum effect | The gain is at least the minimum, beyond reasonable doubt. |
| **Above zero, straddling the minimum** | **There is a gain. Whether it reaches the minimum is not settled.** |
| Above zero, wholly below the minimum | There is a gain, and it is too small to act on. |
| Containing zero | Consistent with no effect and with effects up to the upper limit. Say which. |

> **What goes wrong.** "Significant" merges the first three rows; "not significant" misdescribes the fourth.

#### [day3#guardrails-with-intervals] Guardrails are read with their intervals too

*What must not get worse*

| Guardrail or metric | Effect, points | 95% interval | Threshold |
| --- | --- | --- | --- |
| Complaint rate | +0.14 | up to +0.30 | +0.50: held |
| On-time renewal: e-mail holders | +0.20 | −1.86 to +2.26 | −3.00: held in every group |
| text-message holders | +2.51 | +1.68 to +3.33 |  |
| business holders | +1.37 | +0.11 to +2.63 |  |
| resident holders | +2.65 | +1.68 to +3.62 |  |
| Counter visits (secondary) | −1.79 | −2.34 to −1.24 | none |

> **"No harm found" is weaker than "harm above the threshold ruled out".** Here the stronger one holds.

#### [day3#subgroups-with-care] Compare subgroups by the interval of their difference

*Exploratory, as the page said*

| Holders | Effect | 95% interval |
| --- | --- | --- |
| Late before (13,163) | +2.94 | +1.23 to +4.65 |
| Not late before (46,837) | +1.94 | +1.09 to +2.79 |
| **Difference** | **+1.00** | **−0.91 to +2.91** |

- The difference could be zero, or nearly 3 points.
- Report it as a hypothesis for the next test, not a finding.

> **What goes wrong.** "It works for holders who were late before."

#### [day3#result-in-two-sentences] A result note leads with two sentences to act on

*The result note*

- **The two sentences.** "The reminder raised on-time renewal by 2.2 points, and the data are consistent with a gain between 1.4 and 2.9 points. The estimate meets the minimum effect of 2 points, though the gain may be somewhat smaller, and no guardrail was crossed, so the evidence supports adopting the reminder."

- Estimate and interval first, in points.
- Then the minimum effect, the guardrails and the decision rule.
- The checks and the subgroup follow underneath.

#### [day3#check-interval-reading] How do you report this result?

*Checkpoint*

**Question:** A test of a new letter has a minimum effect of 3 points. The result: +1.2 points, 95% interval +0.4 to +2.0, p = 0.003. Which sentence is right?

- A. The letter helps, by less than the 3 points that would justify it
- B. The letter is highly effective: the result is significant at 0.003
- C. The letter has no effect, since it missed the minimum effect
- D. The test is inconclusive and should run longer

#### [day3#lab-3-2] Analyse the reminder test

Lab 3.2 · 25 min

Analyse the 60,000 notices of the reminder test as assigned: estimate, interval, test, guardrails and one subgroup, then state the result in two sentences.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-205/blob/main/labs/D3_2_reminder_result.ipynb)

- [ ] Counts and rates by arm (4 min)
- [ ] Difference, standard error and 95% interval (6 min)
- [ ] The test and the minimum effect (4 min)
- [ ] Guardrails and the secondary metric (4 min)
- [ ] One subgroup, read with care (3 min)
- [ ] The result in two sentences (4 min)
- [ ] ✱ Stretch: Bootstrap the difference over holders and compare the two intervals

### Session 3: False wins and regression to the mean

#### [day3#s3] False wins and regression to the mean

*Session 3*

- Simulate tests with no true effect and count false wins
- Measure the false wins of peeking, of analysis at the wrong unit and of before-and-after comparisons on extreme units
- Apply the correct procedure to each trap and show that the rate returns to about 5%

Course map: Day 3 of 3, session 3 of 4

#### [day3#aa-tests] In a world with no effect, every win is false

*The instrument of this session*

- Both arms get the same thing, so the true effect is zero: an A/A test.
- Simulate 1,000 and count the "significant" ones.
- One planned analysis of one metric at the right unit: **5.5%**.
- That is the 5% you agreed to. Anything above it was added by a habit.

- **Three habits, three counts.** Looking every day. Counting page views for applicants. Judging a letter by the latest holders.

#### [day3#peeking] Every daily look is another chance to cross 0.05

*Looking every day*

Figure: Three A/A tests that dipped below 0.05 and came back.

- Acting on a look, here stopping the first day p is below 0.05, is peeking, or optional stopping.
- **27.8%** of 1,000 A/A tests declare a win.
- Half of those are declared by day 5.

#### [day3#one-planned-look] False wins by the number of looks

*The remedy*

- **27.8%** false wins: 28 daily looks
- **14.5%** false wins: four weekly looks
- **5.5%** false wins: one look, on day 28

- A test stopped early on a false win also reports a large "effect".

#### [day3#regression-to-the-mean] A letter to last year's latest holders

*A letter that does nothing*

- **100%** of programmes "work": the latest 10%, this year against last year
- **5.0** days earlier on average, with no effect at all

- A delay is a habit plus a year's luck; the latest had bad luck last year.
- This year their luck is ordinary, so they move back: regression to the mean.
- Split the chosen holders at random, and 4.6% "work".

#### [day3#wrong-unit-of-analysis] Page views or applicants?

*The form log, a fresh coin*

- **34.0%** of A/A tests significant when 53,514 page views count as independent
- **5.8%** when the 5,068 applicants are analysed, as randomised

- Counting each page view as a unit gives ten times the rows, so the standard error is too small.
- Luck in where struggling applicants landed then looks like an effect.

#### [day3#false-win-table] Three traps, three remedies

*Three habits*

| Trap | False wins with the trap | With the remedy |
| --- | --- | --- |
| Peeking: 28 daily looks | 27.8% | 5.5% (one look at the planned end) |
| Wrong unit: page views for applicants | 34.0% | 5.8% (analyse applicants) |
| Regression to the mean: the latest 10%, before and after | 100% | 4.6% (randomise the chosen holders) |

> **None of the three needs a wrong formula.** Testing many metrics is a fourth habit.

#### [day3#where-regression-hides] Whenever the worst are chosen, they improve on their own

*Regression to the mean at work*

- The ten slowest branches get a new queue screen.
- The month with the most complaints is followed by a "successful" campaign.
- The weakest applicants get coaching and then score higher.

- **The cure.** Choose the units as before, then split them at random, or compare with similar units chosen the same way.

#### [day3#check-which-trap] Which habit produced this win?

*Checkpoint*

**Question:** The office wrote to the 500 holders with the longest delays last year. This year their delay fell from 21 to 13 days, p below 0.001. One metric, one planned analysis, per holder. Which trap do you check first?

- A. Peeking
- B. Wrong unit of analysis
- C. Regression to the mean
- D. Many metrics

#### [day3#lab-3-3] A thousand tests of nothing

Lab 3.3 · 25 min

Simulate 1,000 tests with no true effect under three traps, daily peeking, page views analysed in place of applicants and a letter judged by the holders chosen for being latest, and tabulate the false-win rate with and without the correct procedure.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-205/blob/main/labs/D3_3_false_wins.ipynb)

- [ ] One look at the end: the 5% you agreed to (4 min)
- [ ] Peeking: a look every day for 28 days (7 min)
- [ ] Regression to the mean: the latest holders, measured again (6 min)
- [ ] Wrong unit: page views against applicants (5 min)
- [ ] The table of false-win rates (3 min)
- [ ] ✱ Stretch: Peek once a week only, four looks: how much of the damage remains?

### Session 4: Reviewing a reported result

#### [day3#s4] Reviewing a reported result

*Session 4*

- Review a write-up in a fixed order: design, checks, analysis, claim
- Name each flaw with its consequence for the reported result
- State the decision the evidence does support and defend it

Course map: Day 3 of 3, session 4 of 4

#### [day3#review-order] Review in a fixed order: design, checks, analysis, claim

*Reading someone else's result*

1. **1 · Design** what did the page promise?
2. **2 · Checks** did the arms survive: counts, balance, missing units?
3. **3 · Analysis** the promised analysis, at the randomised unit, once?
4. **4 · Claim** does it follow, for the units and period tested?

> **Read the result last.** Start with the headline and you spend the page defending or attacking it.

#### [day3#the-write-up] "The redesigned form works. Roll it out to every form."

*The form redesign test*

- **What was planned.** Primary metric: the share of applicants who complete. Minimum effect: 3 points. Unit: the applicant. 28 days, one analysis at the end.
- **What the write-up reports.** "We watched the dashboard every morning; on day 8 validation errors were clearly significant, so we stopped." Errors per page view 13.0% against 12.0% over 53,514 page views. Completion 58.5% against 59.3%, p = 0.54. "We examined 14 metrics." "Fewer applicants on the redesign: chance."

#### [day3#seven-flaws] Seven flaws, each with a place in the text

*The review*

| Flaw | Where in the write-up |
| --- | --- |
| Metric switch | Headline: errors per page view; the page promised completion |
| Wrong unit | A z-test on page views; applicants were randomised |
| Peeking | Watched every morning, stopped on a significant day |
| Ratio mismatch and dropout | 2,738 against 2,330 applicants, "put down to chance" |
| Many comparisons | 14 metrics, and the strongest subgroup |
| Short run | 8 days of a planned 28: one weekend, no month-end |
| Overclaim | "Proven"; all forms; 9,000 more applications a year |

> **And three it does not have:** a control arm, a seeded coin, arms measured alike.

#### [day3#recompute-two-claims] A review that only reads is an opinion: recompute

*Recompute*

- **"We put this down to chance".** 2,738 against 2,330 applicants: ratio check p = 0.00000001. By device: 379 applicants on old mobile browsers in the current arm, **none** in the redesigned arm.
- **"Highly significant with 53,514 page views".** Per page view: 13.0% against 12.0%, p = 0.0002. Per applicant, as randomised: 13.0% against 12.3%, **p = 0.25**.

> **Two lines of code each.** The log was available to the author too.

#### [day3#flaw-consequence-decision] The memo goes from each flaw to its consequence to a decision

*The memo*

- **1 · Flaw and consequence.** Not "the unit is wrong" but "per applicant, the difference in errors is not significant".
- **2 · What the evidence supports.** "No roll-out: no reliable difference in completion, and the redesign fails on old mobile browsers."
- **3 · The next step.** "Fix the browser fault. Run the 28 days as pre-registered, checks first."

> **What goes wrong.** A memo that ends at "the analysis is flawed" leaves the director nothing to decide with.

#### [day3#finding-nobody-wanted] The test did find something, and the write-up put it down to chance

*What the test did find*

- The redesign fails on old mobile browsers: 379 such applicants used the current form in eight days.
- On devices logged in both arms, completion is 61.0% against 59.3%: the "right direction" disappears.
- A repair after the fact: it shows the claim is fragile, not the reverse.

- **A reviewer's best contribution.** Not the list of errors: what the data said that the author did not want to hear.

#### [day3#check-supported-decision] Which decision does the evidence support?

*Checkpoint*

**Question:** A randomised test of an appointment text in the city's eight clinics, analysed as pre-registered: missed appointments fell 1.9 points (0.4 to 3.4); minimum effect 1.5. The write-up recommends it "for all clinics, and for vaccination reminders too". What do you write?

- A. Reject the write-up: the claim goes beyond the evidence
- B. Adopt the text for appointments in the eight clinics; test vaccination reminders separately
- C. Accept the recommendation as written: the test was sound
- D. Ask for more data: the interval includes zero

#### [day3#lab-3-4] Review a write-up

Lab 3.4 · 25 min

Find the seeded flaws in the write-up of the form test, recompute two of its claims from the log, draft the review memo and choose a capstone case.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-205/blob/main/labs/D3_4_review_memo.ipynb)

- [ ] Read the write-up and mark the flaws (7 min)
- [ ] Recompute two claims from the log (7 min)
- [ ] Draft the memo: flaw, consequence, supported decision (8 min)
- [ ] Choose your capstone case (3 min)
- [ ] ✱ Stretch: Compare completion only on devices that were logged in both arms

#### [day3#wrap-up] Three things to keep

*Day 3*

- **Checks before results.** 49.05% hid 1,014 missing holders and half a point of bias. Analyse everyone as assigned.
- **Intervals over verdicts.** +2.17 points, 1.40 to 2.94, against a minimum of 2. Say what is settled and what is not.
- **Wins are cheap.** Peeking 27.8%, page views 34.0%, the latest holders 100%. One look, the right unit, a random split: about 5%.

#### [day3#next] One case, the whole course

*Before the capstone day*

Your pack: a pre-registration, a sample-size notebook with a power curve, an analysis notebook, a result note and a review memo.

- Commit the pre-registration before you open the experiment log.
- You may use an assistant for the work. You defend it without one.
- Rehearse: "the minimum effect is now half; what is the size?"

## Capstone: Capstone: the design and analysis pack and its defence

Each participant defends one design choice of a pack on one of three synthetic cases in eight minutes, then answers four minutes of questions

#### [capstone#title] Capstone: the design and analysis pack and its defence

*SDAIA Academy · Designing and Reading Experiments*

Capstone: Each participant defends one design choice of a pack on one of three synthetic cases in eight minutes, then answers four minutes of questions

Data Science Track · 3 teaching days + capstone day · 8 min talk and demo · 4 min Q&A · DS-205

#### [capstone#agenda] How the defences run

*Capstone*

- **Expectations and final prep**: the rubric, a last rerun of the notebooks, then the first defences
- **Defences**: eight minutes on one design choice, then four minutes of questions
- **Review and closing**: peer feedback, the trainer's review, the follow-up task

#### [capstone#rubric] The rubric

*How the pack and its defence are scored*

| Item | Value |
| --- | --- |
| Design and pre-registration | 25% |
| Power and sample size | 25% |
| Analysis and checks | 20% |
| Review memo | 20% |
| Writing and reproducibility | 10% |

> **Every number in the notes comes out of a seeded rerun.** The pre-registration is committed before the experiment log is opened.

#### [capstone#format] 8 minutes for the defence, then 4 minutes of questions

*Format*

- **1 · The decision.** The case, the decision in one sentence with its number, and the unit you randomise with the reason.
- **2 · One design choice.** The unit, the size or the duration: what you chose, the evidence from your notebooks, and a live rerun with the seed.
- **3 · The reading.** Checks first, then the estimate with its interval against the minimum effect, and what the write-up got wrong.

> **In the questions,** the assessor changes the minimum effect or the unit. You say what happens to the size and the duration, then recompute and show it.

#### [capstone#three-cases] Three cases, one pack each

*The cases*

|  | Case | Minimum effect | What makes it hard |
| --- | --- | --- | --- |
| A | A reminder message for the annual stall inspection | 3 points of booking within 14 days | A guardrail that needs its interval |
| B | A redesigned form for building-works permits | 3 points of completion | A sound result inside a poor write-up |
| C | A training programme for counter staff in 20 service centres | 4 points of first-visit resolution | Clusters, and a first wave that was not randomised |

> **All data are synthetic and seeded.** Each case has a history file, a completed experiment log and a write-up to review.

#### [capstone#running-order] Who presents when

*Running order*

| # | Presenter | Case and design choice |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first defence*

Rerun both notebooks from the raw files, check that the numbers match your notes, and choose the design choice you will defend.

#### [capstone#now-presenting] Defence

*Now presenting*

##### Questions

#### [capstone#review] What the defences showed

*Trainer review*

- **Strongest patterns.** What several packs got right.
- **Common gaps.** What most packs would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **Your pack stays yours:** keep it reproducible. It is a template for the next test at work.
- **The follow-up task:** apply the twelve-item checklist to one experiment or pilot in your own organisation, and send the one-page review.
- **Next Academy course:** DS-302 Online Experiments and A/B Testing, which adds variance reduction, sequential tests and designs for units that interfere.

#### [capstone#thanks] Thank you

*SDAIA Academy*

Designing and Reading Experiments
