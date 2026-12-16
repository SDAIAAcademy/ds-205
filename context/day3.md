---
course: "Designing and Reading Experiments"
code: "DS-205"
version: "2027.4.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-205/slides/day3.html"
---

# Designing and Reading Experiments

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
- D. Ask for a longer test before deciding anything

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
