# Changes

## 2027.8.0 (2026-12-22)

Source: the Director's answers of 22 December 2026 (point C7). No key, score or figure changed.

- Capstone case A: the write-up now names district D2, where the gain among English-language notices is 11.0 points. It named D3, where the gain is 3.7 points against 2.4 overall, so "much larger" was not true.
- Lab 1.4, the neighbour's page: the data line now names the fields it uses, so the key "pass" for item C12 follows from the page. The review score stays 8 failed items of 12.

## 2027.7.0 (2026-12-20)

The course text promises only what the course has. No lab computation, data file, practice question or answer key changed.

- Removed: the supervised entry quiz and exit check, which the course does not contain, from the README, the prerequisites, the pre-work notebook, the labs README, the capstone brief, the tutor instruction and the notes of days 1 and 3.
- Changed, marks: the 20% of the removed check is shared between the other two parts. The capstone pack counts 75% (was 60%) and the live defence 25% (was 20%). The points inside the rubric are unchanged.
- Changed, passing: 70% overall and at least 60% on the capstone rubric.
- Kept: the pre-work notebook with its three self-check questions, the follow-up task, and the first pass of each sample-size and analysis step without an assistant.

## 2027.6.0 (2026-12-20)

Corrections after a fact audit of every figure. No data table, lab computation or answer key changed.

- Fixed, labs: lab 2.1 says three days and five weeks, as its own table does; lab 2.2 says that lab 3.3 breaks one of the three conditions, one moment; the first half of the pre-registration speaks of late renewals avoided, as lab 1.2 does.
- Fixed, lab 3.4: the key says that the form test stopped on a significant day, not the first one, and the short-run flaw means too few whole weekly cycles or no month-end. The trainer's key and the comments of `prepare_data.py` say the same. The `prereg_check` help text lists the items lab 1.2 checks.
- Fixed, course description: the three sources of false wins are peeking, a mismatched unit and the choice of extreme units.
- Fixed, notes: `size-is-an-estimate` names the statsmodels function that applies the arcsine transformation; `checks-before-result` calls unequal arms one of the most useful signs of a broken test, as its source does.
- Changed, practice and checkpoints: `q-read-07` gives the range the two intervals share; `q-prereg-10` makes the unit depend on the metric; one wrong option of `check-supported-decision` can no longer be defended; the explanation of `check-which-design` is shorter, so that the answered slide fits. The keys are the same.

## 2027.5.0 (2026-12-20)

Speaker notes only: seven questions no longer ask for an answer the room can already read, and two pointers to Day 3 are corrected. No slide text, lab, data or answer key changed.

- Changed, day 1: `rows-are-not-units` recalls the 21 staff pools and asks how many visits stand behind each; `data-paragraph` asks how the office keeps holders unidentifiable, since the heading says that it does.
- Changed, day 2: `what-drives-the-size` walks through the inputs shown in the code and asks which one is the director's to discuss; `size-reached-on-day-nine` recalls the 9 days of session 1 and asks which weekdays the test has seen twice.
- Changed, day 3: `checks-before-result` asks why the result comes last; `after-a-failed-check` shows its first step without asking; `finding-nobody-wanted` asks what happens to the redesign's lead on the devices logged in both arms.
- Fixed, day 2: `visit-level-analysis` calls the wrong unit one of the three traps of Day 3, not the first; `false-positives-by-count` says that Day 3 simulates daily looks and only names many metrics.

## 2027.4.0 (2026-12-16)

Teaching standard of 15 Dec 2026: the course stands alone, every term is introduced before it is used, and slides reveal in speaking order.

- Added: the course map (`course-map`) and an opening refresher (`course-assumes`: percentage points, seed, standard error, confidence interval, p-value and significant) after the agenda and section slide of day 1; recap callouts of the t-test on `day2#one-simulated-test` and of the variance on `day2#visitors-of-one-branch`, revealed with the intraclass correlation that rests on it.
- Changed: each of the 46 terms of the course is introduced once with `<dfn>`, where the room first meets it, and `course.json` lists them in `"terms"`. The z-test, false win (`why-write-it-down`), power, significance level, margin, design effect, sample ratio mismatch, A/A test and peeking now have a home on a slide; the pre-registration is introduced on `decision-first`, the session of lab 1.2. Uses before the definition were reworded, for example "guardrail" on `when-not-to-randomise`, "power" on `simple-stratified-cluster`, "binomial" on `one-simulated-test`, "attrition" on `seven-flaws` and the "95% margin" column of `short-test-different-question`.
- Changed: `power-is-about-many-tests` now comes before `two-ways-to-be-wrong`, and `one-page-twelve-items` after `data-paragraph`, so that each idea is met before the slide that relies on it.
- Changed: predict slides have a neutral heading and the result as a reveal (`groups-that-chose`, `bias-is-not-noise`, `size-for-two-points`, `simulated-power`, `false-positives-by-count`, `design-effect`, `power-lost`, `visit-level-analysis`, `pairing-recovers-power`, `size-reached-on-day-nine`, `sample-ratio-check`, `one-empty-cell`, `what-the-fault-would-claim`, `estimate-and-interval`, `one-planned-look`, `regression-to-the-mean`, `wrong-unit-of-analysis`, among others). Breadcrumbs that gave an answer away were renamed (`simulated-power`, `size-reached-on-day-nine`, `size-for-two-points`, `differential-dropout`, `power-is-about-many-tests`, `regression-to-the-mean`, `bias-is-not-noise`).
- Changed: content slides reveal step by step and their speaker notes follow the presses; kickers name the idea instead of the lab step, and lab references moved to the notes.
- Changed: pointers to other courses left the slides and the labs: "Recall from DS-201" lines on both `next` slides, the DS-302 line of `one-planned-look` and the DS-201 callout of `false-win-table` are gone or in the notes; labs 2.2, 3.2, 3.3 and the pre-work no longer lean on DS-201 (one markdown line each, source and both notebooks; two in the pre-work).
- Changed, outside the slides: two checkpoint explanations no longer say "peeking" before it is taught (`check-stop-date`, `review-day2`); three practice-question texts avoid a later term (`q-prereg-05` and `q-metrics-21` say "detect" for power, `q-design-21` "even out" for balance); labs 1.2, 1.3 and 2.1 no longer name the false win, power and the power curve before their session (one markdown line each, source and both notebooks). Keys unchanged.
- Fixed, after an independent review of this pass: `planned-checks` introduces the chi-square test by name; on `three-designs`, `intention-to-treat` and `false-win-table` the first column (on `three-designs` the first two) is visible and each press reveals the answers of one row; the t-test recap carries no example; `not-worse-size` says "2.5% false-win rate" and "the squared minimum effect" in place of "one-sided" and δ²; C7 and C11 of `one-page-twelve-items` match `checklist.md` again; `peeking` names optional stopping on the slide; the notes of `two-ways-to-be-wrong` name Type I and Type II as statistics texts do, and three notes follow their presses more closely (`simulated-power`, `checks-before-result`, `analysis-plan`). Labs: the pre-work's closing line points to its solutions notebook, the lab 3.2 stretch explains the bootstrap interval in plain steps, and lab 2.1's closing line names the simulated power against sample size that the capstone asks for (one line each, source and both notebooks). One misconception of `q-size-03` says "spread" for variance. The README outcomes table now matches `course.json` for LO4 and LO5.
- Kept: slide ids, `data-lo`, checkpoint keys, measured numbers and the keys of every practice question; every teaching day stays at most 2,600 words on screen (day 3 came down from 2,817).

## 2027.3.1 (2026-12-15)

Source: an independent review of the 2027.3.0 alignment.

- Questions: the 47 earlier questions return to the practice pool (none repeats a deck checkpoint). Sixteen are retired because they repeat a new exam-style question or ask for simple recall: `q-design-02`, `q-prereg-02`, `q-prereg-06`, `q-prereg-07`, `q-prereg-08`, `q-size-02`, `q-size-05`, `q-size-09`, `q-size-11`, `q-not-worse-01`, `q-read-01`, `q-read-08`, `q-traps-01`, `q-traps-02`, `q-review-01`, `q-review-04`. Fourteen are rewritten as scenario questions with figures, four parallel options and an explanation of each wrong option, with the same outcome, slide and key: `q-design-03`, `q-design-04`, `q-prereg-01`, `q-prereg-04`, `q-prereg-09`, `q-size-03`, `q-size-06`, `q-size-08`, `q-size-10`, `q-read-02`, `q-read-06`, `q-traps-05`, `q-review-03`, `q-review-05`. The practice pool now has 47 questions.
- Fixed: `check-after-data` offered four ideas while its question said three.
- Fixed: `wrong-unit-of-analysis` said the page-level test had ten times the information; it has ten times the rows, and its standard error is too small.
- Fixed: the false-win notes give a 95% margin; the e-mail take-up figure is exact (1,014 of 4,492, nearly a quarter) on `guardrails-with-intervals` and in lab 3.2.
- Fixed: references to DS-201 and DS-302 name topics, not days or labs; the subgroup rule on `subgroups-with-care` no longer cites DS-201, which does not teach it; a stale note on `one-primary-metric` about twenty metrics on Day 3.
- Labs: the pre-work notebook names DS-201 topics; `labs/_tools/noninferiority.py` computes the figures of `q-power-23`, which replaces the retired `q-not-worse-01`.
- Questions, after a cold solve by a second reader: `q-read-06` states that the guardrail is judged on the 95% interval; `q-size-06` names the pre-registration; `q-review-05` says about 6,000 per arm.

## 2027.3.0 (2026-12-14)

Source: the alignment of the Data Science learning path (one owner per concept, exam-style practice, a common pace).

- Re-aimed: Day 3, session 1 is now "Missing units and analysis as assigned": differential dropout (`differential-dropout`, replacing `coin-was-fair`), analysis as assigned (intention to treat) with partial take-up (`intention-to-treat`, new), a new checkpoint `check-as-assigned` (replacing `check-failed-ratio`). The count check stays one planned check; DS-302 teaches the sample ratio mismatch test and A/A tests in depth.
- Re-aimed: Day 3, session 3 is now "False wins and regression to the mean": `regression-to-the-mean` and `where-regression-hides` replace `twenty-metrics` and `novelty-and-attrition`; many metrics are a recall of DS-201; novelty is a pointer to DS-302. The checkpoint `check-which-trap` now asks about regression to the mean.
- Labs: lab 3.1 "Who is missing, and what to analyse" adds take-up and the effect per holder reached, and a stretch on dropout at random; lab 3.3 "A thousand tests of nothing" replaces the twenty-metrics step with a regression-to-the-mean simulation. References, notebooks, solutions and the answer key rerun.
- Renamed: Day 2, session 1 is "Power and a not-worse margin". Outcomes LO4 and LO5 reworded to match.
- Pace: on-slide text cut on all three days (detail moved to the speaker notes); novelty on `outcome-window-and-novelty` reduced to one line.
- Questions: 16 exam-style practice questions added (`q-*-21` to `q-*-23`); the earlier short questions moved to the checkpoint pool; three removed with the sessions they served (`q-traps-03`, `q-traps-04`, `q-review-06`).

## 2027.2.0 (2026-11-24)

- Added: not-worse (non-inferiority) tests on Day 2, session 1: `not-worse-question`, `not-worse-four-results` and `not-worse-size`, with a parallel case on outdoor seating permits; a session outcome on fixing the margin in advance and sizing the test.
- Added: a second stretch in lab 2.1, sizing a test that shows a cheaper notice is not worse by more than 1 point and checking its power by simulation; its figures in the answer key.
- Added: one practice question on reading a not-worse result against its margin (`q-not-worse-01`).
- Added: `labs/_tools/noninferiority.py`, which computes the figures of the new slides and question.
- Tightened: `power-is-about-many-tests` and `size-is-an-estimate` (day 2).
