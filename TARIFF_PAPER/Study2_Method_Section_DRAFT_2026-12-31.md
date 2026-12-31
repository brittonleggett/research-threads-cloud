# Study 2: Method (draft, 2026-12-31)

AI-drafted (Claude Code) from the 09-08 instruments document, the draft IRB package and the Qualtrics files.
Not reviewed by Britton. No data exist, so this is written as a plan. **[PENDING]** marks anything not settled.
The analysis plan is a proposal, not a decision.

## Design
Study 2 is a 3 (attribution frame: tariff-explicit, general-cost, silent) x 2 (cost response: full
pass-through, shared burden) between-subjects online experiment. Participants are randomly assigned to one of
six emails from a fictional retailer, Meridian Home. Attribution and cost-response wording were grounded in
the Study 1 typology.

## Participants
Adults (18 or older) living in the United States and fluent in English will be recruited through Prolific and
paid at a rate of about $12 per hour. The planned sample is 360 to 600. **[PENDING: final N. To detect the H3
interaction with 80% power (two-sided, alpha .05) takes about 565 people if the difference in attribution
effects is d = 0.50, 1,155 if 0.35, and 2,260 if 0.25 (normal approximation, explicit vs. the other two
pooled, before exclusions; see `notes/2026-12-29-stimuli-mismatch-and-pretest-limits.md`).]**
**[PENDING: HSIRB determination.]**

## Procedure
After consent and screening, participants read one email (page held for at least 10 seconds), answer three
manipulation checks, and then rate, in fixed order, price fairness, opportunism, trust, purchase intention and
word-of-mouth intention. Demographics (age, gender, income, education, shopping frequency, political
ideology) follow, then a debriefing that discloses the company is fictional. Estimated time is 12 minutes
**[PENDING: consent text says 15].**

## Stimuli
All versions share the opening line and subject line; wording is in the instruments document (Instrument 2).
A separate pretest (target N = 150-180) checks manipulation strength, message length, likability and realism
before the main study. **[PENDING: confirm the text matches the HSIRB submission; decide on a product-and-price
line and on the courtesy opening and closing that appear only in the silent versions.]**

## Measures
See the Measures section of `Tariff_Manuscript_Working_Draft_2026-12-31.md`.

## Manipulation and attention checks
The correct answer to the reason check depends on the cell: "tariffs" (tariff-explicit), "general rising
costs" (general-cost) and "no reason given" (silent). The cost-response check is "full amount" or "partial"
accordingly. Clarity of the stated reason is rated from 1 to 7.

## Proposed analysis plan (decide and preregister before launch)

**Exclusions.** Exclude only on criteria set before exposure or unaffected by it: eligibility, duplicate
responses, and the screener attention check. Keep participants who fail a manipulation check in the primary
analysis and report a second analysis without them. Dropping people for an answer given after treatment can
bias the comparison between conditions (Montgomery, Nyhan, & Torres, 2018).
**[PENDING: the attention-check rule (flag or exclude) is still undecided in the instrument spec.]**

**Coding the conditions.**

| Variable | Tariff-explicit | General-cost | Silent |
|---|---|---|---|
| C1: explicit vs. the other two | 2/3 | -1/3 | -1/3 |
| C2: general-cost vs. silent | 0 | 1/2 | -1/2 |

R = +1/2 for shared burden and -1/2 for full pass-through. Interaction terms are C1 x R and C2 x R.

| Hypothesis | Term | Predicted sign |
|---|---|---|
| H1a / H1b | C1 on fairness / opportunism | + / - |
| H2a / H2b | R on fairness / opportunism | + / - |
| H3 | C1 x R on fairness | - (explicit matters less under shared burden) |
| H4a / H4b | fairness / opportunism to trust | + / - |
| H5a / H5b | trust to purchase intention / word of mouth | + / + |

H1 is worded "explicit vs. vague or silent", so also report explicit vs. each one separately. C2 and C2 x R are
not hypothesized and are reported as exploratory.

**Model.** PLS-SEM, with C1, C2, R and the two products as single-indicator predictors; report unstandardized
effects for these coded variables. Bootstrap with 10,000 resamples and report confidence intervals for paths
and for the indirect effects (condition to fairness or opportunism to trust to intentions). Include direct
paths from the conditions to trust to see whether mediation is full or partial. As a check on H1 to H3, run a
3 x 2 ANOVA on the composite scores and report effect sizes with intervals.

**Measurement.** Report loadings, composite reliability, rho_A, AVE and HTMT. For the two-item fairness and
opportunism scales also report the Spearman-Brown coefficient (Eisinga, te Grotenhuis, & Pelzer, 2013).
Two risks to plan for: fairness and opportunism may not separate (HTMT of .85 or higher), and purchase
intention repeats "at the price shown". **[PENDING: decide now what you will do if HTMT fails.]**

## References added by this section (bibliographic details checked, full texts not read)
Eisinga, R., te Grotenhuis, M., & Pelzer, B. (2013). The reliability of a two-item scale: Pearson, Cronbach, or
Spearman-Brown? *International Journal of Public Health, 58*(4), 637-642. https://doi.org/10.1007/s00038-012-0416-3

Montgomery, J. M., Nyhan, B., & Torres, M. (2018). How conditioning on posttreatment variables can ruin your
experiment and what to do about it. *American Journal of Political Science, 62*(3), 760-775.
https://doi.org/10.1111/ajps.12357
