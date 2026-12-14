# %% [markdown]
# # Lab 3.1 · Who is missing, and what to analyse
#
# Day 3 · Session 1 (Missing units and analysis as assigned) · 25 min.
#
# The reminder test has run for 28 days. The messaging platform exports one row per notice with its arm and its outcome, and a colleague is about to compute the effect from it. Before anyone reads a result you run the checks the pre-registration promised: the counts and the balance of the arms. They fail. You find who is missing, show that they differ from the rest (differential dropout), and set three estimates side by side: the export's, the one as assigned (intention to treat), and the effect on the holders the reminder actually reached.
#
# **AI policy.** AI-tutor, hints only, for the dataframe code. The decision in step 5 is yours.
#
# **Reference state.** `data/notice_log.csv`, the platform's export, and `data/renewal_test.csv`, the test as assigned: 60,000 holders with the arm the seeded coin gave each. Nothing from another lab is needed.
#
# **Tasks**
# - [ ] 1 · Count the arms of the export (4')
# - [ ] 2 · A balance table of four covariates (5')
# - [ ] 3 · Locate the loss by channel and week (5')
# - [ ] 4 · Who is missing: compare with the test as assigned (5')
# - [ ] 5 · Three estimates: the export, as assigned, and per holder reached (6')
# - [ ] ✱ Stretch · Drop 1,014 reminder-arm holders at random instead: how much bias is left?

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-205.git"
    if not Path("/content/ds-205").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-205"], check=True)
    os.chdir("/content/ds-205/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("mashraq.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import numpy as np
import pandas as pd
from scipy import stats
import mashraq as U
print("mode:", U.MODE)

log = U.notice_log()
print(log.head(5).to_string(index=False))
print(f"\n{len(log):,} rows in the export")

# %% [markdown]
# ## 1 · Count the arms of the export (4')
#
# The coin was fair, so the two arms should be about equal. "About" has a test: a chi-square test of the two counts against a 50/50 split, which the pre-registration calls the sample ratio check and fails below p = 0.001. Here it is a first count; DS-302 makes it an automatic gate on every online test.
#
# ✏️ **Exercise** · Write `ratio_check(df)` returning `(n_control, n_reminder, p_value)`. Use `stats.chisquare([n_control, n_reminder])`, which tests against equal counts.

# %%
def ratio_check(df):
    # BEGIN SOLUTION
    n_c = int((df["arm"] == "control").sum())
    n_r = int((df["arm"] == "reminder").sum())
    return n_c, n_r, float(stats.chisquare([n_c, n_r]).pvalue)
    # END SOLUTION


# %%
try:
    n_c, n_r, p_ratio = ratio_check(log)
except NotImplementedError:
    n_c, n_r, p_ratio = U.reference("d3_1", "ratio")
U.keep("d3_1", "ratio", [n_c, n_r, p_ratio])
print(f"control {n_c:,}, reminder {n_r:,}: {n_r / (n_c + n_r):.2%} in the reminder arm; p = {p_ratio:.2g}")
print("sample ratio check:", "FAILED" if p_ratio < U.RATIO_ALPHA else "passed")
U.check(p_ratio < U.RATIO_ALPHA, "the export fails the sample ratio check: a fair coin does not lose a thousand holders from one arm")

# %% [markdown]
# **Look at.** 49.05% does not look alarming. With 59,000 rows it is: a fair coin lands that far from 50% a few times in a million. Something other than the coin decided who is in the export. Do not read the result until you know who is missing and why.

# %% [markdown]
# ## 2 · A balance table of four covariates (5')
#
# If rows are missing, are they a random handful or a particular kind of holder? Compare the arms on four traits fixed before the test: e-mail channel, business holder, prior lateness, tenure in years.

# %%
log["is_email"] = (log["channel"] == "email").astype(int)
log["is_business"] = (log["holder_type"] == "business").astype(int)
SHARES = ["is_email", "is_business", "prior_late"]

# %% [markdown]
# ✏️ **Exercise** · Write `balance(df)` returning a dictionary from covariate to `(control_value, reminder_value, p_value)`. For the three 0/1 covariates in `SHARES` use shares and `U.z_test(x1, n1, x2, n2)`. For `tenure_years` use means and `stats.ttest_ind(..., equal_var=False)`.

# %%
def balance(df):
    # BEGIN SOLUTION
    c, r = df[df["arm"] == "control"], df[df["arm"] == "reminder"]
    out = {}
    for col in SHARES:
        p = U.z_test(c[col].sum(), len(c), r[col].sum(), len(r))[2]
        out[col] = (float(c[col].mean()), float(r[col].mean()), float(p))
    t = stats.ttest_ind(c["tenure_years"], r["tenure_years"], equal_var=False)
    out["tenure_years"] = (float(c["tenure_years"].mean()), float(r["tenure_years"].mean()), float(t.pvalue))
    return out
    # END SOLUTION


# %%
try:
    bal = balance(log)
except NotImplementedError:
    bal = {k: tuple(v) for k, v in U.reference("d3_1", "balance").items()}
U.keep("d3_1", "balance", {k: list(v) for k, v in bal.items()})
U.table(["covariate", "control", "reminder", "p"], [[k, f"{a:.4f}", f"{b:.4f}", f"{p:.2g}"] for k, (a, b, p) in bal.items()])
U.check(bal["is_email"][2] < 0.001 and bal["is_email"][1] < bal["is_email"][0], "the reminder arm of the export has too few e-mail holders")
U.check(all(bal[k][2] > 0.001 for k in ("is_business", "prior_late", "tenure_years")), "the other three covariates are balanced")

# %% [markdown]
# **Look at.** One covariate is badly out of balance and it names a suspect. With four covariates, one p-value near 0.05 would mean little; this one is far beyond that.

# %% [markdown]
# ## 3 · Locate the loss by channel and week (5')
#
# ✏️ **Exercise** · Write `counts_by(df, cols)` returning a table with one row per combination of the columns in `cols`, and the columns `control`, `reminder` and `share_reminder`.

# %%
log["week"] = (log["test_day"] - 1) // 7 + 1


def counts_by(df, cols):
    # BEGIN SOLUTION
    t = df.groupby(cols + ["arm"]).size().unstack("arm", fill_value=0)
    t["share_reminder"] = t["reminder"] / (t["control"] + t["reminder"])
    return t[["control", "reminder", "share_reminder"]]
    # END SOLUTION


# %%
try:
    by_channel = counts_by(log, ["channel"])
    by_cell = counts_by(log, ["channel", "week"])
except NotImplementedError:
    by_cell = pd.DataFrame(U.reference("d3_1", "by_cell"))
    by_cell.index = pd.MultiIndex.from_tuples([tuple([k.split("|")[0], int(k.split("|")[1])]) for k in by_cell.index], names=["channel", "week"])
    by_channel = by_cell.groupby("channel")[["control", "reminder"]].sum()
    by_channel["share_reminder"] = by_channel["reminder"] / (by_channel["control"] + by_channel["reminder"])
U.keep("d3_1", "by_cell", {c: {f"{k[0]}|{k[1]}": float(v) for k, v in by_cell[c].items()} for c in by_cell})
print(by_channel.round(4).to_string())
print()
print(by_cell.round(4).to_string())
U.check(by_cell.loc[("email", 1), "reminder"] == 0, "in week 1 the export holds no reminder row for the e-mail channel")
U.check(abs(by_cell.loc[("sms", 1), "share_reminder"] - 0.5) < 0.02, "every other cell is close to 50/50")

# %% [markdown]
# **Look at.** One cell is empty. The platform team confirms it: in the first week the reminder job failed for e-mail, and the export lists a notice only when its arm's messages completed. Those holders got the standard notice and no reminder, and then vanished from the export.

# %% [markdown]
# ## 4 · Who is missing: compare with the test as assigned (5')
#
# The assignment was recorded before any message went out. `renewal_test.csv` has every holder the coin was tossed for, with the outcome from the permit register.
#
# ✏️ **Exercise** · Write `missing_rows(full, log)` returning the rows of `full` whose `notice_key` is not in `log`.

# %%
full = U.renewal_test()


def missing_rows(full, log):
    # BEGIN SOLUTION
    return full[~full["notice_key"].isin(log["notice_key"])]
    # END SOLUTION


# %%
try:
    miss = missing_rows(full, log)
    miss_summary = [len(miss), sorted(miss["arm"].unique()), sorted(miss["channel"].unique()), int(miss["test_day"].max()), float(miss["renewed_on_time"].mean())]
except NotImplementedError:
    miss_summary = U.reference("d3_1", "missing")
U.keep("d3_1", "missing", miss_summary)
n_miss, arms, channels, last_day, miss_rate = miss_summary
a_c, a_r = int((full["arm"] == "control").sum()), int((full["arm"] == "reminder").sum())
print(f"as assigned: {len(full):,} holders, control {a_c:,}, reminder {a_r:,}; ratio check p = {U.ratio_p(a_c, a_r):.2f}")
print(f"missing from the export: {n_miss:,} rows; arms {arms}; channels {channels}; last test day {last_day}")
print(f"on-time renewal among the missing holders: {miss_rate:.1%}; among all holders: {full['renewed_on_time'].mean():.1%}")
U.check(U.ratio_p(a_c, a_r) > 0.05, "the assignment itself passes the ratio check: the coin was fair")
U.check(arms == ["reminder"] and channels == ["email"] and last_day <= 7, "every missing row is a reminder-arm e-mail holder of the first week")

# %% [markdown]
# **Look at.** The randomisation worked. The export broke afterwards. And the missing holders are not typical: e-mail holders renew on time less often. Units lost after assignment from one arm, and unlike the rest, are called **differential dropout**. Removing them from one arm makes that arm look better.

# %% [markdown]
# ## 5 · Three estimates: the export, as assigned, and per holder reached (6')
#
# ✏️ **Exercise** · Write `effect(df)` returning the difference in on-time renewal, reminder minus control. Then compare the export with the test as assigned.

# %%
def effect(df):
    # BEGIN SOLUTION
    r = df.groupby("arm")["renewed_on_time"].mean()
    return float(r["reminder"] - r["control"])
    # END SOLUTION


# %%
try:
    e_log, e_full = effect(log), effect(full)
except NotImplementedError:
    e_log, e_full = U.reference("d3_1", "effects")
U.keep("d3_1", "effects", [e_log, e_full])
print(f"effect from the export:      {e_log * 100:+.2f} points")
print(f"effect as assigned:          {e_full * 100:+.2f} points")
print(f"the fault adds               {(e_log - e_full) * 100:+.2f} points to the reminder's credit")
U.check(e_log > e_full + 0.003, "the faulty export overstates the effect")

# %% [markdown]
# **What to analyse.** All 60,000 holders, in the arm the coin gave them, including the 1,014 whom the reminder never reached. That is "as assigned" on the pre-registration, also called **intention to treat**. It estimates the effect of *deciding to send* reminders through this platform, failures included, which is the decision the director faces. The tempting alternative, dropping the unreached holders (a per-protocol analysis), is what the export did by accident, and it is biased because the dropped holders differ from the rest.
#
# Not every holder in the reminder arm received a reminder: take-up was partial. Partial take-up dilutes the as-assigned effect. If the reminder cannot change anything for a holder it never reached, the effect on the holders it did reach is the as-assigned effect divided by the share reached.
#
# ✏️ **Exercise** · Write `per_reached(e_assigned, n_unreached, n_assigned)` returning the as-assigned effect divided by the take-up share `1 - n_unreached / n_assigned` of the reminder arm.

# %%
def per_reached(e_assigned, n_unreached, n_assigned):
    # BEGIN SOLUTION
    return e_assigned / (1 - n_unreached / n_assigned)
    # END SOLUTION


# %%
try:
    e_reached = per_reached(e_full, n_miss, a_r)
except NotImplementedError:
    e_reached = U.reference("d3_1", "reached")
U.keep("d3_1", "reached", e_reached)
take_up = 1 - n_miss / a_r
print(f"take-up in the reminder arm: {take_up:.1%} of {a_r:,} holders were reached")
print(f"as assigned (intention to treat): {e_full * 100:+.2f} points, the effect of deciding to send")
print(f"per holder reached:               {e_reached * 100:+.2f} points, if the reminder changes nothing for holders it never reached")
print(f"the export (unreached dropped):   {e_log * 100:+.2f} points, biased by who was dropped")
U.check(e_full < e_reached < e_log, "scaling by take-up moves the estimate a little; dropping the unreached moves it much more")

# %% [markdown]
# **Look at.** Dividing by the take-up corrects for dilution, and only for dilution. Dropping the unreached holders changes *who* is compared, and no division repairs that.

# %% [markdown]
# ## ✱ Stretch · Dropout at random against differential dropout
#
# Remove 1,014 holders chosen at random from the reminder arm of the assigned test, 200 times, and compute the effect each time. Compare the average with the effect as assigned and with the export's.

# %%
def stretch():
    # BEGIN SOLUTION
    gen = U.rng(41)
    reps = U.pick(200, 50)
    rem = np.flatnonzero((full["arm"] == "reminder").to_numpy())
    y = full["renewed_on_time"].to_numpy()
    is_rem = (full["arm"] == "reminder").to_numpy()
    ctrl = y[~is_rem].mean()
    est = []
    for _ in range(reps):
        keep_ = np.ones(len(full), bool)
        keep_[gen.choice(rem, n_miss, replace=False)] = False
        est.append(y[keep_ & is_rem].mean() - ctrl)
    mean_random = float(np.mean(est))
    print(f"random dropout of {n_miss:,}: {mean_random * 100:+.2f} points on average; as assigned {e_full * 100:+.2f}; the export {e_log * 100:+.2f}")
    # Random dropout costs a little precision and no bias; dropout tied to the outcome adds bias.
    return mean_random
    # END SOLUTION


try:
    U.keep("d3_1", "random_drop", stretch())
except NotImplementedError:
    print("✱ stretch not done")

# %%
U.note("Checked: the counts of the export (unequal) and of the assignment (equal); the balance of four covariates; who is missing.",
       f"Found: {n_miss:,} reminder-arm e-mail holders of week 1 are missing from the export, which adds {(e_log - e_full) * 100:.2f} points to the estimate. Take-up in the reminder arm was {take_up:.1%}.",
       "Not checked: whether outcomes in the permit register are complete for both arms. Ask the register's owner before the result note is signed.")

# %% [markdown]
# ## Checkpoint
#
# 1. The counts differ by "only one per cent". A colleague wants to read the result anyway. What do you answer?
#    <details><summary>Answer</summary>The size of the gap is not the point. A fair coin does not produce it, so something other than the coin removed units, and that something may be related to the outcome.</details>
# 2. A training offer reached 60% of the people it was offered to. The as-assigned effect is 3 points. What is the effect on the people who took it, and what must you assume?
#    <details><summary>Answer</summary>3 / 0.6 = 5 points, assuming the offer changes nothing for people who did not take it. The 3 points remain the effect of the decision to offer.</details>
# 3. The counts are equal. Is the test sound?
#    <details><summary>Answer</summary>Not necessarily. Equal counts do not prove that the right holders are in each arm or that outcomes were recorded alike. Look at who is missing, not only how many.</details>
#
# ## Carry forward
#
# Lab 3.2 analyses `renewal_test.csv`, the test as assigned. It does not need your result.
