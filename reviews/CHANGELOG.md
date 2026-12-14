# Changes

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
