# 2026-12-30: Study 2 scoring and instrument check

AI-assisted (Claude Code). Compared the 09-11 / 12-29 Qualtrics imports, the builder, the 09-08 instruments document,
the 09-09 READY spec and the manuscript's Measures. Nothing was imported into Qualtrics.

## 1. Scoring direction (analysis instructions were wrong or incomplete)
- **Fairness:** "reverse-score item 2, then average" yields an UNFAIRNESS score (item 1: 7 = very unfair; reversed
  item 2: 7 = not fair). H1a/H2a signs would look flipped. Reverse item 1 instead.
- **Opportunism:** in the base build both items run high = benign. Reverse both (only opp_1 if opp_2 was flipped).
- **Purchase intention:** pi_1, pi_4, pi_5 run high = low intention, but the import's pi_23 ran the other way, so a raw
  or uniformly reversed average is wrong. The 09-08 document has pi_23 as agree -> disagree.
- Trust and WOM: score as entered.
- The 09-08 instruments document and READY spec carry the fairness wording. It is an analysis instruction, not anything
  a participant sees.
- `score_study2.py` applies the correct direction (checked on made-up rows only). It assumes recode values 1..7 in
  displayed order and matrix columns named as in its header.

## 2. Import problems, fixed in new copies
`Study2_Qualtrics_IMPORT_fixed_2026-12-30.txt` (and `OPTIONAL_v2_fixed`), built on the 12-29 silent fix:
- fair_2 showed participants "(Reverse-scored before averaging with the item above.)". Removed; ID now `fair_2`.
- pi_23 anchors now agree -> disagree, matching the 09-08 document and the other purchase items.
- If a survey is already built, make those two edits by hand. The builder script is unchanged.

## 3. Not fixed: needs Britton
**The vignettes name no product and show no price.** Purchase items ask about "this product" and "the price shown".
The 09-07 note says subjects "do see a specific price"; that is not true of any of the six cells (the May
`Tariff_Vignettes.docx` did have a backpack price). Options:
- A. Add one identical product and price line to all six cells. Cleanest fit; probably an IRB amendment.
- B. Reword the items around "products from Meridian Home". Departs from the verbatim scale; check IRB.
- C. Field as is and disclose. Items may confuse respondents.
My recommendation: A, decided before the pretest.

## 4. Fielding gaps to check
- No question or embedded field captures the Prolific ID, and the checklist has no completion-code redirect. Both are
  needed to approve and pay participants. Add `PROLIFIC_PID` as embedded data and a redirect; delete the ID column after
  payment, as the consent form promises.
- The consent form says about 15 minutes; the documents estimate 12 (Study 2) and 6-7 (pretest).
- `IRB-Application-Package-Tariff-Messaging-v2-DRAFT.docx` lists fairness as Xia, Monroe and Cox (2004), not Campbell.
  It is an August draft; check what the submitted PDF says.

## 5. Manuscript
`Tariff_Manuscript_Working_Draft_2026-12-30.md`: Measures corrected for scoring direction and updated to the five
purchase items (it still had the three-item Grewal text replaced on 09-07/08). Grewal (1998) removed from references.
