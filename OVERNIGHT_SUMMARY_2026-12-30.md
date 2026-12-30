# Overnight Summary - 2026-12-30

## Read this first (Tariff, before any pretest or survey launch)
1. **The vignettes name no product and show no price, but the purchase questions ask about "this product" at "the price
   shown".** My recommendation: add one identical product-and-price line to all six versions before the pretest
   (probably an IRB amendment). Your call.
2. **The scoring instructions would have flipped your results.** Following "reverse item 2" gives an unfairness score,
   so H1a and H2a would look backwards. Opportunism and purchase intention also had direction problems.
3. **Participants would have seen a researcher note** on a fairness question ("Reverse-scored before averaging...").

## What I did
- New import files to use: `TARIFF_PAPER/Study2_Qualtrics_IMPORT_fixed_2026-12-30.txt` (or the `OPTIONAL_v2_fixed` one).
  They include yesterday's vignette fix, drop the note, and make the purchase items run one direction. Not tested in
  Qualtrics.
- `TARIFF_PAPER/score_study2.py` scores an export in the right direction (tested on made-up rows only).
- `TARIFF_PAPER/Tariff_Manuscript_Working_Draft_2026-12-30.md`: Measures section corrected.
- Details: `TARIFF_PAPER/notes/2026-12-30-scoring-and-instrument-check.md`.

## Also check before fielding
The survey does not capture Prolific IDs or send people back with a completion code. Consent says 15 minutes; your
documents estimate 12.

## Open questions for you
- Product and price line: add it?
- Still open: which vignettes HSIRB has and whether it responded; courtesy closing; smallest H3 effect and sample size;
  whether the Oct 15 JCM submission went in.

## Not worked
Data Center, CCS, Flock, SpaceX, Meat. No watchlist item newly needed a recheck. No Phase 3 work.

Scouting idea added (does itemizing a data-center charge on power bills help or hurt fairness?).

Rows added: candidate_leads 0, watchlist 0 (an internal file check; no new leads or pending public items).
