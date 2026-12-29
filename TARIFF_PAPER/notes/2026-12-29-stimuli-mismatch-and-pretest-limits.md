# 2026-12-29: Stimuli version mismatch, what the pretest can and cannot do

AI-assisted (Claude Code). Nothing approved or locked was edited.

## 1. The Qualtrics import files hold the old "Silent" vignettes
The 2026-08-13 fix removed "what it now costs us" from Cells 5-6. Status of files in this repo:

| File | Cells 5-6 |
|---|---|
| Tariff_Data_Collection_Instruments_2026-09-08.docx | new (fixed) |
| Study2_Qualtrics_IMPORT_2026-09-11.txt | **old** |
| Study2_Qualtrics_IMPORT_OPTIONAL_v2_2026-11-20.txt | **old** |
| build_qualtrics_import.py, notes/build_irb_docx.py, notes/build_data_collection_instruments.py | old text present |
| IRB-Application-Package-Tariff-Messaging-v2-DRAFT.docx | **old** (the 08-13 note says it was regenerated) |

The import generator reads the 08-04 draft note's wording, which was never updated in place.

Made: `Study2_Qualtrics_IMPORT_silentfix_2026-12-29.txt` and
`Study2_Qualtrics_IMPORT_OPTIONAL_v2_silentfix_2026-12-29.txt`. Only the two Silent paragraphs differ (text from the
08-13 note). Untested in Qualtrics. If a survey was already built from an old file, edit the two vignette blocks by hand.

**Which text HSIRB has is not recorded in the repo.** Other versions here differ a lot:
`Tariff_Vignettes.docx` (May; backpack at $49.99 to $54.99) and
`MSU HSIRB Application_Revised 9-24_Leggett.docx` (dated inside 5/19/26; four conditions, N = 300).
Check the submitted PDF before fielding. Fielding text must match the approved text.

## 2. A second possible confound (in old and new wording)
Only Cells 5-6 have the courtesy opening ("We want to keep you informed...") and closing ("We appreciate your
continued business..."). So "silent vs. explicit" also compares warm with plain.
Option (needs your call and probably an IRB amendment): add the same closing to all six cells. Not applied.

## 3. Correction to the 12-27 recommendation
I recommended estimating H3 effects in the pretest before fixing N. That does not work:
- The pretest instrument has manipulation and confound checks only. It does not measure fairness.
- Even if fairness were added, at N = 150-180 the 95% margin on the H3 interaction is about d = +/-0.62 to +/-0.68.
  It cannot tell 0 from 0.25 from 0.50.

Instead: pick the smallest H3 effect worth detecting and size Study 2 for it.

| H3 effect (d difference) | N for 80% power, two-sided | N, one-sided (directional, preregistered) |
|---|---|---|
| 0.50 | about 565 | about 445 |
| 0.35 | about 1,155 | about 910 |
| 0.25 | about 2,260 | about 1,780 |

Normal approximation, equal cells, explicit vs. the other two pooled, alpha .05, before exclusions. Checked by simulation.

Also: "no significant difference across the six cells" at 25-30 per cell is weak evidence of no confound (roughly
50% power to detect d = 0.5 between two cells). Compare by factor level and report effect sizes with intervals.

## 4. References
- Kahneman, Knetsch and Thaler (1986), AER 76(4), 728-741: confirmed on RePEc https://ideas.repec.org/a/aea/aecrev/v76y1986i4p728-41.html
- Brehm (1966), Academic Press: consistent across secondary listings (search summary).
- Kelley (1972) chapter: not rechecked (the manuscript entry records an earlier 09-10 check).

## Related literature seen (search summaries only, not read)
- EJM, price letters and framing: https://www.emerald.com/insight/content/doi/10.1108/EJM-05-2022-0345/full/html
- Damavandi, Antia and Kopalle field experiment on price-increase justifications:
  https://haslam.utk.edu/news/ut-haslam-researcher-finds-messaging-matters-in-price-increase-notifications/
