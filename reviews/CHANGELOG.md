# Changes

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
