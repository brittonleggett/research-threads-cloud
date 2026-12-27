# Positioning against Campbell, Pomerance, and Percival Carter: draft for Britton (2026-12-27)

AI-drafted (Claude Code), not reviewed. A proposal only: the manuscript, hypotheses, themes and design
are unchanged. **I read only the published abstract** (Crossref record; the publisher blocked automated
download). `TARIFF_PAPER/CLAUDE.md` says you have held the full text since 2026-09-15 and that it already
publishes this paper's **H2 main effect**, leaving **H3 (word vs. deed)** as the surviving contribution.
I rely on that note; please check the H3 wording below against your copy.

## Reference
Campbell, M. C., Pomerance, J., & Percival Carter, E. L. (2026). Painful prices: The moral harm model
of price fairness. *Journal of Consumer Research, 53*(3), 444-466. https://doi.org/10.1093/jcr/ucaf045
(Year unsettled: Crossref has online July 2025 and print October 2026; your held copy prints 2025.)

## What the abstract says
Price fairness judgments are moral judgments that come from inferred potential harm. Consumer
vulnerability, product welfare impact and firm price strategy (including costs) shape that harm.
Political orientation and inferred firm self-defense motives moderate the harm-fairness link, and
inferred firm motives influence fairness. Eight studies.

## What this means for the draft (my reading)
- **H2a/H2b:** per the project note, the H2 main effect is already published there. Present H2 as
  replication in a tariff setting.
- **H1a/H1b:** inferred motive is already in their model, so a reviewer may see these as expected too.
- **H3:** the abstract does not mention a stated cause and a costly restraint action substituting for
  each other. That does **not** show the paper says nothing about it. Check your full text.
- **Political orientation:** tariffs are politically charged and their model names orientation as a
  moderator. Consider measuring it in Study 2 as a control or exploratory moderator. It is cheap to
  add, but check the IRB package first.

## Candidate replacement for the contribution paragraph
> This paper makes three contributions. First, we examine how two cues a firm controls combine: what
> it says caused a price increase and what it does about the cost. Price-fairness research shows that
> costs and inferred motives shape fairness judgments (Campbell et al., 2026; Kahneman et al., 1986;
> Xia et al., 2004). Drawing on Kelley's (1972) discounting principle, we propose that the two cues
> can substitute for each other, so that a stated tariff attribution matters more when the firm
> passes the full cost to customers than when it absorbs part of it. Second, we build the
> experimental messages from a typology of messages firms actually used. Third, we treat tariff
> policy as a communication problem with consequences for trust and behavioral intentions.

## Candidate bridge sentences for the theory section (before H3)
> Recent work models price fairness as a moral judgment based on inferred harm, with inferred firm
> motives among the influences on that judgment (Campbell et al., 2026). We ask a narrower question:
> when a firm offers two cues about its motive, one verbal and one costly, does the second reduce
> what the first adds?

## The problem this exposes: H3 is likely underpowered
If H3 carries the paper, Study 2's planned N = 360-600 matters. Rough normal-approximation
calculation for the interaction on fairness, comparing explicit attribution with vague and silent
pooled, two-sided alpha .05, equal cells. The effect sizes are **assumed**, not estimated.

| Difference in the attribution effect (d), full pass-through minus absorption | Power at N=360 | Power at N=600 | N for 80% |
|---|---|---|---|
| 0.50 (e.g., .50 vs. 0) | .61 | .82 | about 565 |
| 0.25 (e.g., .50 vs. .25) | .20 | .30 | about 2,260 |

So the planned sample can detect H3 only if absorption nearly removes a medium-sized attribution
effect. A partial attenuation would probably be missed. PLS-SEM does not fix this.

**Options (your call):**
1. Keep 3x2 and run N of about 600, stating that only a large attenuation is detectable.
2. Cut to 2x2 (explicit vs. silent) and move "vague" elsewhere. N=600 then gives 150 per cell
   instead of 100. Power for d = .25 is still low (about .33).
3. Strengthen the manipulations and use the pretest to estimate the effects before fixing N.
4. Keep H3 as exploratory and rest the contribution on the grounded stimuli. This is a weaker paper.

My recommendation: option 3, then 1. Decide before preregistration or launch.

## Reference check done the same night
- Kahneman, Knetsch and Thaler (1986): no AER DOI record surfaced in one Crossref query (only book
  reprints). Not contradicted, not confirmed.
- **Dodds (2002), Marketing Bulletin:** not cited anywhere in the manuscript text, and I could not
  verify it (journal site returned 503). Suggest deleting it from the reference list.
- Bolton, Warlop and Alba (2003), JCR 29(4), 474-491: confirmed in Crossref. It is discussed in the H3
  text and its reference note, but has no entry of its own in the reference list. Add one.
