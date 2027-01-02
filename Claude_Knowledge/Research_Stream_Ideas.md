# Research Stream Ideas — Scouting Log

Running file, append-only, dated entries. Per the nightly-rotation convention in the root
`README.md`: this is scouting, not commitment. Nothing here should turn into a built corpus or
locked design without Britton greenlighting it first.

**Recovery note (2026-08-13):** the two nightly-routine runs that generated these ideas both
lost their full write-ups when their containers couldn't push (see `OVERNIGHT_SUMMARY_2026-08-13.md`
for the full story). These are one-line recreations of the ideas themselves, not the original
fuller reasoning/sourcing behind each — treat as titles to revisit, not fleshed-out proposals.

## 2026-08-13 — from the 1:07am run

1. **Ratepayer cost-shifting fairness** — Louisiana's data-center power buildout, looked at
   through who bears the cost (ratepayers vs. data-center operators), distinct from
   DATA_CENTER_PAPER's existing backlash/opposition angle.
2. **Tariff-driven brand/private-label switching** — a consumer-response angle adjacent to but
   distinct from the existing Tariff Paper studies.

## 2026-08-13 — from the afternoon test run

3. **LNG-terminal community opposition (Cameron Parish, LA)** — same real-world-grounded logic
   as the Data Center paper, different infrastructure type.
4. **AI-assisted research workflows as a methods paper in its own right** — a possible
   standalone contribution documenting the AI-assisted thematic-analysis method itself, rather
   than just using it as a tool within the substantive papers.

## 2026-08-14 — fleshing out two of the above with real evidence (WebSearch this session; WebFetch
was network-blocked all session, so nothing below is a directly-fetched primary source — treat
sourcing as leads to verify, same caveat as the TARIFF_PAPER notes from tonight)

### 1a. Ratepayer cost-shifting fairness (Louisiana data centers) — now has real, current material
- **Gap/question:** who bears the cost of data-center-driven grid buildout — ratepayers vs.
  operators — and how do Louisianans perceive the fairness of that allocation, distinct from
  DATA_CENTER_PAPER's opposition/backlash framing (which is about resistance to the facilities
  existing at all, not about who pays for the grid).
- **Why tractable soon:** this is an *active, unresolved* policy fight, not a retrospective one —
  a Union of Concerned Scientists report (April 2026) projects data centers could add up to $26B
  in wholesale electricity costs and $90B in health/climate damages over 15 years; Gov. Landry
  signed an executive order in June 2026 explicitly aimed at protecting ratepayers from
  data-center costs, but UCS's follow-up coverage argues Louisiana's actual PSC policy still
  allows more cost pass-through, not less. There's a concrete example to anchor coding: Meta's
  Richland Parish deal has Meta paying for turbines but Entergy customers absorbing $550M in
  transmission-line costs. This is a live fairness controversy with a policy body (LPSC) actively
  deciding, which is a strong hook for a marketing/public-policy framing right now.
- **Rough method sketch:** likely the same Study1 (AI-assisted thematic analysis of public
  discourse/comment) → Study2 (PLS-SEM survey, perceived fairness/distributive justice as
  mediator) template already used across the three existing papers. Corpus candidates: LPSC
  docket comments, news coverage (nola.com, Louisiana Illuminator, The Lens, AAE Alliance for
  Affordable Energy), the UCS report itself as a framing/statistics source (not corpus).
- **Target venue:** Journal of Public Policy & Marketing (same as DATA_CENTER_PAPER's current
  leading candidate) — could be a companion piece or, if Britton wants separation, Journal of
  Consumer Affairs given the ratepayer/consumer-protection angle.
- Leads (unverified, WebSearch only): [UCS report coverage, The Lens](https://thelensnola.org/2026/04/21/louisiana-data-centers-energy-costs-ai-electricity-bills/), [Louisiana Illuminator — Landry order](https://lailluminator.com/2026/06/26/landry-order-data-power/), [nola.com — Entergy $30B grid expansion](https://www.nola.com/news/entergy-growth-ratepayer-cost-data-center/article_1c99dffb-a2b1-4230-a467-e9c6c2fc70d6.amp.html), [UCS blog — LPSC policy critique](https://blog.ucs.org/paul-arbaje/louisianas-new-policy-allows-even-more-data-center-costs-to-be-passed-to-ratepayers/)

### 2a. Tariff-driven brand/private-label switching — now has survey-level evidence to point to
- **Gap/question:** does tariff-attributed (vs. generic inflation-attributed) price framing
  specifically accelerate private-label switching, and does that effect persist after tariffs
  ease — i.e., is tariff messaging creating a *sticky* behavioral shift rather than a temporary
  one? This sits naturally alongside TARIFF_PAPER's existing causation-attribution focus (how
  companies frame *why* prices rose) but asks the consumer-response question TARIFF_PAPER's
  current design doesn't: does the causation frame change switching behavior, not just attitudes.
- **Why tractable soon:** search surfaced a 2026 survey finding 60% of U.S. consumers say
  they'd stop buying a favorite brand over tariff-driven price increases, and 48% would consider
  switching to private label — plus industry reporting (Circana, Simon-Kucher) describing this
  private-label shift as "sticking" rather than reverting, which is exactly the kind of
  persistence claim that's testable and citable. eMarketer's framing ("tariffs will shape
  consumer behavior long after policy shifts fade") is a good literature-anchor phrase to check
  against primary eMarketer content once fetching works again.
- **Rough method sketch:** experimental (vignette) design fits better than TA here — manipulate
  cause-attribution framing (tariff-specific vs. generic "rising costs") in a mock price-increase
  scenario, measure brand-switching intention/private-label consideration, test a
  perceived-fairness or perceived-permanence mediator. Could reuse TARIFF_PAPER's Study 2
  instrument-design infrastructure (see `notes/2026-08-04-full-instrument-assembly.md`) as a
  starting point rather than building from scratch.
- **Target venue:** Journal of Consumer Marketing or Journal of Retailing — a genuinely distinct
  paper from TARIFF_PAPER's current JCM submission (different DV, experimental not TA-based), not
  a competing use of the same design.
- Leads (unverified, WebSearch only): [Statista — brand-purchase change due to tariffs](https://www.statista.com/statistics/1560133/brand-purchase-change-due-to-tariffs-price-hike-us/), [Circana — private label trends](https://www.circana.com/post/4-consumer-trends-shaping-the-future-of-private-label), [eMarketer — tariffs and long-term consumer behavior](https://www.emarketer.com/content/tariffs-will-shape-consumer-behavior-long-after-policy-shifts-fade), [Orchard Insights](https://hello.orchard-insights.com/blog/how-inflation-and-tariffs-are-reshaping-consumer-choices)

Both of these are still proposals, not commitments — flagging for Britton to greenlight, per
standing rule. Neither has a corpus, survey, or design built yet.

## 2026-08-15 — fleshing out idea #3 (LNG-terminal opposition, Cameron Parish) with real
evidence (WebSearch this session; WebFetch was `EGRESS_BLOCKED` again tonight — third
consecutive session, see this date's TARIFF/DATA_CENTER notes and the summary for the
same caveat — treat sourcing as leads to verify, not primary-source-confirmed)

### 3a. LNG-terminal community opposition (Cameron Parish, LA) — now has real, current material
- **Gap/question:** how do Cameron Parish residents and advocacy groups frame opposition to
  the parish's LNG export buildout (six projects proposed/approved/operating), and does that
  framing pattern-match the same justice/procedural-exclusion/infrastructure-strain themes
  already emerging in DATA_CENTER_PAPER's corpus, or produce a distinct typology specific to
  heavy industrial/energy-export infrastructure vs. data centers.
- **Why tractable soon:** this is live, not retrospective — a Delfin LNG pipeline rupture
  released 56 million cubic feet of gas (ignited, ejected pipe fragments) this year; Venture
  Global is seeking a permit to discharge Calcasieu Pass 2 wastewater into the Calcasieu Ship
  Channel over resident objection; Venture Global separately sought a two-year closure of a
  local road for construction, drawing opposition over traffic/emergency-response strain on a
  two-lane highway; a judge ruled a Commonwealth LNG permit ignored potential climate impacts;
  Commonwealth LNG's contested permit is now in a public-comment period despite ongoing legal
  challenges. Existing long-form journalism already exists to mine (Louisiana Illuminator's
  "What Happened When an LNG Giant Came to Town," also republished at Inside Climate News;
  The Lens's "Cameron Parish is a constant warning, not an exception") — meaning a corpus for
  this could be built relatively fast if greenlit, since the deep-dive sourcing legwork is
  partly already done by others.
- **Rough method sketch:** same Study 1 (AI-assisted netnography/discourse analysis) → Study 2
  (PLS-SEM) template as the other three papers. Corpus candidates: the Illuminator/Inside
  Climate News/The Lens long-form pieces, Commonwealth LNG public-comment docket entries once
  that period is public, wastewater-discharge-permit comment record. Natural theory overlap
  with DATA_CENTER_PAPER's candidate frames (procedural justice, distributive/environmental
  justice, infrastructure strain) — worth explicitly deciding whether this is a fourth
  standalone paper or a comparative extension within DATA_CENTER_PAPER (energy-export
  infrastructure vs. AI infrastructure, same opposition grammar or not) rather than building
  it as a fully separate thread by default.
- **Target venue:** same candidates as DATA_CENTER_PAPER (Journal of Public Policy &
  Marketing) given the shared infrastructure-controversy angle, or an energy-policy-adjacent
  outlet if Britton wants it kept separate from the data-center thread specifically.
- Leads (unverified, WebSearch only): [Louisiana Illuminator — "What Happened When an LNG Giant Came to Town"](https://lailluminator.com/2026/07/05/venture-global-3/), [Inside Climate News — same piece, syndicated](https://insideclimatenews.org/news/28062026/venture-global-lng-terminals-in-cameron-louisiana/), [The Lens — Cameron Parish as warning](https://thelensnola.org/2026/02/26/dying-tired-communities-cameron-parish-is-a-constant-warning-not-an-exception-to-the-dangers-of-lng/), [Louisiana Illuminator — wastewater discharge fight](https://lailluminator.com/2026/06/03/lng-wastewater/), [Louisiana Illuminator — Commonwealth LNG reapproval](https://lailluminator.com/2025/12/04/commonwealth-lng/), [American Press — Commonwealth LNG public comment](https://americanpress.com/2026/07/08/public-comment-begins-for-contested-commonwealth-lng-permit/)

Still a proposal only, per standing rule — nothing built, nothing committed to. Idea #4
(AI-assisted-research-workflows methods paper) remains an unfleshed one-line title from
2026-08-13 — not reached tonight, next in the scouting queue.

## 2026-08-16 — fleshing out idea #4 (AI-assisted research workflows methods paper) (WebSearch
this session; WebFetch tested against `www.dce.louisiana.gov` and returned `EGRESS_BLOCKED`
again — fifth consecutive session across the repo's notes counting tonight's CCS_PAPER check;
a direct Bash `curl` fallback also failed with a proxy 403, so this is session-wide network
egress, not a WebFetch-specific limit. Below is WebSearch-summarized, leads not primary-verified.)

### 4a. Not "does AI help thematic analysis" (saturated) — "autonomous scheduled agents as
qualitative-research infrastructure, with human-gated interpretive authority" (open)
- **Gap/question:** the existing AI-assisted-TA literature (see
  `Claude_Knowledge/AI_Thematic_Analysis_Reading_List.csv` — GAATA/Jayawardene & Ewing 2026,
  Epp & Humphreys 2025, Lazarus et al. 2026, a dozen others) is uniformly about a researcher
  sitting down with an LLM chat interface for a bounded coding session. None of it documents
  what this repo's own nightly-rotation setup actually is: a *scheduled, autonomous* agent that
  runs unattended overnight across *multiple concurrent research projects*, with no per-run
  human prompting, whose outputs are version-controlled (git commits as a literal, timestamped
  audit trail of every AI-authored change) and whose interpretive authority is explicitly and
  structurally bounded (Phase 3 theme-finalization is coded as off-limits in this repo's own
  README, not just a norm the researcher tries to remember). That's a different object than
  "I used ChatGPT to help code my interviews" — it's an operations/infrastructure question:
  what does it take to run AI-assisted qualitative research *as an unattended pipeline* across
  a real, live multi-study program, and what governance does that require that a single-session
  tool doesn't?
- **Why tractable soon, and genuinely self-evidenced:** this project has real data most authors
  attempting this paper would have to construct artificially. As of tonight there are 4 nightly
  `OVERNIGHT_SUMMARY_*.md` files, per-project dated `notes/` directories, and a git history
  spanning multiple weeks across three simultaneous qualitative-coding projects (TARIFF, DATA
  CENTER, CCS) — a naturally-occurring case study, not a designed experiment, which is honest
  framing for a methods/reflexivity piece rather than a validation study. Concrete material
  already sitting in this repo's own history that a paper could analyze directly: (1) a documented
  failure-recovery incident (`c5ab89b "Manually recover stranded 2026-08-13 nightly-run work"`)
  showing what breaks when unattended runs fail partway and how provenance let it be reconstructed;
  (2) a documented tooling-outage pattern (WebFetch egress-blocked five sessions running, each one
  logged with its exact failure mode rather than silently worked around) — a real example of a
  system transparently reporting its own degraded-confidence state instead of masking it;
  (3) the rotation logic itself (priority-queue-across-projects, "recheck actual state rather than
  mechanical order") as a designed policy for resource allocation across a multi-study program,
  something individual-session AI-TA papers don't need to solve at all.
  A quick check tonight (WebSearch) confirms this angle isn't already claimed: the closest existing
  work is either single-session AI-assisted-TA validation (the whole Tier 1-5 reading list) or
  autonomous-agent-for-research papers in *quantitative*/computational science (e.g., an ML-research
  agent pipeline documenting failure modes, a physics corpus-to-manuscript pipeline) — none framed
  around *interpretivist, human-gatekept* qualitative social-science work specifically. That's the
  open seam.
- **Rough method sketch:** likely an autoethnographic/reflexive methods paper (the researcher
  studying his own AI-research infrastructure), not a between-subjects validation study — closer
  in genre to Paulus, Lester & Davis 2026's discourse-analysis-of-the-field piece (already in the
  reading list) than to GAATA's accuracy-benchmarking design. Candidate structure: (1) describe the
  pipeline and its governance rules as a case; (2) systematically code the repo's own git history
  and nightly summaries as data — what kinds of errors occurred, what the human-gate (Phase 3,
  judgment-call flagging) actually caught vs. missed, how tooling failures were surfaced vs.
  silently absorbed; (3) discuss implications for qualitative-research trustworthiness criteria
  (dependability, confirmability — same five criteria from Lazarus et al. 2026) when the "who did
  this coding pass" question includes an unattended, scheduled process rather than only a present
  researcher.
- **Target venue:** *International Journal of Qualitative Methods* (where much of the existing
  reading list already sits — Lazarus, Xu, Misra et al., Cheah, Naeem et al.) is the natural fit
  given the field's own venue; *Organizational Research Methods* or *AI & Society* (companion to
  Paulus, Lester & Davis 2026) are plausible alternates if the framing leans more toward
  research-operations/governance than qualitative-methods-specifically.
- **Honest caveat, not a decision:** this paper is *about* Britton's own workflow and this repo's
  own history — meaning it would require him to decide how much of the actual pipeline/process
  (not the underlying substantive research, which stays untouched) he's comfortable describing in
  a public methods paper, and there's a bootstrapping question (is 2-3 weeks of one researcher's
  pipeline history enough of a "case" to publish, or does it need more runtime first). Flagging
  both for Britton rather than assuming either answer. Proposal only, nothing built.
- Leads (unverified, WebSearch only): [Jayawardene & Ewing 2026, GAATA](https://journals.sagepub.com/doi/10.1177/14707853251405043), [autonomous ML-research-agent failure modes survey](https://arxiv.org/pdf/2607.02329) (computational-science analog, not qualitative), [PaperClaw — agentic research with human-in-the-loop refinement](https://arxiv.org/pdf/2606.22610) (same computational-science-not-qualitative caveat)

## 2026-08-20 — nightly scouting run (WebSearch this session; WebFetch tested against
`lailluminator.com` and returned `EGRESS_BLOCKED` again — same network-wide egress-proxy failure
mode logged every session since 08-13. Below is WebSearch-summarized, leads not primary-verified.)

### 5. Louisiana's nuclear fuel-cycle buildout — a new, distinct energy-siting-opposition object
(not a data-center restatement)
- **Gap/question:** in July 2026 the U.S. Department of Energy shortlisted Louisiana (one of five
  states) for a federal "Nuclear Lifecycle Innovation Campus," and the state's own pitch proposes
  three geographically distinct hubs: Baton Rouge (uranium enrichment, leveraging existing
  petrochemical/LSU infrastructure), Northwest Louisiana (SMR/microreactor deployment, explicitly
  to power data centers), and Port Fourchon (a research station exploring offshore salt-dome
  storage of high-level nuclear waste under the Gulf of Mexico). This is a materially different
  opposition object from DATA_CENTER_PAPER's facility-siting fights or CCS_PAPER's underground-
  injection framing: it bundles three infrastructure types with three different risk-perception
  logics (industrial enrichment, reactor siting, waste storage) under one federal selection, and
  the waste-storage piece specifically revives a *dormant, previously-settled* controversy — Bayou
  Corne's 2012 salt-dome sinkhole disaster — that Louisiana law (RS 30:2117) currently addresses by
  banning radioactive waste in *state-territory* salt domes, with the federal-waters siting at Port
  Fourchon read by advocates as an explicit loophole around that state law. That "state law says no,
  offshore siting routes around it" framing is a sharper procedural-legitimacy hook than most of
  the existing corpus has.
- **Why tractable soon:** live and moving fast, not retrospective — federal MOU announced Jul 29
  2026; the Louisiana Public Service Commission is separately voting Sept 16 2026 on a "nuclear
  tariff" (a 20-cent/month fee on Entergy Louisiana/Cleco/SWEPCO bills to fund SMR feasibility
  studies), which Commissioner Davante Lewis has already publicly objected to on cost-shifting
  grounds ("utility companies should pay for their own research") — a live vote with a fixed date
  gives this a natural before/after data point. Jackson Voss of the Alliance for Affordable Energy
  (the same advocacy group already sourced in this file's 1a entry) is on record specifically
  invoking Bayou Corne on the waste-storage piece, meaning the opposition-actor network is already
  partly the same one Britton's Data Center/ratepayer work tracks — a low-cost extension, not a
  cold start. Note the tariff-funding mechanism overlaps with 1a's ratepayer-fairness framing, but
  the siting/waste-storage risk-perception piece is genuinely new territory 1a doesn't cover.
- **Rough method sketch:** Study 1 (AI-assisted thematic analysis) of LPSC docket comments on the
  nuclear tariff proceeding, Bayou Corne-referencing public comment/news discourse, and DOE
  campus-selection coverage; Study 2 (PLS-SEM) candidate chain: risk-perception/trust-in-regulator
  as mediator between siting-transparency (procedural justice) and opposition intention, with
  prior-disaster salience (Bayou Corne recall) as a plausible moderator — fits Britton's standard
  mediated-antecedent → psychological-mediator → outcome template directly.
- **Target venue:** Journal of Public Policy & Marketing (same candidate as Data Center/CCS) given
  the shared regulatory-body-as-central-actor framing, or Energy Research & Social Science if
  Britton wants it positioned as energy-policy rather than marketing-adjacent.
- Leads (unverified, WebSearch only): [Louisiana Illuminator — feds pick Louisiana for nuclear campus](https://lailluminator.com/2026/07/29/louisiana-nuclear-campus/), [KPLC — state responds to nuclear waste disposal concerns](https://www.kplctv.com/2026/07/30/state-responds-concerns-over-nuclear-waste-disposal-plan/), [Louisiana Illuminator — "nuclear tariff" on power bills](https://lailluminator.com/2026/08/13/nuclear-tariff/), [Yahoo News — Louisiana wants to store nuclear waste under Gulf of Mexico](https://www.yahoo.com/news/politics/articles/louisiana-wants-store-nuclear-waste-003044072.html), [RS 30:2117 — LA law banning radioactive waste in salt domes](https://law.justia.com/codes/louisiana/revised-statutes/title-30/rs-30-2117/)

### 6. Agentic AI commerce delegation — a new consumer-marketing-behavior chain, not a restatement
of the tariff/private-label idea (2a)
- **Gap/question:** as AI shopping agents move from product-research assistants to agents capable
  of executing purchases, 2026 industry surveys show a sharp split between *researching* and
  *delegating*: consumers report surprisingly high trust in AI agents generally (Accenture's 2026
  Consumer Pulse, n=25,590 across 16 countries, found 74% would trust a personal AI agent more than
  their best friend to make a purchase for them) but sharply constrain what they'll actually hand
  over — only 32% would let an agent choose within a set budget/brand, just 9% are open to fully
  autonomous purchasing including payment. Accenture frames this as a "delegation dial" that varies
  by product category and stakes, not a single trust construct. That gap between stated general
  trust and category-specific delegation willingness is exactly the kind of construct a mediation
  model is built for, and it's currently unclaimed academically: a search for PLS-SEM or other
  academic treatments of AI-agent purchase delegation turned up only industry/consultancy reports
  (Accenture, McKinsey, Checkout.com, Alchemer) — no peer-reviewed marketing paper yet modeling
  delegation willingness as an outcome with trust/perceived-risk as mediators.
- **Why tractable soon:** the surveys are recent (Accenture's report published Jun 2026, an
  Alchemer 2026 retail report separately found "AI adoption outpaces consumer trust," and 86% of
  U.S. online shoppers who used AI for product research say they still verify the AI's
  recommendation elsewhere before buying) — meaning there's already a public evidence base to build
  a lit review and hypotheses from even before Britton runs his own instrument, and the topic is
  moving fast enough that a paper submitted in the next few months would be genuinely current rather
  than late to the conversation.
- **Rough method sketch:** experimental/survey design closer to 2a's sketch than to the TA-based
  papers — manipulate agent type (fully autonomous vs. confirm-before-purchase vs. research-only)
  and/or product category (low-stakes/routine vs. high-stakes/considered purchase) in a vignette,
  measure delegation willingness as the outcome, with perceived trust and perceived risk/loss-of-
  control as competing or serial mediators, transparency/override-ability as a plausible moderator
  (Accenture's own data flags override options and permission granularity as trust conditions).
  PLS-SEM fits directly if run as a survey-based model instead of a vignette experiment.
- **Target venue:** Journal of Consumer Marketing or Journal of Retailing and Consumer Services —
  genuinely distinct from both TARIFF_PAPER and 2a (different antecedent entirely: agent-type/
  category, not tariff-attribution framing), so not a competing use of the same design.
- Leads (unverified, WebSearch only): [Accenture — consumers show growing trust in AI shopping agents](https://www.artificialintelligence-news.com/news/ai-shopping-agents-consumer-trust-accenture-report/), [Checkout.com — consumer demand for AI shopping vs. trust catching up](https://www.checkout.com/newsroom/consumer-demand-for-ai-shopping-is-forming-fast-but-trust-for-agentic-commerce-is-still-catching-up), [Alchemer — 2026 Retail Report: AI adoption outpaces consumer trust](https://www.alchemer.com/resources/benchmark-report/2026-retail-report-ai/), [Chain Store Age — Accenture: customers trust AI agents to perform these tasks](https://chainstoreage.com/accenture-customers-trust-ai-agents-perform-these-tasks-them)

Both proposals only, per standing rule — nothing built, nothing committed to. Note: real-time
crime center (RTCC) expansion was also searched tonight as a candidate new Louisiana-surveillance
angle (Ouachita Parish, Lafayette Parish, Baton Rouge, New Orleans all now running RTCCs bundling
ALPR with broader camera networks), but this reads as corpus-extension material for the already-
active FLOCK_CAMERAS_PAPER rather than a distinct new paper idea, so it wasn't written up as a
standalone entry here — flagging for whoever next works FLOCK_CAMERAS_PAPER instead.

## 2026-08-21 — nightly scouting run (WebSearch this session; WebFetch confirmed `EGRESS_BLOCKED`
again tonight — 10th straight session with this failure mode. Below is entirely WebSearch-
summarized, leads not primary-verified.)

### 7. Tariff-surcharge non-reversal after the Supreme Court's IEEPA ruling — perceived corporate
opportunism as a trust-erosion mechanism (new, well-evidenced, distinct from both TARIFF_PAPER's
Study 1 and idea 2a)
- **Gap/question:** the Supreme Court struck down Trump's IEEPA-based tariffs 6-3 on Feb 20 2026
  (Roberts writing, Gorsuch/Barrett joining in full, Sotomayor/Kagan/Jackson in part; Thomas/
  Kavanaugh/Alito dissenting); all IEEPA tariffs terminated Feb 24 2026, and the Court of
  International Trade ordered CBP on Mar 4 2026 to liquidate/re-liquidate entries without the now-
  illegal duties, opening ~$166B in refund claims from 330,000+ companies. That created a clean,
  real natural experiment TARIFF_PAPER's existing design doesn't use: companies had spent a year-plus
  telling consumers tariffs were *why* prices rose (the causal-attribution framing TARIFF_PAPER's
  Study 1 already codes); now the stated cause is legally gone, and reporting through mid-2026 (a
  Modern Retail piece specifically headlined "online merchants aren't lowering prices despite Supreme
  Court ruling," a Forbes/Danziger piece titled "Consumers Won't See Tariff Refunds") confirms most
  retailers simply didn't roll prices back. That's a distinct question from both existing entries:
  not "how do companies frame the cause of a price increase" (TARIFF_PAPER Study 1) and not "does
  tariff-attributed framing accelerate switching" (idea 2a) — this is "what happens to trust/loyalty
  when the stated justification is publicly invalidated and the price doesn't move," a broken-promise/
  attribution-of-blame dynamic with its own literature hook (asymmetric "rockets and feathers"
  pricing — well-established in economics, prices rise fast and fall slow — but with no marketing-
  journal PLS-SEM treatment found tying it to this specific 2026 event).
- **Why tractable soon:** the natural experiment has fixed, verifiable dates (Feb 20/24, Mar 4 2026)
  and is still live as of this search — meaning a survey or vignette fielded now captures salient,
  current behavior rather than recalled or hypothetical scenarios. Industry commentary is already
  using almost exactly the attribution-theory framing a mediator model would need: one piece states
  plainly that "without transparency, consumers will interpret price increases as retailer
  opportunism," and that consumers "may assume companies kept the benefit if they believe tariffs
  fell and prices did not" — that's the perceived-opportunism mediator, industry-observed but not yet
  academically modeled. Separately, a Statista-sourced 2026 stat (60% of US consumers say they'd stop
  buying a favorite brand over tariff-driven price hikes, 53% would switch to generic) and a
  RetailWire piece (85% of consumers believe brands use inflation as a "scapegoat" for price hikes)
  give a lit-review base to build from immediately. A WebSearch check for an existing PLS-SEM or
  academic marketing study on tariff-surcharge non-reversal / post-ruling price stickiness came back
  empty — only consultancy pulse reports (Simon-Kucher, PIIE) and news coverage, no peer-reviewed
  treatment, which given how recent the ruling is (six months old) reads as genuinely open rather than
  a search-quality artifact.
- **Rough method sketch:** fits Britton's antecedent→mediator→outcome template directly. Antecedent:
  price non-reversal / awareness that the stated tariff justification was legally invalidated
  (measured as an individual-difference variable in a survey design, or manipulated as
  rolled-back-vs-not in a vignette experiment). Mediator: perceived corporate opportunism/attribution
  of blame (adaptable from attribution-theory scales already likely reviewed for TARIFF_PAPER).
  Outcome: trust erosion, boycott intention, negative WOM. Plausible moderator: price transparency
  (whether the retailer itemized a "tariff surcharge" line vs. folded it into list price — Amazon-
  seller and DTC-brand behavior reportedly varies here) or political attentiveness/awareness of the
  ruling itself. Survey-based PLS-SEM is the more natural fit than a full experiment given the need to
  measure real awareness of a real event rather than induce it artificially.
- **Target venue:** Journal of Consumer Marketing — same target as TARIFF_PAPER's main paper, and this
  reads as a natural companion/follow-on piece rather than a competing use of the same corpus (different
  DV, post-ruling timeframe, trust/attribution focus vs. TA-based messaging-framing focus). Journal of
  Public Policy & Marketing is a plausible alternate given the live price-gouging political salience
  (Warren/DeLauro FTC letters already treat this as a policy question, not just a marketing one).
- Leads (unverified, WebSearch only): [WilmerHale — Supreme Court strikes down IEEPA tariffs](https://www.wilmerhale.com/en/insights/client-alerts/20260220-supreme-court-strikes-down-ieepa-tariffs-what-now), [Modern Retail — online merchants aren't lowering prices despite ruling](https://www.modernretail.co/operations/marketplace-briefing-online-merchants-arent-lowering-prices-despite-supreme-court-ruling/), [Forbes/Danziger — consumers won't see tariff refunds](https://www.forbes.com/sites/pamdanziger/2026/04/29/consumers-wont-see-tariff-refunds-smart-retailers-will-turn-them-into-price-cuts/), [NPR — companies line up for refunds](https://www.npr.org/2026/02/21/g-s1-110987/supreme-court-tariffs-refunds), [RetailWire — 85% believe brands use inflation as scapegoat](https://retailwire.com/discussion/consumers-brands-inflation-scapegoat/), [Statista — brand-purchase change due to tariffs](https://www.statista.com/statistics/1560133/brand-purchase-change-due-to-tariffs-price-hike-us/), [Warren/DeLauro FTC price-gouging letter](https://www.warren.senate.gov/imo/media/doc/trump-tariff-price-gouging-letter.pdf)

### 8. AI-generated misinformation as a driver of rural Louisiana solar-farm siting opposition
(moderate confidence — genuine gap exists but narrower than idea 7; adjacent academic literature
already exists)
- **Gap/question:** Louisiana has several live 2026 parish-level solar-siting fights (Entergy's
  Cypress Harvest Solar in Iberville Parish; a ~4,700-acre project near Moss Bluff in Calcasieu
  Parish drawing opposition from a state representative; Iberia Parish's solar moratorium/setback
  ordinance) and a new statewide law (HB 459, mandating 300-ft residential setbacks for solar
  projects ≥75 acres, with room for parishes to go further). Reporting from this week specifically
  (Daily Yonder/WXPR, Aug 13 2026; Planetizen, Aug 2026; The Lens, Jun 2026) frames a chunk of the
  opposition as fueled by AI-generated "slop" — fabricated graphics and claims (cancer risk, soil
  poisoning, property-value collapse, even "homegrown tornadoes") circulating on social media, not
  organic grassroots concern alone. That's a genuinely different antecedent than the rest of Britton's
  siting-opposition line (Data Center, LNG, nuclear are all about corporate/government actors and
  procedural/distributive justice) — here the opposition-generating mechanism is a content-generation
  technology itself, which also ties to Britton's AI-methods interest, though as a stimulus/subject
  rather than as his usual research tool.
- **Saturation check (real, not hand-waved):** a WebSearch specifically for prior academic work on
  AI-generated misinformation and renewable-energy opposition found this is *not* a blank slate — a
  2026 Scientific Reports/PMC study already examines whether GenAI dialogue can dispel wind-farm
  misinformation, and a ScienceDirect longitudinal study already covers conspiracy belief and wind-
  farm opposition. Both are wind-specific (not solar) and frame GenAI as a countermeasure/dialogue
  partner rather than as the misinformation source itself, and neither is marketing-journal-framed
  with a PLS-SEM design, nor Louisiana-specific — so there's a real opening (solar, AI-as-source not
  AI-as-cure, marketing/PLS-SEM framing, Louisiana's live multi-parish fights and new state law) but
  it's a narrower, more contested opening than idea 7, not a clean unclaimed space.
- **Rough method sketch:** Study 1 (AI-assisted content analysis, if a corpus of the actual circulating
  graphics/claims and parish-meeting testimony can be assembled) to build a claim-type typology across
  the Iberville/Calcasieu/Iberia fights; Study 2 (experimental vignette) manipulating attributed source
  of an anti-solar claim (AI-generated vs. traditional/human-authored, holding claim content constant),
  measuring perceived source credibility and risk perception as mediators, opposition intention as the
  outcome, rural/agricultural identity or trust-in-local-vs-outside-information as a moderator.
- **Target venue:** Energy Research & Social Science reads as the best fit given the misinformation-
  plus-energy-siting specificity and that outlet's precedent for exactly this kind of study; Journal of
  Public Policy & Marketing is a plausible alternate if pitched as a policy-communication problem, but
  this is civic/political opposition rather than purchase behavior, so a pure consumer-marketing
  journal (JCM) is a weaker fit than for the other entries in this file.
- Leads (unverified, WebSearch only): [Daily Yonder/WXPR — fears amplified by "AI slop" hamper solar boom](https://dailyyonder.com/in-rural-communities-fears-amplified-by-ai-slop-and-social-media-hamper-solar-boom/2026/08/07/), [Planetizen — misinformation and "AI slop" hamstringing rural solar](https://www.planetizen.com/news/2026/08/138179-misinformation-and-ai-slop-are-hamstringing-rural-solar-development), [The Lens — unfounded fears hamper Louisiana's solar boom](https://thelensnola.org/2026/06/30/unfounded-fears-hamper-louisianas-solar-boom/), [WAFB — Iberville Parish residents oppose Entergy solar farm](https://www.wafb.com/2026/07/28/iberville-parish-residents-oppose-entergy-solar-farm-plan-along-hwy-75/), [KPLC — Moss Bluff 4,700-acre solar farm draws opposition](https://www.kplctv.com/2026/08/20/proposed-4700-acre-solar-farm-draws-opposition-state-rep-moss-bluff-residents/), [ScienceDirect — conspiracy belief and wind-farm opposition, longitudinal](https://www.sciencedirect.com/science/article/pii/S0272494425001033), [Nature Scientific Reports — GenAI's potential to dispel wind-farm misinformation](https://www.nature.com/articles/s41598-026-42790-8)

Both proposals only, per standing rule — nothing built, nothing committed to. Idea 7 is the stronger
of the two (clean natural experiment, live fixed dates, no academic treatment found); idea 8 is
genuine but flagged moderate-confidence given real adjacent literature already exists on the
wind-farm side — Britton should weigh whether the solar/Louisiana/marketing-framing gap is enough
distance from that existing work before greenlighting.

## 2026-08-22 — nightly scouting run (WebSearch only this session; did not test WebFetch/egress
tonight, so no fresh confirmation either way on the network issue logged every prior session —
treat sourcing below as WebSearch-summarized leads, not primary-source-verified, consistent with
every prior entry in this file)

### 9. Louisiana shrimp-tariff natural experiment — domestic/provenance branding and consumer
willingness-to-pay (high confidence — sharp Louisiana+tariff crossover, dated real-world hooks,
genuine gap versus older COOL literature)
- **Gap/question:** 2026 brought a concrete, dated tariff shock to Louisiana's shrimp industry —
  the U.S. International Trade Commission's five-year sunset review kept antidumping duties on
  frozen warmwater shrimp from China/India/Thailand/Vietnam in place, new ITC tariffs were placed
  on shrimp from India, Ecuador, Indonesia and Vietnam, and Sens. Cassidy (R-LA) and Hyde-Smith
  (R-MS) reintroduced the India Shrimp Tariff Act in 2026 (a stepped 10%→20%→40% duty on Indian
  shrimp 2026-2028, plus a flat per-kilogram tax on all imported shrimp), with Louisiana lawmakers
  separately petitioning the ITC directly and domestic shrimpers reportedly being paid as little as
  25 cents/lb against cheap imports. The state already has a ready-made branding mechanism to study
  this against — the Louisiana Department of Wildlife and Fisheries' "Certified Louisiana Seafood" /
  Wild Louisiana Seafood Certification Program, an official provenance label consumers can be shown
  directly. The open question: does *this* tariff-and-price-shock episode, layered onto an existing
  domestic-provenance certification consumers can recognize, shift willingness-to-pay and purchase
  intention for certified-local shrimp in a way prior country-of-origin-labeling (COOL) research
  didn't find — older USDA-ERS work on the 2005 seafood COOL mandate found consumers largely
  *indifferent* to origin labels absent a live economic/trade narrative attached to them. This is a
  live economic-distress-plus-tariff narrative COOL's original rollout didn't have, and it crosses
  two of Britton's four adjacent buckets at once (tariffs + Louisiana) rather than just one.
- **Why tractable soon:** the tariff/legislative timeline is dated and current (ITC sunset-review
  ruling and new country-specific tariffs this year, Cassidy/Hyde-Smith bill reintroduced in 2026
  with duties scheduled to step up starting January 2026), giving a live before/after economic
  reference point rather than a hypothetical scenario, and industry advocacy coverage (SeafoodSource,
  Southern Shrimp Alliance, WAFB) describes Q2 2026 as "one of the most active advocacy periods in
  recent memory" for the industry — meaning the framing is actively circulating in Louisiana media
  right now, not something that needs manufacturing. A WebSearch check for existing PLS-SEM or
  marketing-journal treatment of this specific angle (shrimp COOL + tariff-driven WTP) came back
  empty — the closest prior work (a Journal of Agricultural and Applied Economics WTP study on
  "Homegrown by Heroes"/local/BAP shrimp attributes, a China-beef-market COOL/ethnocentrism study,
  the older USDA-ERS indifference finding) uses discrete-choice or hedonic-price methods, not PLS-SEM,
  and none are tied to this year's specific tariff episode — a genuine, not just assumed, gap.
- **Rough method sketch:** fits Britton's antecedent→mediator→outcome template well. Antecedent:
  awareness/salience of the shrimp-tariff narrative (economic-distress-of-domestic-shrimpers framing)
  paired with exposure to the Certified Louisiana Seafood label (could be manipulated in a vignette —
  labeled vs. unlabeled, tariff-narrative-present vs. absent — or measured as awareness in a survey).
  Mediator candidates: consumer ethnocentrism / "support local" sentiment, or perceived authenticity
  of the domestic product. Outcome: willingness-to-pay premium, purchase intention for certified-local
  vs. imported shrimp. Plausible moderator: Louisiana/regional identity strength, or price sensitivity/
  income. Study 1 (AI-assisted thematic analysis) could code Louisiana news/advocacy-group discourse
  (Southern Shrimp Alliance statements, legislator press releases, WAFB/SeafoodSource coverage) for
  how the tariff-and-distress narrative is being framed, before Study 2 (PLS-SEM survey) tests the
  WTP/purchase-intention model — same two-study shape as the other active papers.
- **Target venue:** Journal of Consumer Marketing (companion angle to TARIFF_PAPER, but a distinct
  regional-industry/provenance-branding study rather than the corporate-messaging-attribution focus
  TARIFF_PAPER already has) or Journal of Food Products Marketing / British Food Journal given the
  food-provenance-labeling literature base it would sit alongside; a Louisiana-specific
  economic-development angle could also make Journal of Public Policy & Marketing plausible if
  framed around the certification program itself as policy.
- Leads (unverified, WebSearch only): [The Advocate — Louisiana's shrimping industry faces threats from imports](https://www.theadvocate.com/acadiana/news/business/louisianas-shrimping-industry-still-fighting-to-survive/article_675e6022-2936-4365-bb3d-226253944542.html), [SeafoodSource — LA lawmakers ask ITC to extend antidumping duties](https://www.seafoodsource.com/news/supply-trade/louisiana-lawmakers-ask-international-trade-commission-to-extend-antidumping-duties-on-shrimp-imports), [Southern Shrimp Alliance — India Shrimp Tariff Act](https://shrimpalliance.com/general-tariffs-can-change-india-shrimp-tariff-act-offers-long-term-solution/), [WAFB — Louisiana, Southern shrimpers praise bill targeting hazardous imports](https://www.wafb.com/2026/07/25/louisiana-southern-shrimpers-praise-bill-targeting-hazardous-imports/), [Louisiana Dept. of Wildlife & Fisheries — Wild Seafood Certification Program](https://lwscpadmin.wlf.louisiana.gov/LWSCP/), [The Fish Site — consumers appear indifferent to COOL for shrimp (USDA-ERS)](https://thefishsite.com/articles/consumers-appear-indifferent-to-countryoforigin-labeling-for-shrimp), [Journal of Agricultural and Applied Economics — WTP for shrimp with local/Homegrown-by-Heroes attributes](https://www.cambridge.org/core/journals/journal-of-agricultural-and-applied-economics/article/willingness-to-pay-for-shrimp-with-homegrown-by-heroes-communitysupported-fishery-best-aquaculture-practices-or-local-attributes/9393EE1CE8A05033230323D07A41CF0D)

### 10. AI-answer brand exclusion ("zero-click"/GEO visibility gap) as a consumer-marketing
mechanism (moderate confidence — real, distinct mechanism, but weaker dated hook and a crowded
adjacent literature on general AI-trust-and-purchase-intention)
- **Gap/question:** as AI search answers (Google AI Overviews, ChatGPT, Perplexity) replace
  traditional link-clicking for product research, brands not cited in an AI's answer appear to
  functionally disappear from the consumer's consideration set rather than just ranking lower — one
  2026 audit of 33 brands found 52% invisible or barely visible in AI answers, and more pointedly,
  audited brands were named in *zero* of 34 purchase-intent-stage prompts even when visible earlier
  in the funnel, while cited brands saw meaningfully higher click-through than non-cited competitors
  on the same queries. That's a distinct mechanism from generic "does AI recommendation build trust"
  research (which a saturation check tonight confirmed is already a fairly active PLS-SEM literature
  — AI-generated review transparency, AI-personalization, AI-agent trust studies all already exist):
  this is specifically about *exclusion/invisibility* at the consideration-set-formation stage, not
  about trusting an AI recommendation once one is given. It's also a different consumer-journey stage
  than idea 6 (already logged 2026-08-20, "Agentic AI commerce delegation"), which is about handing
  off the purchase/execution decision to an agent — this is about upstream discovery/consideration,
  before a purchase decision is even being delegated.
- **Why tractable soon, honest caveats:** the trend data is very current (68% of Google searches
  ended without a click in early 2026, up from 60% in 2024; AI Overviews cut non-cited-brand organic
  CTR by 61% in one cross-organization analysis) and there's live regulatory/legal salience attached
  (EU Commission opened a formal antitrust probe into Google's AI Overviews in Dec 2025; Penske Media's
  Feb 2026 court filing alleges AI Overviews cut publisher clicks by 58%; Senate Democrats have pushed
  FTC/DOJ to investigate) — but that legal fight is about publishers vs. Google, not directly about
  consumers, so it's a weaker "dated hook" than idea 9's or idea 7's fixed legislative/court dates; the
  underlying trend itself is closer to the "vague evergreen topic" this file's own standing instructions
  warn against than a single fixed event. Treat this as real but slower-moving than the other entries.
- **Rough method sketch:** fits the antecedent→mediator→outcome template if narrowly scoped. Antecedent:
  brand citation/omission in an AI answer to a category query (manipulable in a vignette — show
  participants an AI answer that does or doesn't name a target brand for a purchase-intent query).
  Mediator: perceived brand relevance/credibility, or awareness itself (does omission read as "doesn't
  exist" vs. "wasn't chosen"). Outcome: consideration-set inclusion, purchase intention. Plausible
  moderator: category familiarity or prior brand loyalty (a familiar brand may survive omission better
  than an unfamiliar one). Could also run as Study 1 (AI-assisted content analysis of actual AI-answer
  outputs across a category, building a citation-inclusion typology) → Study 2 (PLS-SEM/experimental
  survey) if Britton wants the two-study shape, though this leans more experimental than the TA-heavy
  papers.
- **Target venue:** Journal of Interactive Marketing or Journal of Retailing and Consumer Services fit
  the digital-consumer-behavior framing best; Journal of Consumer Marketing is a plausible alternate but
  would need to be pitched clearly distinct from idea 6 to avoid reviewer overlap concerns given both
  are AI-and-purchase-journey papers from the same research line.
- Leads (unverified, WebSearch only): [Digital Elevator — 33 AI-search audits reveal brand visibility gap](https://thedigitalelevator.com/blog/ai-search-visibility-gap-study/), [Search Engine Land — Google zero-click searches reach 68% in early 2026](https://searchengineland.com/google-zero-click-searches-2026-study-479717), [Similarweb — Zero-Click Marketing: what the 2026 data means](https://www.similarweb.com/blog/marketing/geo/zero-click-marketing/), [ALM Corp — Google AI Overviews and publisher traffic, antitrust filing analysis](https://almcorp.com/blog/google-ai-overviews-publisher-traffic-decline-antitrust-lawsuit-analysis/), [Yahoo/AFP — EU Commission probes Google's AI search mode](https://www.yahoo.com/news/articles/eu-commission-probes-googles-ai-092631086.html)

Both proposals only, per standing rule — nothing built, nothing committed to. Idea 9 is the
stronger of the two tonight (sharp dated tariff/legislative hooks, crosses two of Britton's four
adjacent buckets at once, clean gap versus older non-PLS-SEM COOL literature); idea 10 is a real,
distinct mechanism but flagged moderate-confidence given the weaker single-event hook and the
adjacent "AI trust and purchase intention" literature already being fairly active — Britton should
weigh whether the exclusion/invisibility framing is different enough from that existing work, and
whether it's differentiated enough from idea 6 in the same file, before greenlighting. Also checked
tonight and set aside as not-a-new-idea: Flock/ALPR state legislation restricting ICE data-sharing
(Washington's Driver Privacy Act, Illinois camera-access reporting, more contract terminations) and
further Louisiana CCS opposition news (Air Products blue-hydrogen plant abandoned in June, Exxon's
CO2-pipeline antitrust dispute) — both are live and real, but read as corpus-extension material for
the already-active FLOCK_CAMERAS_PAPER and CCS_PAPER respectively, not distinct new paper ideas, so
neither got a standalone write-up here (same call as the RTCC note on 2026-08-20).

## 2026-08-24 — nightly scouting run (WebSearch only this session; did not test WebFetch/egress
tonight, so no fresh confirmation either way on the network issue logged every prior session —
treat sourcing below as WebSearch-summarized leads, not primary-source-verified, consistent with
every prior entry in this file)

### 11. Surveillance/algorithmic pricing disclosure-mandate wave — perceived fairness and trust
under a live 2026 state-law rollout (moderate confidence — strong, unusually close dated hook;
honest caveat that the underlying fairness-perception construct is an already-active literature)
- **Gap/question:** 2026 has produced a fast state-legislative wave against "surveillance
  pricing" (setting different prices for the same good based on a consumer's personal data via
  AI/algorithmic tools) — more than 40 bills introduced across at least 24 states this year alone,
  already outpacing all of 2025. Maryland's Protection From Predatory Pricing Act (food retailers/
  delivery apps) and Connecticut's surveillance-pricing ban both take effect **October 1, 2026** —
  about five weeks from tonight — and Connecticut's law specifically mandates a consumer-facing
  *disclosure label* at the point of sale, not just a ban. New York's One Fair Price Act passed the
  legislature June 4, 2026, and California's AG opened a retail/grocery/hotel investigative sweep in
  January 2026. The open question this wave creates that existing personalized-pricing-fairness
  literature doesn't yet answer: does a *mandated, standardized disclosure label* — the actual
  regulatory instrument now going live, not just abstract awareness that pricing might be
  personalized — change perceived fairness, trust, and purchase/switching intention differently than
  generic disclosure does, and does support for these bans track a distributive-justice or a
  procedural-justice (autonomy/consent) logic more strongly.
- **Why tractable soon, honest caveat included:** the Oct 1, 2026 effective dates give an unusually
  precise, near-term before/after natural-experiment window — a survey or vignette fielded around
  that date captures a real regulatory change landing in real time, not a hypothetical. But a
  WebSearch saturation check tonight found this is *not* a blank slate: perceived price fairness
  under personalized/algorithmic pricing is an established stream (Journal of Revenue and Pricing
  Management has run studies on this since at least 2019, with more in 2024; a 2024 CHI paper
  specifically compares algorithmic vs. human price discrimination and price-fairness perceptions).
  What that existing work doesn't cover is the *specific 2026 disclosure-label mandate as the
  stimulus* — most existing studies manipulate awareness/suspicion of personalized pricing in the
  abstract, not a real, dated, government-mandated label format. That's a narrower, real gap, not a
  wide-open one — Britton should weigh whether the disclosure-mandate framing is different enough
  from the existing fairness-perception literature to clear review, not assume it automatically is.
  Louisiana's own version of this bill (HB 471, SB 362) was checked tonight and is weak as a
  Louisiana-specific hook — SB 362 is dead, HB 471 stalled in committee as of March 2026 — so this
  reads as a genuinely *national* consumer-marketing paper adjacent to Britton's tariff/consumer-
  behavior line, not a Louisiana-specific one, similar in scope to the national framing already used
  for ideas 2a/6/7/10.
- **Rough method sketch:** fits the antecedent→mediator→outcome template. Antecedent: exposure to a
  disclosure label mirroring the actual Connecticut-mandated format (vs. no label / vs. a generic AI-
  pricing disclosure) in a vignette purchase scenario, or awareness of the state-law change measured
  in a survey fielded post-Oct-1. Mediators: perceived price fairness (distributive) and perceived
  autonomy/control (procedural) as parallel or competing mediators — literature above supports both
  as live constructs. Outcome: trust in retailer, purchase intention, switching/boycott intention,
  support for further regulation. Plausible moderator: prior awareness of surveillance pricing as a
  practice, or general privacy concern. PLS-SEM survey design is the more natural fit than a TA-based
  Study 1, given there's no discourse corpus equivalent to the infrastructure-opposition papers here.
- **Target venue:** Journal of Consumer Marketing or Journal of Public Policy & Marketing (the
  policy-disclosure-mandate framing fits JPP&M's usual lane well, and is a plausible companion piece
  to Britton's existing JPP&M-track work without competing with it on design or corpus).
- Leads (unverified, WebSearch only): [Bloomberg Law — states are cracking down on algorithmic pricing](https://news.bloomberglaw.com/legal-exchange-insights-and-commentary/states-are-cracking-down-on-algorithmic-pricing-are-you-ready), [Skadden — Maryland becomes first state to restrict surveillance pricing in food industry](https://www.skadden.com/insights/publications/2026/05/maryland-becomes-the-first-state-to-restrict-surveillance-pricing), [Loeb & Loeb — New York's One Fair Price Act](https://www.loeb.com/en/insights/passle/2026/06/one-fair-price-act-new-yorks-developing-approach-to-surveillance-pricing), [Holland & Knight — surveillance pricing and dynamic pricing, Aug 2026](https://www.hklaw.com/en/insights/publications/2026/08/surveillance-pricing-and-dynamic-pricing-what-general-counsels), [ailawsbystate.com — 24-state tracker](https://www.ailawsbystate.com/tools/surveillance-pricing-tracker), [MyRepTracker — Louisiana HB 471](https://www.myreptracker.com/louisiana/bills/la-2026-regular-session-hb-471), [Springer/JRPM — antecedents and outcomes of consumer fairness perceptions in personalized pricing](https://link.springer.com/article/10.1057/s41272-024-00509-2), [CHI 2026 proceedings — algorithmic vs. human price discrimination and fairness](https://dl.acm.org/doi/10.1145/3613904.3642280)

### 12. St. James Parish "Cancer Alley" racial-zoning ruling — a legally distinct environmental-
justice hook, adjacent to but not a restatement of DATA_CENTER_PAPER/CCS_PAPER (moderate confidence
— strong, sharply dated legal hook; honest caveat that it's structurally similar in shape to several
already-logged infrastructure-opposition ideas)
- **Gap/question:** on February 9, 2026, a federal district court ruled that Inclusive Louisiana,
  Mt. Triumph Baptist Church, and RISE St. James can proceed on *all* claims in their suit against
  St. James Parish — including that the parish's decades-long practice of zoning heavy petrochemical
  industry into its majority-Black 4th and 5th Districts violates the Thirteenth Amendment (as a
  "vestige of slavery") and the Fourteenth Amendment's Equal Protection Clause. That's a materially
  different legal theory and opposition object than any of Britton's three infrastructure papers or
  the ideas already logged in this file (data centers, LNG, nuclear, solar): those are about siting a
  *new* facility and contesting its arrival; this is about a *historical land-use pattern itself*
  being challenged as racially discriminatory under constitutional (not just environmental-
  regulatory) doctrine — a procedural-justice claim about the zoning process and its history, not
  about a single facility's environmental review. The open marketing/public-policy question: how do
  residents, advocacy groups, and industry frame this land-use/zoning-discrimination claim rhetorically
  compared to the facility-specific opposition frames already coded or being coded in DATA_CENTER_PAPER
  and CCS_PAPER, and does explicit constitutional/civil-rights framing (vs. environmental-harm framing)
  produce a distinct persuasion or legitimacy-perception pattern.
- **Why tractable soon, honest caveat included:** the Feb 9, 2026 ruling is a fixed, dated, and
  unusually significant procedural win (surviving a motion to dismiss on every count, including the
  13th Amendment claim, which is a rare and notable legal theory to survive this stage) — meaning
  there will be continued docket activity and press coverage to build a corpus from as the case
  proceeds. The honest caveat: this is the *fourth* Louisiana industrial-siting/environmental-justice
  angle surfaced across this file's scouting sessions (after LNG at #3/3a, nuclear at #5, and
  solar-misinformation at #8), all sharing the same broad procedural/distributive-justice theoretical
  vocabulary and the same likely venue (JPP&M) — Britton should weigh whether this is genuinely
  differentiated by its distinct legal theory (racial zoning/13th Amendment vs. facility-specific
  environmental review) or whether the well is being drawn from too many times in one thread. A
  WebSearch check tonight for existing marketing/PLS-SEM treatment of this specific case came back
  empty — coverage is legal/journalistic (Earthjustice, Capital B News, Center for Constitutional
  Rights, e&e News), not academic-marketing, so the immediate gap is real even if the broader
  infrastructure-opposition vein is getting crowded.
- **Rough method sketch:** same Study 1 (AI-assisted discourse analysis of case coverage, advocacy-
  group statements, parish council/zoning records where public) → Study 2 (PLS-SEM) template as the
  other three papers. Candidate chain: perceived procedural injustice (historical zoning pattern) as
  antecedent, legitimacy of the land-use/regulatory process as mediator, support for a facility
  moratorium or distrust of parish government as outcome — civil-rights framing as a plausible
  moderator on the antecedent-mediator link.
- **Target venue:** Journal of Public Policy & Marketing (same lane as DATA_CENTER_PAPER/CCS_PAPER)
  or Journal of Business Ethics/Business & Society given the explicit civil-rights/constitutional
  framing, which is a slightly different fit than the consumer-facing JPP&M angle.
- **Recommendation, not a decision:** given how close this sits to the already-logged infrastructure-
  opposition ideas and to DATA_CENTER_PAPER/CCS_PAPER's own template, Britton may prefer this as a
  candidate *fourth case* folded into DATA_CENTER_PAPER's now-national comparative design (procedural-
  justice framing across facility types/regions) rather than a fully separate fifth paper — flagging
  the choice rather than assuming either answer, same as idea 3a's LNG entry did.
- Leads (unverified, WebSearch only): [Capital B News — Black residents win key ruling in Cancer Alley environmental racism case](https://capitalbnews.org/cancer-alley-residents-pollution-lawsuit/), [Center for Constitutional Rights — court rules lawsuit can proceed on all counts](https://ccrjustice.org/home/press-center/press-releases/victory-black-residents-cancer-alley-court-rules-landmark-lawsuit), [Earthjustice — a deserved reprieve for St. John residents](https://earthjustice.org/experts/deena-tumeh/in-louisianas-cancer-alley-a-deserved-reprieve-for-st-john-residents-after-years-of-environmental-injustice), [E&E News — court stymies EPA enforcement push at Cancer Alley plant](https://www.eenews.net/articles/court-stymies-epa-enforcement-push-at-cancer-alley-plant/)

Both proposals only, per standing rule — nothing built, nothing committed to. Idea 11 has the
sharper near-term dated hook (Oct 1, 2026 disclosure-mandate effective dates, five weeks out) but
sits in a literature that's already moderately active, so it's a narrower gap than it first looks;
idea 12 has an even sharper dated legal hook (a fixed Feb 9, 2026 ruling date) and a genuinely novel
legal theory, but is the fourth entry in this file's Louisiana-infrastructure-opposition vein and
reads structurally close enough to DATA_CENTER_PAPER's own scope that Britton may want it folded in
rather than spun out standalone. Also checked tonight and set aside as not-a-new-idea or too weak a
hook: a Louisiana bill (SB246, health-insurance AI-claims-denial human-review mandate) that stalled
at "subject to call" in the Senate in April 2026 with no confirmed final passage found as of tonight
— too uncertain a legislative hook to anchor a study on, and the general AI-disclosure-and-trust
construct is already a fairly active literature (an American Impact Review systematic lit review on
exactly this published March 2026); a Louisiana crawfish-tariff angle (ITC renewed antidumping duties
on Chinese crawfish tail meat, June 2026; Cassidy's Home Market Restoration Act) that reads as too
close a mechanical repeat of idea 9's shrimp-tariff/provenance-branding design to be a distinct paper
rather than a corpus variant of the same idea; and shrinkflation/FTC scrutiny, which remains the same
generically-true, no-fixed-recent-date topic it would have been in any prior year, not a fresh 2026
hook.

## 2026-08-25 — nightly scouting run (WebSearch only this session; did not test WebFetch/egress
tonight — treat sourcing below as WebSearch-summarized leads, not primary-source-verified, consistent
with every prior entry in this file)

### 13. Louisiana's App Store Accountability Act (HB 570/Act 481) — a state-mandated age-verification/
parental-consent gate on app marketing to minors, with a fixed 2027 effective date (moderate-high
confidence — genuinely fresh Louisiana-specific dated law, no marketing/PLS-SEM treatment found; honest
caveat that the adjacent parental-mediation/advertising-to-children literature is old and well-
established, so the novelty is in the specific stimulus, not the general topic)
- **Gap/question:** Louisiana's App Store Accountability Act (HB 570 by Rep. Kim Carver, signed by Gov.
  Landry June 30, 2025, Act No. 481 of the 2025 Regular Session) requires app stores (Apple, Google) to
  verify a user's age category and obtain verifiable parental consent before a minor can download an app
  or make in-app purchases — and, notably, Louisiana's version explicitly rejects the "safe harbor" Texas
  and Utah's versions give developers for relying on the app store's age signal, so app-level marketers
  and developers carry independent compliance exposure here in a way they don't in the other two states.
  A delay bill (HB 977, signed May 15, 2026) pushed the effective date to **July 1, 2027**. The open
  question: does inserting a mandatory, friction-adding age-verification/parental-consent step change
  how minors and parents perceive an app's trustworthiness and privacy-protectiveness, and does it
  actually change download/in-app-purchase behavior — or does it mostly shift friction onto parents
  without changing minors' underlying exposure to marketing, the way COPPA-era consent walls have been
  argued to do. This sits squarely in Britton's surveillance/privacy-in-marketing bucket and is
  Louisiana-specific like the energy/infrastructure line, but is a genuinely different mechanism from
  anything else logged in this file — not facility-siting opposition, not pricing, marketing-to-minors
  friction at the point of app acquisition.
- **Why tractable soon, honest caveat included:** July 1, 2027 is a fixed, dated, already-once-delayed
  effective date roughly eleven months out — close enough to plan a survey or vignette study around a
  real, imminent regulatory change (pre-implementation attitudes now, a natural post-implementation
  follow-up next summer), similar in shape to how idea 11 used the Oct 1, 2026 surveillance-pricing
  disclosure dates. NetChoice has already testified against the law and it is publicly expected to face
  the same First Amendment/compelled-speech legal challenges Texas's and Utah's versions have drawn
  (both already litigated), so there is a real chance the effective date slips again or the law is
  enjoined — that uncertainty is worth flagging plainly, not smoothing over. A WebSearch check tonight
  for existing academic marketing/PLS-SEM treatment of app-store-level age-verification/parental-consent
  mandates came back empty — coverage found was entirely legal/compliance-firm and advocacy material
  (Alston & Bird, Wiley, McDermott, Digital Childhood Alliance, NetChoice), not academic-marketing. The
  honest caveat: parental-mediation theory and advertising-to-children research are long-established
  literatures (decades old), so this isn't a brand-new construct space — the gap is specifically in
  testing this new device-level, store-wide consent-gate mechanism (as opposed to a single app's or
  platform's own age gate) as the stimulus, which no one has been able to study yet because it hasn't
  taken effect anywhere.
- **Rough method sketch:** fits the antecedent→mediator→outcome template. Antecedent: exposure to (or
  awareness of) the mandatory age-verification/parental-consent flow, manipulable in a vignette (a
  mocked-up consent-gate screen vs. a normal frictionless download) or measured as awareness in a survey
  fielded on parents of Louisiana minors. Mediator candidates: perceived privacy protection/trust in the
  app, or perceived parental control/reduced anxiety. Outcome: intended app engagement, willingness to
  allow in-app purchases, attitude toward the app/developer brand. Plausible moderator: parent vs. minor
  respondent (this is one of the few designs in this file where surveying minors as well as parents would
  strengthen it, which raises the standing human-subjects/IRB flag this repo can't resolve on its own —
  flagging clearly, not proceeding). A Study 1 (AI-assisted content analysis of the legislative record,
  NetChoice/industry opposition testimony, and Louisiana Family Forum/advocacy framing) could map the
  competing "child safety" vs. "compelled speech/privacy overreach" argument structures before any Study
  2 survey work, same two-study shape as the other active papers.
- **Target venue:** Journal of Public Policy & Marketing (policy-mandate framing, consistent with
  Britton's other JPP&M-track work) or Journal of Consumer Affairs given the consumer-protection/
  parental-consent angle; Journal of Interactive Marketing is a plausible alternate given the
  app-marketing specificity.
- **Human-subjects flag:** any design that actually surveys parents or minors (rather than just coding
  public legislative/advocacy discourse) requires primary data collection and, for minors specifically,
  extra IRB sensitivity — flagging per standing repo rule, not proceeding past the idea stage.
- Leads (unverified, WebSearch only): [Alston & Bird — Louisiana delays App Store Accountability effective date to July 2027](https://www.alstonprivacy.com/louisiana-delays-app-store-accountability-effective-date-to-july-2027/), [Digital Childhood Alliance — Louisiana becomes third state to sign App Store Accountability legislation](https://www.digitalchildhoodalliance.org/louisiana-becomes-third-state-to-sign-app-store-accountability-legislation-into-law/), [Route Fifty — Louisiana becomes third state to pass app store accountability law](https://www.route-fifty.com/customer-experience/2025/07/louisiana-becomes-third-state-pass-app-store-accountability-law/406661/), [NetChoice testimony in opposition to Louisiana's app store age-verification bill](https://netchoice.org/netchoice-testimony-in-opposition-to-louisianas-app-store-age-verification-bill/), [Louisiana Legislature — enrolled Act No. 481, 2025 Regular Session, House Bill 570](https://www.legis.la.gov/legis/ViewDocument.aspx?d=1427667), [Wiley — State App Store Accountability Acts introduce new obligations](https://www.wiley.law/alert-State-App-Store-Accountability-Acts-Introduce-New-Obligations-for-App-Developers)

### 14. Empirically testing the "AI Booing / AI Washing" mistrust cycle against a real recurring
corporate case (Coca-Cola's AI holiday ads) (moderate confidence — the theoretical model already exists
as a 2025 conceptual paper; the opportunity is an empirical/PLS-SEM test of it, not a from-scratch gap,
and that distinction should be weighed honestly before greenlighting)
- **Gap/question:** Ozturkcan & Bozdağ (2025, International Journal of Market Research) recently
  published a conceptual framework — "AI Washing" (firms exaggerating/over-messaging AI use for
  marketing advantage) triggering "AI Booing" (public backlash over unmet expectations and authenticity
  concerns), which in turn pushes firms toward more symbolic AI-transparency gestures that restart the
  cycle. That paper is conceptual, not an empirical/SEM test. Coca-Cola has now run AI-generated holiday
  ad campaigns two years running (2024's "Holidays Are Coming" remake, 2025's "Refresh Your Holidays"
  with Silverside/Secret Level) and drawn documented, escalating social-media backlash both years without
  discontinuing the practice — a real, dated, repeating corporate case that maps onto the washing/booing
  cycle almost exactly as the theory describes it, but the theory itself hasn't been tested against
  consumer-level survey data. The open question: does *repeated* corporate use of AI-generated creative
  content despite public backlash (a defiance/doubling-down pattern, distinct from a single-exposure
  AI-disclosure event) produce cumulative trust erosion or, alternatively, backlash fatigue/habituation —
  and which of perceived authenticity-violation vs. perceived corporate insincerity better mediates that
  effect. This is a different question from the already-crowded single-exposure AI-ad-disclosure
  literature (see caveat below) because it's about repetition and defiance, not first exposure.
- **Why tractable soon, honest caveat included:** a WebSearch saturation check tonight found the
  single-exposure AI-ad-disclosure-and-trust space is already fairly active — a Manchester paper, a
  Tandfonline "Disclaimer! This Content Is AI-Generated" study, a ScienceDirect generative-AI-service-ads
  paper, and an American Impact Review systematic lit review (already flagged in this file's 2026-08-24
  entry) all exist, several using PLS-SEM already. What's *not* yet done, as far as tonight's search
  found, is an empirical test of the specific washing/booing *cycle* framework, or any study using a
  real multi-year repeating corporate campaign (rather than a single manipulated stimulus) as the
  measurement anchor. Industry-side survey data already shows the trend moving fast and being tracked
  longitudinally — a 2026 Fractl tracking study found consumers saying heavy AI use would decrease trust
  in a favorite brand roughly doubled year-over-year (20% in 2025 to 40% in 2026), which is exactly the
  kind of erosion-over-repetition data point the cycle theory needs and that a fielded study could extend
  with primary data. The near-term hook is real but not fully confirmed: Coca-Cola has not yet announced
  a 2026 (third) holiday AI campaign as of tonight — the pattern of two consecutive years makes a
  third plausible around November 2026, but that is this scout's inference, not a confirmed fact, and
  should be treated as such. If Coca-Cola does not repeat the campaign this year, the "repetition despite
  backlash" natural-experiment framing weakens considerably and the paper would need a different anchor
  case.
- **Rough method sketch:** fits the antecedent→mediator→outcome template. Antecedent: awareness of a
  brand's repeated (vs. single, vs. no) use of AI-generated advertising despite documented public
  backlash — measurable as a real-world awareness variable in a survey fielded around this year's holiday
  season, or manipulated as a repetition count in a vignette. Mediators: perceived authenticity violation
  and perceived corporate insincerity/hypocrisy as parallel or competing mediators (both are explicit
  constructs in the Ozturkcan & Bozdağ conceptual model, giving a ready-made theoretical basis to operationalize
  rather than build from nothing). Outcome: brand trust, purchase intention, willingness to
  publicly criticize/boycott. Plausible moderator: prior general AI attitude or Gen Z/generational cohort
  (industry data already shows a sharp generational split — Gen Z roughly twice as likely as Boomers to
  lose trust over heavy AI-ad use). Survey-based PLS-SEM around the 2026 holiday season is the natural
  fit; Study 1 (AI-assisted content analysis of the actual social-media backlash text across 2024 and
  2025, and 2026 if it recurs) could build the theme typology feeding Study 2's measures.
- **Target venue:** Journal of Consumer Marketing or International Journal of Market Research itself
  (the venue that published the conceptual model — a natural home for the first empirical test of it,
  though also the highest-scrutiny venue for exactly that reason); Journal of Advertising is a plausible
  alternate given the ad-specific framing.
- Leads (unverified, WebSearch only): [SAGE/IJMR — Ozturkcan & Bozdağ, "Responsible AI in Marketing: AI Booing and AI Washing Cycle of AI Mistrust" (2025)](https://journals.sagepub.com/doi/10.1177/14707853251379285), [Marketing Dive — Coca-Cola doubles down on AI in new holiday campaign](https://www.marketingdive.com/news/coca-cola-doubles-down-ai-new-holiday-campaign/804303/), [Campaign US — Coca-Cola reignites AI ad debate with new holiday campaign](https://www.campaignlive.com/article/coca-cola-reignites-ai-ad-debate-new-holiday-campaign/1938664), [Forbes — Coca-Cola sparks backlash with AI-generated Christmas ad, again](https://www.forbes.com/sites/danidiplacido/2025/11/04/coca-cola-sparks-backlash-with-ai-generated-christmas-ad-again/), [Tandfonline — "Disclaimer! This Content Is AI-Generated": how AI-disclosures influence trust](https://www.tandfonline.com/doi/full/10.1080/15252019.2025.2554149)

Both proposals only, per standing rule — nothing built, nothing committed to. Idea 13 has the cleaner,
more novel gap (a Louisiana-specific law with no academic-marketing treatment found yet, though it
carries a real human-subjects/IRB flag if it ever moves past discourse analysis into surveying parents
or minors); idea 14 is honestly the weaker of the two — it extends rather than fills a gap, since the
underlying conceptual framework already exists and the single-exposure AI-ad-disclosure literature
around it is already fairly active, and its near-term hook (a plausible third Coca-Cola holiday AI
campaign) is inferred, not confirmed, as of tonight. Also checked tonight and set aside as not a
distinct new idea: Super Bowl LXI (confirmed hosted in Los Angeles/SoFi Stadium in 2027, not New
Orleans — ruled out as a Louisiana hook entirely); Louisiana coffee-roaster tariff pass-through
(Community Coffee, French Truck Coffee) — real and current, but mechanically too close to ideas 2a, 7,
and 9 (tariff-attribution framing, surcharge-line-item transparency, and Louisiana-provenance branding
are all already logged) to be a distinct paper; Louisiana's coastal-erosion litigation against oil
majors (Chevron's $744.6M verdict remanded to federal court after an 8-0 April 2026 SCOTUS ruling;
Exxon separately reached a settlement with the state in May 2026) — a real and Louisiana-specific
corporate-reputation story, but no confirmed near-term trial date was found (Exxon settled, Chevron's
case has no scheduled retrial date yet), and the adjacent greenwashing/corporate-environmental-boycott
PLS-SEM literature is already fairly active, making this a weaker hook than ideas 13/14 tonight; and the
FTC's "click-to-cancel" subscription rule and California's Delete Act data-broker deadline, both
real 2026 privacy/consumer-protection stories but weak hooks right now — click-to-cancel is still stuck
at the ANPRM stage with no confirmed new effective date after last year's Eighth Circuit vacatur, and the
Delete Act's DROP deadline (August 1, 2026) has already passed as of tonight rather than sitting ahead of
it.

## 2026-08-27 — nightly scouting run (WebSearch only this session; did not test WebFetch/egress
tonight — treat sourcing below as WebSearch-summarized leads, not primary-source-verified, consistent
with every prior entry in this file)

### 15. Sports prediction markets (Kalshi/Polymarket) advertised as a regulatory-category loophole
around responsible-gambling disclosure rules, tested against Louisiana's active enforcement fight
(moderate-high confidence — genuinely new mechanism not yet touched in this file, no academic-marketing
treatment found; honest caveat that the single sharpest federal date, the CFTC comment deadline, has
already passed and the resulting rule's finalization timeline isn't confirmed)
- **Gap/question:** CFTC-regulated "event contract" platforms (Kalshi, Polymarket, and similar) now let
  users wager on game outcomes, point differentials, and win/loss results in a form functionally close to
  sports betting, but because they're classified as derivatives exchanges rather than state-licensed
  sportsbooks, their advertising isn't subject to the responsible-gaming disclosure rules (self-exclusion
  notices, help-line messaging, age-gating enforcement) that apply to licensed operators like DraftKings or
  FanDuel. Louisiana is one of the states most actively contesting this: the Louisiana Gaming Control Board
  sent an advisory (reported Dec 10, 2025) declaring sports event contracts fall within the state's legal
  definition of sports betting, and Attorney General Liz Murrill has publicly criticized the platforms
  ("They literally will let people bet on anything you can think of") — while Kalshi is simultaneously
  reported as now the most visible sports-betting-adjacent brand by digital ad impressions nationally, and
  an American Gaming Association analysis found roughly 43% of digital sports-betting-category ads in early
  2026 didn't need to comply with state responsible-gaming messaging requirements at all, precisely because
  of this classification gap. The open marketing question: does presenting a functionally identical wager
  as a regulated "financial/event contract" rather than as "sports betting" — the actual ad-copy and
  framing choice these platforms are making — lower consumers' perceived risk and perceived need for
  self-regulation, and does the resulting absence of responsible-gaming messaging measurably change
  betting/trading intention compared to an ad for the identical wager framed and disclosed as gambling.
  That's a distinct question from the general problem-gambling-and-advertising literature (already
  large and not something this file needed to re-log) because the mechanism here is specifically a
  regulatory-classification framing choice, not exposure to gambling advertising generally.
- **Why tractable soon, honest caveat included:** this is a live, moving, multi-front fight, not a
  retrospective one — beyond Louisiana's advisory and AG statements, Kalshi alone is reportedly party to
  19 federal lawsuits, other states (New York's AG Letitia James, Kentucky's AG, and others per a 2026
  lawsuit tracker) have sued or issued cease-and-desist orders, and the CFTC itself has been actively
  rulemaking: it issued a Notice of Proposed Rulemaking on June 10, 2026 that would specifically govern
  which sports-related event contracts are permitted, with a public-comment deadline of July 27, 2026 —
  meaning the comment period has already closed as of tonight and a final rule could land at any point
  from here, an honest limit on how precisely "near-term" this is compared to entries with a still-future
  fixed date. What keeps it tractable regardless: DraftKings, Fanatics, and FanDuel — the licensed
  incumbents who bear the disclosure costs these platforms currently avoid — were reported (Covers.com,
  Aug 24, 2026) to be actively lobbying for prediction-market consumer protections just this week, and the
  National Council on Problem Gambling has published specific policy asks (age verification, self-exclusion
  parity, help-line access) aimed squarely at this gap, giving a live advocacy record to build a Study 1
  corpus from immediately. A WebSearch saturation check tonight for existing academic marketing treatment
  of prediction-market/event-contract advertising came back empty — what exists is computational/finance
  literature on arbitrage pricing (arXiv) and legal/policy analysis (CRS, Congress.gov, law-firm client
  alerts), not a marketing or PLS-SEM treatment of the advertising-framing/disclosure-gap question. Given
  how new sports event contracts are (mainstream since roughly 2025), this reads as a genuinely open, not
  merely under-searched, gap.
- **Rough method sketch:** fits the antecedent→mediator→outcome template, with a moderator available from
  the regulatory record itself. Antecedent: ad framing of a wager as a "financial/event contract" vs. as
  regulated "sports betting" for an otherwise identical outcome (manipulable directly in a vignette — two
  mocked-up ads differing only in classification language and the presence/absence of a responsible-gaming
  disclosure line, closely modeled on real Kalshi/DraftKings ad copy). Mediator candidates: perceived risk
  of the wager, or perceived legitimacy/regulatory endorsement (does "CFTC-regulated" read to consumers as
  safer than "state-licensed," reversing the actual protection level). Outcome: betting/trading intention,
  amount willing to wager. Plausible moderator: prior sports-betting experience, or exposure to problem-
  gambling-helpline messaging specifically (does its mere presence in the comparison ad measurably reduce
  intention, testing whether the disclosure requirement these platforms are avoiding actually does anything
  behaviorally). A Study 1 (AI-assisted content analysis of actual prediction-market vs. sportsbook ad
  creative, the LGCB advisory, Murrill's public statements, and the CFTC docket's public comments) could
  build the classification-framing typology before any Study 2 vignette-survey work.
- **Human-subjects flag:** Study 1 as scoped (advertising creative, regulatory filings, public statements)
  is public-record content analysis, no IRB concern. Any Study 2 that shows ad vignettes to real
  respondents and measures betting intention is primary human-subjects survey data and would need IRB
  approval before proceeding — flagging per standing repo rule, not building toward it.
- **Target venue:** Journal of Public Policy & Marketing (regulatory-gap/advertising-self-regulation
  framing fits its lane directly, consistent with several of Britton's other JPP&M-track ideas in this
  file) or Journal of Consumer Affairs given the consumer-protection-disclosure angle; Journal of
  Advertising is a plausible alternate given the ad-copy-manipulation design.
- Leads (unverified, WebSearch only): [iGamingBusiness — Louisiana warns sports prediction markets are illegal sports betting](https://igamingbusiness.com/sports-betting/louisiana-prediction-markets-sports-betting-letter/), [The Advocate — the prediction market boom Louisiana can't tax](https://www.theadvocate.com/baton_rouge/news/prediction-markets-illegal-louisiana-loophole-kalshi-polymarket/article_b032de66-0745-4502-b195-d41e01703e41.html), [Stateline — Kalshi and Polymarket are skirting laws on sports betting, states say](https://stateline.org/2026/03/06/kalshi-and-polymarket-are-skirting-laws-on-sports-betting-states-say/), [American Gaming Association — Prediction Market Advertising Trends](https://www.americangaming.org/resources/prediction-market-advertising-trends/), [National Council on Problem Gambling — Consumer Protections for Prediction Market Event Contracts](https://www.ncpgambling.org/advocacy/consumer-protection-prediction-markets/), [Covers.com — DraftKings, Fanatics, FanDuel seek PM consumer protections](https://www.covers.com/industry/draftkings-fanatics-fanduel-seek-consumer-safeguards-for-prediction-markets-august-24-2026), [CFTC — Notice of Proposed Rulemaking, event contracts (Jun 10, 2026)](https://www.cftc.gov/PressRoom/PressReleases/9249-26), [Federal Register — Prediction Markets NPRM](https://www.federalregister.gov/documents/2026/03/16/2026-05105/prediction-markets), [NOTUS — Letitia James takes aim at prediction market Kalshi](https://www.notus.org/courts/letitia-james-new-york-prediction-market-kalshi-lawsuit-polymarket)

Proposal only, per standing rule — nothing built, nothing committed to. Also checked tonight and set
aside as weaker hooks or corpus-extension material rather than distinct new paper ideas: Louisiana's
food-additive/dye disclosure law (SB 14, amended by SB 57 on June 1, 2026) — genuinely Louisiana-specific
and marketing-adjacent (QR-code-linked "NOTICE" disclaimers on packaging), but SB 57 pushed the effective
date out to December 31, 2028, more than two years off, and an academic study was already found tonight
(Illinois Experts — "The MAHA movement: Early evidence of consumer perceptions of ingredient warning
labels," a 1,020-respondent survey), closing the "no prior treatment" gap this file otherwise looks for;
Louisiana's 2026 carbon-capture legislative session (the Landowners Protection Act/HB 7 rejected in
committee, the new Louisiana Energy Protection Act shielding industry from climate-change lawsuits) — real
and current, but reads as corpus-extension material for the already-active CCS_PAPER rather than a
standalone idea, same call this file has made for CCS/Flock news in prior sessions; continued Flock/ALPR
contract cancellations (Santa Barbara ended Aug 23, 2026; Tempe and other Phoenix suburbs; Sheboygan) —
same call, corpus material for FLOCK_CAMERAS_PAPER; Louisiana's property-insurance reform push (a possible
2027-session cap on general damages) — real but no fixed near-term date, reforms described in coverage as
"remain untested," too vague a hook right now; and two national (not Louisiana-specific) consumer-marketing
stories — GLP-1 telehealth direct-to-consumer marketing enforcement (FDA warning letters, Mar 2026) and
buy-now-pay-later disclosure regulation (CFPB retreating federally, states like New York stepping in) —
both real and current but already heavily trodden by decades-deep DTC-pharma-advertising and fast-moving
fintech-disclosure literatures respectively, with no sharp Louisiana angle to differentiate either from
existing coverage.

## 2026-08-27 — added mid-session at Britton's request (WebSearch only; not a nightly-routine entry)

### 16. SpaceX's $100B Vermilion Parish spaceport — economic-benefit and environmental-commitment
framing vs. the FAA regulatory-waiver fight and the Boca Chica, TX precedent (high confidence — breaking
this week, directly extends machinery already built for DATA_CENTER_PAPER, no marketing-specific academic
treatment of the parallel Texas case found despite 4+ years of coverage there)
- **What happened:** SpaceX announced (Aug 25, 2026) a second Starship spaceport on ~130,000 acres of
  former Exxon property in coastal Vermilion Parish, Louisiana — a $100B investment, first launch targeted
  2029. Musk's own announcement video framed it as "probably 10,000 really exciting jobs"; Louisiana
  Economic Development's official estimate is more conservative and specific — 3,000+ direct jobs
  (avg. $92,600/yr) plus ~8,100 indirect. Fiscal terms: SpaceX pays local taxing authorities a flat
  $25M/year in lieu of property tax, a $20M upfront payment, and $100M toward the state's coastal master
  plan. Simultaneously, the Louisiana Wildlife Federation, National Wildlife Federation, and Pontchartrain
  Conservancy have filed comments opposing an FAA regulatory change that would waive environmental-review
  requirements for the site, citing endangered/threatened species that depend on the wetlands (whooping
  crane, piping plover, Kemp's ridley sea turtle) — while SpaceX has separately stated it will keep large
  portions of the 130,000 acres undeveloped and is coordinating with Louisiana's CPRA on habitat/hydrology
  work.
- **Gap/question:** two framing gaps stacked in the same story, both squarely in Britton's existing
  theoretical toolkit. (1) **Magnitude/specificity framing**: Musk's round, large, informal jobs number
  ("10,000 exciting jobs") vs. LED's precise, lower, sourced figure (3,000 direct + 8,100 indirect) — an
  attribution-specificity gap structurally identical to the explicit/vague/silent causation-attribution
  theme already coded in TARIFF_PAPER's Study 1, just applied to economic-benefit claims instead of
  cost-attribution claims. (2) **Environmental-commitment framing**: SpaceX's own voluntary-restraint
  language ("keeping large portions... untouched") and philanthropic-sounding fiscal commitments
  ($100M coastal master plan) running in parallel with an active push to *remove* the regulatory review
  that would otherwise verify those claims — a real, live instance of the CSR/greenwashing framing problem
  (saying environmental care publicly while lobbying to weaken the mechanism that would check it), and a
  direct match for DATA_CENTER_PAPER's already-built `regulatory-venue-shifting` code (there it was
  utilities moving fights to friendlier venues; here it's the same mechanism at the federal/FAA level).
- **Why tractable and why now:** unlike most scouted ideas in this file, there is a ready-made comparison
  case with four-plus years of outcome data already public: SpaceX's Starbase, Boca Chica, TX (operating
  since 2021). Academic/investigative work already exists there (Cameron County's own $800M economic-impact
  claim; ethnographic/environmental-justice research on Latino and Indigenous community members' experience
  of road closures, beach-access loss, and sonic-boom disruption; reporting that local politicians'
  personal real-estate/campaign gains outpaced broader community economic gains) — but that existing work
  reads as sociology/environmental-justice/investigative-journalism, not a marketing or PLS-SEM treatment of
  the framing-claim-vs-outcome gap specifically. That's the open lane: Louisiana's announcement is young
  enough to capture the *framing* in real time (something Boca Chica's retrospective coverage can't offer
  now), while Boca Chica supplies real, checkable longitudinal outcome data to frame Louisiana's promises
  against — a comparative design with one prospective and one retrospective case a single-site study
  couldn't offer.
- **Rough method sketch:** two options, not mutually exclusive with existing work. (a) Standalone Study
  1 (AI-assisted thematic/content analysis) coding a corpus of SpaceX/Musk statements, LED and Gov. Landry
  official materials, FAA docket comments, wildlife-group filings, and local Louisiana news, cross-coded
  against an equivalent archival Boca Chica corpus (2021 announcement through present) for the same
  magnitude-specificity and environmental-commitment-vs-verification codes — a same-company, same-playbook,
  two-site comparison. A Study 2 vignette-survey could manipulate benefit-claim specificity (precise/sourced
  vs. large/round) × environmental-commitment verifiability (backed by a named regulatory review vs. a
  voluntary/unverified pledge) and measure public support, trust, and perceived greenwashing, with prior
  awareness of the Boca Chica outcome as a plausible moderator (does knowing how the Texas promises played
  out change how Louisiana's version of the same claims lands).
- **Decided 2026-08-27 (same day):** Britton's call is standalone paper, not folded into
  DATA_CENTER_PAPER — "while there is overlap, I think it's distinct" (different industry/regulator: FAA
  vs. state utility commissions/PSCs). **Promoted from scouted idea to active project the same day** —
  see `SPACEX_LOUISIANA_PAPER/CLAUDE.md` and `SPACEX_LOUISIANA_PAPER/notes/2026-08-27-orientation.md` for
  the full project brief; this entry stays here as the scouting-log record of how the idea originated.
- **Human-subjects flag:** Study 1 as scoped (corporate statements, FAA docket comments, wildlife-group
  filings, news coverage) is public-record content analysis, no IRB concern. Any Study 2 vignette-survey
  work would need IRB approval before proceeding.
- **Target venue:** Journal of Public Policy & Marketing (same lane as DATA_CENTER_PAPER, and the
  regulatory-waiver/greenwashing angle fits directly) as lead candidate; Journal of Consumer Affairs or
  Journal of Marketing Management (CSR/greenwashing framing) as alternates.
- Leads (unverified, WebSearch only): [TechCrunch — SpaceX will build a second, $100B 'Starbase' spaceport in Louisiana](https://techcrunch.com/2026/08/25/spacex-will-build-a-second-100b-starbase-spaceport-in-louisiana/), [CNBC — SpaceX plans to build a $100 billion spaceport in Louisiana](https://www.cnbc.com/2026/08/25/spacex-louisiana-spaceport.html), [CNN — SpaceX plans to build the 'biggest launch site on Earth' for $100 billion in Louisiana](https://www.cnn.com/2026/08/25/science/spacex-launch-site-louisiana), [Louisiana Illuminator — Musk plans $100 billion SpaceX launch site in coastal Louisiana](https://lailluminator.com/2026/08/25/spacex-louisiana-2/), [Louisiana Illuminator — Wildlife groups warn not to waive protections to accommodate Louisiana SpaceX site](https://lailluminator.com/2026/08/25/wildlife-spacex/), [Louisiana Radio Network — Questions raised concerning effects of announced Vermilion Parish SpaceX facility on area wildlife](https://louisianaradionetwork.com/2026/08/27/47951/), [Gizmodo — SpaceX's Plan to Build the World's Biggest Spaceport Could Be an Environmental Disaster](https://gizmodo.com/spacexs-plan-to-build-the-worlds-biggest-spaceport-could-be-an-environmental-disaster-2000803286), [Fortune — SpaceX says it's building its largest spaceport yet, committing $100 billion for a Louisiana site](https://fortune.com/2026/08/27/spacex-largest-spaceport-100-billion-louisiana-expansion/), [Washington Times — 5 questions about SpaceX's new Louisiana spaceport](https://www.washingtontimes.com/news/2026/aug/26/5-questions-spacexs-new-louisiana-spaceport/), [Opportunity Louisiana (LED) — SpaceX in Vermilion Parish](https://www.opportunitylouisiana.gov/spacex), [The Conversation — The Starbase rocket testing facility is permanently changing the landscape of southern Texas](https://theconversation.com/the-starbase-rocket-testing-facility-is-permanently-changing-the-landscape-of-southern-texas-242450)

Proposal only, per standing rule — nothing built, nothing committed to.

## 2026-08-29 — nightly scouting run (WebSearch this session; WebFetch tested and, unlike every prior
session logged in this file, was NOT network-wide blocked tonight — `lailluminator.com` returned a plain
HTTP 403 (that site's own bot-protection, not the `EGRESS_BLOCKED` proxy failure logged repeatedly before),
while `legis.la.gov` fetched successfully and returned a real PDF's raw bytes/metadata [Producer: Corel PDF
Engine, created Aug 25, 2026, 7 pages] confirming the document exists and is current — but this session had
no PDF-to-text tool available to read its content, so the bill text below is still drawn from secondary
legal-summary coverage, not directly read from the primary document. Worth flagging for whoever runs this
next: egress may no longer be the blocker it was in every session from 2026-08-13 through at least 2026-08-27.)

### 17. Louisiana's own Click-to-Cancel Act (HB750/Act No. 830) filling the vacuum left by the stalled
federal FTC rule — subscription-cancellation friction as a trust/loyalty mechanism (high confidence — sharp,
newly-signed Louisiana-specific law with a fixed near-term compliance date; genuine gap versus adjacent
dark-pattern/UX literature, which doesn't test a legal mandate as the stimulus in a marketing-trust frame)
- **Gap/question:** the FTC's own federal "click-to-cancel" Negative Option Rule was vacated by the Eighth
  Circuit and remains stalled (already checked and flagged as too weak a hook in this file's 2026-08-24
  entry) — but states are stepping into that vacuum on their own, and Louisiana is one of them: Gov. Landry
  signed HB750, the Click-to-Cancel Act (Act No. 830 of the 2026 Regular Session), June 9, 2026. It requires
  any business operating in Louisiana that offers an auto-renewing subscription/purchase agreement to provide
  a cancellation mechanism that is "cost-effective, timely, and easy-to-use" and not "unreasonably burdensome
  or designed to deter cancellation," plus pre-renewal notice (at least 3 days ahead) for annual-or-longer
  terms, material changes, or trial-to-paid conversions — enforced by the Louisiana AG with civil penalties up
  to $500/violation. Compliance is required by January 1, 2027. The open question: when a company visibly
  complies with (vs. still resists/works around) a newly mandated easy-cancellation requirement, does that
  change perceived autonomy/trust and brand loyalty specifically — as opposed to just usability or re-
  engagement, which is what the existing adjacent literature measures (see saturation check below). This is a
  different mechanism from every AI/pricing-disclosure idea already logged in this file (11, 13) — it's about
  *exit* friction from an existing relationship, not entry-point disclosure or consent.
- **Why tractable soon:** the Jan 1, 2027 compliance date is about four months out from tonight — close
  enough to field a survey or vignette study capturing pre-implementation attitudes now, with a natural
  post-implementation follow-up available next year, the same shape idea 11 used for its Oct 1, 2026
  disclosure-mandate dates. This is also a live multi-state wave, not a Louisiana-only curiosity — California,
  Colorado, New York and others have their own versions — so the design and framing could be pitched either as
  Louisiana-specific (using the AG-enforcement/$500-penalty mechanism as the concrete stimulus) or as a
  national trend-piece, matching the flexibility this file's ideas 2a/6/7/10/11 already used. A saturation
  check tonight found real adjacent work — a 2026 ACM ECCE conference paper builds a 44-pattern dark-pattern
  taxonomy and measures usability (System Usability Scale) and a Human-Computer Trust Scale after a vignette
  cancellation experience — but that is HCI/UX-framed (usability, willingness to re-engage with *an*
  interface), not a marketing-journal PLS-SEM treatment of a *specific state law mandate* as the antecedent
  and brand trust/loyalty/WOM as the outcome. A follow-up search specifically for a PLS-SEM or marketing-
  journal study of a state click-to-cancel law's effect on consumer trust/switching came back empty — closest
  hits were compliance-law-firm coverage and a UX-compliance vendor's own material, not peer-reviewed
  marketing research.
- **Rough method sketch:** fits the antecedent→mediator→outcome template directly. Antecedent: experienced (or
  vignette-manipulated) ease/difficulty of cancelling a subscription — compliant one-click cancellation vs. a
  friction-laden process (calls-only, retention-offer gauntlets, etc.), which could also be framed as
  awareness of the new legal requirement itself. Mediator candidates: perceived autonomy/control over the
  relationship, or perceived corporate goodwill/trustworthiness (does an easy exit read as the company
  respecting the customer, distinct from the dark-pattern literature's usability framing). Outcome: brand
  trust, willingness to resubscribe/repurchase, positive WOM — testing whether easy exit *increases* loyalty
  (the "confident commitment" hypothesis some retention-marketing practitioners already argue informally) or
  simply accelerates churn, which is a genuinely open empirical question. Plausible moderator: subscription
  category (utility/streaming vs. something higher-stakes like gym memberships, which have their own older,
  separate cancellation-friction reputation) or prior negative-cancellation-experience history. Study 1 (AI-
  assisted content analysis of the bill's legislative record, consumer complaints to the LA AG's office if
  public, and national press coverage of the broader state-law wave) could map the "why this law now" framing
  before a Study 2 vignette-survey tests the trust/loyalty model — same two-study shape as the other active
  papers.
- **Human-subjects flag:** Study 1 as scoped (legislative record, public AG complaint data if available, news
  coverage) is public-record content analysis, no IRB concern. Any Study 2 vignette-survey work measuring real
  respondents' trust/loyalty judgments is primary human-subjects data collection and would need IRB approval
  before proceeding — flagging per standing repo rule, not building toward it.
- **Target venue:** Journal of Consumer Marketing or Journal of Consumer Affairs (consumer-protection-mandate
  framing fits both); Journal of Public Policy & Marketing is a plausible alternate given the state-AG-
  enforcement angle, consistent with several of Britton's other JPP&M-track ideas in this file.
- Leads (mostly WebSearch-summarized secondary coverage; the enrolled Act itself was confirmed to exist and be
  current via a direct WebFetch — see session note above — but its text wasn't machine-readable this session):
  [Regulatory Oversight/Foley — Companies Doing Business in Louisiana Must Prepare for New 'Click-to-Cancel
  Act'](https://www.regulatoryoversight.com/2026/06/companies-doing-business-in-louisiana-must-prepare-for-new-click-to-cancel-act/),
  [Lexology — same summary, syndicated](https://www.lexology.com/library/detail.aspx?g=412a83c6-2a56-4919-a85b-f48aa4cc3b9f),
  [Louisiana Legislature — HB750 enrolled Act No. 830, 2026 Regular Session (PDF, confirmed live via WebFetch,
  not text-extracted)](https://www.legis.la.gov/Legis/ViewDocument.aspx?d=1481459),
  [LegiScan — Louisiana HB750 (2026) bill history/status](https://legiscan.com/LA/bill/HB750/2026),
  [Arnall Golden Gregory — State Wave of Click-to-Cancel Rules](https://www.agg.com/news-insights/publications/state-wave-of-click-to-cancel-rules/),
  [Kronenberger Rosenfeld — Court Blocks Click-to-Cancel, federal rule vacatur](https://kr.law/news/article-detail/court-blocks-click-to-cancel-halting-federal-consumer-protection-against-unfair-subscription-practices),
  [ACM ECCE 2026 — "Dark patterns in subscription service cancellation processes"](https://dl.acm.org/doi/10.1145/3746175.3746211)

Proposal only, per standing rule — nothing built, nothing committed to. Also checked tonight and set aside,
each for a specific reason rather than by default:
- **Data-center water usage/aquifer opposition** (Meta's Richland Parish "Hyperion" expansion drawing on the
  Mississippi River Alluvial Aquifer, no state body monitoring usage over time) — real and current, but this
  is the same actor, same site, and same opposition dynamic DATA_CENTER_PAPER's corpus already covers; it
  reads as another antecedent/theme within that paper's existing national-opposition design (like the RTCC and
  CCS-legislative-session items set aside in prior sessions), not a structurally distinct new paper the way 1a
  (ratepayer cost-shifting, a different actor/question/outcome) was. Flagging as corpus material for whoever
  next works DATA_CENTER_PAPER, not writing it up standalone.
- **AI companion-chatbot regulation and parasocial trust/dependency** — genuinely fresh regulatory wave (12
  states with companion-chatbot laws by mid-2026, Oregon's private right of action), and this file's own
  Louisiana-relevance standard means checking Louisiana's own "AI Bill of Rights" (HB734), which would have
  covered companion chatbots specifically. Checked and it does NOT hold up as a Louisiana hook — HB734 was
  withdrawn March 30, 2026 and never became law. Separately, a saturation check found the disclosure-and-trust
  mechanism itself is already a more active experimental literature than expected — multiple field experiments
  already show chatbot-identity disclosure lowering trust/purchase behavior (one cited a 79.7% purchase-rate
  drop), on top of the AI-ad-disclosure literature already flagged in this file's idea 14. Set aside on both
  counts, not just one.
- **Retail facial recognition (Kroger, Walgreens, Walmart BIPA suits; Kroger's abandoned "targeted coupon"
  facial-recognition plan)** — a real, live consumer-backlash story with Congressional attention (Warren/Casey/
  Tlaib), but a saturation check found a fairly active existing marketing-academic literature already
  (facial-recognition-payment adoption studies in Information Systems Research and Humanities & Social Sciences
  Communications, a 2026 systematic literature review on facial recognition + neuromarketing specifically), and
  the dynamic-pricing angle of it overlaps substantially with idea 11 (surveillance pricing) already logged
  2026-08-24. Not distinct enough from existing coverage, both academic and within this file.
- **Louisiana's 2024 gubernatorial veto of a political-deepfake bill** — turned up in an early search and
  looked promising, but checking the date showed it's June 2024 news, not a 2026 hook; ruled out as stale.
- **Stablecoin/crypto-debit-card marketing framed to dodge disclosure rules** — the classification-loophole
  mechanism that made idea 15 (prediction markets) work doesn't hold here: 2026 coverage shows stablecoin
  regulation (the GENIUS Act framework) converging toward *more* disclosure and licensing, not a gap
  advertisers are exploiting. Mechanism doesn't match the story; ruled out.

## 2026-08-30 — nightly scouting run (WebSearch this session; WebFetch attempted twice against
`journals.uchicago.edu` JACR forthcoming-issue pages and blocked both times with a plain HTTP 403 — that
site's own bot-protection, the same shape of block `lailluminator.com` gave in the 2026-08-29 session, not
the network-wide `EGRESS_BLOCKED` proxy failure from earlier sessions. So the special-issue details below
are WebSearch-summarized secondary/indexed text, cross-checked across three independent queries that all
returned matching specifics, not a direct read of the primary CFP page.)

### 18. A methods/protocol paper on Britton's own six-phase AI-assisted thematic analysis workflow, targeted
at JACR's "AI in the Consumer Marketplace" special issue (moderate confidence — a real, dated, well-matched
venue opportunity that needs essentially no new primary data collection, but a genuine and growing adjacent
literature on LLM-assisted thematic analysis already exists, so this is a narrower, more defensible gap than
a first-mover claim)
- **Gap/question:** the *Journal of the Association for Consumer Research* has an open special issue, "AI in
  the Consumer Marketplace" (Vol. 13, Issue 3; editors Bernd Schmitt, Ana Valenzuela, Reto Hofstetter, and
  Luca Cian), that explicitly names "what standards ensure transparency and reproducibility in AI-assisted
  research (prompt reporting, model documentation, validation practices)" as a topic of interest, alongside
  "how can GenAI tools be used for theory abstraction, stimuli creation, or qualitative coding." Britton's
  team already has exactly this in hand and already tested across five live projects: the six-phase
  AI-assisted thematic analysis workflow in `Claude_Knowledge/Thematic Analysis/AI_Assisted_TA_Shared_
  Method.md` and `Study1_AI_Thematic_Analysis_Publishable_Protocol.md`, including the explicit human-only
  Phase 3 safeguard (and the one documented, reasoned exception for `FLOCK_CAMERAS_PAPER`) that is itself a
  concrete, defensible answer to the CFP's transparency/reproducibility question. A saturation check tonight
  found this is **not an empty lane**: there is a real and growing published literature on LLM-assisted
  thematic analysis specifically — De Paoli 2024 (Sage, *Field Methods* per the DOI path, on the limits of
  using an LLM for inductive TA of interview transcripts), a 2026 Springer Nature *Discover AI* piece asking
  whether LLMs can code text for TA, several PMC/arXiv papers comparing LLM-vs-human coding agreement
  (kappa/Spearman figures reported), and — closest of all — a 2026 *Humanities and Social Sciences
  Communications* (Nature) paper describing "GATOS" (Generative AI-enabled Theme Organization and
  Structuring), an open-source-ML thematic-analysis workflow demonstrated across three case studies. None of
  what turned up tonight is a marketing/consumer-research-journal treatment applying a disclosed, multi-phase,
  human-AI-divided-labor protocol specifically to *public corporate/marketing-controversy content* (corporate
  statements, regulatory filings, public comments) simultaneously across several live real-world case
  studies — the closest hits are healthcare/HCI transcript-coding studies or a single open-source-tool
  demonstration paper, not a consumer-marketing methods contribution built on a track record across five
  concurrent corporate-controversy corpora. That's a real but narrower gap than "nobody has tried this," and
  should be presented to Britton with that hedge rather than as an unclaimed lane.
- **Why tractable soon:** the submission portal for this special issue opens February 1, 2027 and the first
  deadline is April 1, 2027 — about seven months from tonight, and unlike most ideas in this file, this one
  requires no new corpus, no new fieldwork, and no IRB exposure at all, because the paper's subject *is* the
  already-built and already-applied methodology, not a new empirical study. The manuscript would essentially
  be a write-up-and-generalize job over material Britton's team has already produced (the shared method docs,
  the five projects' worth of applied experience, the one documented Phase-3-exception decision as a case
  study in itself of how the team handles an edge case) rather than a from-scratch research undertaking,
  which is unusual tractability for this file.
- **Rough method sketch:** this doesn't fit Britton's usual mediated-antecedent → psychological-mediator →
  outcome / PLS-SEM template — it's a methods/protocol contribution, not an empirical consumer-behavior study,
  which is a deliberate fit to what the task brief asked to scout (AI-augmented qualitative methods) rather
  than a mismatch. A plausible shape: (1) present the six-phase workflow itself as the contribution, with the
  human-only Phase 3 rule framed explicitly as a reproducibility/validity safeguard; (2) illustrate it across
  two or three of the five live projects (e.g., Tariff, Data Center, Flock Cameras) as parallel demonstration
  cases, echoing GATOS's multi-case-demonstration structure but on marketing-controversy content instead of
  general qualitative data; (3) if reviewers would expect a quantified reliability claim, a modest inter-rater
  check (a second human coder independently reviewing a subsample of AI-proposed themes against the already-
  locked Phase 3 human calls, reporting agreement) would strengthen the transparency claim without requiring
  new primary data collection.
- **Human-subjects flag:** as scoped, this is a methods paper about an internal research workflow applied to
  already-public-record corpora — no participant data involved. If a reliability check adds a second human
  coder, that's ordinary co-author/research-team methodology practice, not human-subjects data collection in
  the regulatory sense, though this is a plain-language read, not a legal one — worth Britton (or the IRB
  office, if he wants to be certain) confirming before treating it as settled.
- **Target venue:** *Journal of the Association for Consumer Research*, "AI in the Consumer Marketplace"
  special issue (Vol. 13, Iss. 3), portal opens Feb 1, 2027, deadline Apr 1, 2027, decisions expected ~Mar
  2028, publication ~Jul 2028 — a long final timeline typical of a journal special issue, but the near-term
  action (drafting toward an April 2027 deadline) is what makes this worth flagging now rather than later.
- Leads (WebSearch-summarized secondary/indexed text only, primary CFP page blocked by 403 both times
  tonight — see session note above): [Journal of the Association for Consumer Research — Call for
  papers](https://www.journals.uchicago.edu/journals/jacr/forthcoming-13.3), [Association for Consumer
  Research — JACR](https://acrwebsite.org/jacr/), [De Paoli 2024, SAGE — Performing an Inductive Thematic
  Analysis of Semi-Structured Interviews With a Large Language Model](https://journals.sagepub.com/doi/10.1177/08944393231220483),
  [Springer Nature, Discover AI 2025/2026 — Can large language models be used to code text for thematic
  analysis?](https://link.springer.com/article/10.1007/s44163-025-00441-3), [Nature, Humanities and Social
  Sciences Communications 2026 — Thematic analysis with open-source generative AI and machine learning
  (GATOS)](https://www.nature.com/articles/s41599-026-06508-5), [arXiv — Human-AI Collaboration in Thematic
  Analysis using ChatGPT](https://arxiv.org/pdf/2311.03999)

Proposal only, per standing rule — nothing built, nothing committed to. Also checked tonight and set aside,
each for a specific reason rather than by default:
- **Louisiana Data Privacy Act (SB386, signed May 29, 2026, effective Jan 1, 2027, the state's 22nd
  comprehensive privacy law)** — real, current, and has a concrete near-term compliance date structurally
  identical to idea 17's, but a saturation check found the specific consumer-facing mechanism (an opt-out
  right for targeted advertising) sits on top of an already-substantial existing research base built around
  CCPA/CPRA since 2018–2023 (opt-out-effectiveness studies, Global Privacy Control research, survey data on
  consumer opt-out preferences). Louisiana being the 22nd state to pass a near-identical law, rather than the
  first or most distinctive, makes it hard to argue a fresh mechanism rather than one more entrant in an
  already-well-studied wave; set aside rather than force a differentiator that wasn't found tonight.
- **Louisiana's two 2026 grocery/surveillance-pricing bills, HB800 ("Make Affordable Groceries Again Act")
  and HB471 (surveillance-based price discrimination)** — both genuinely on-point (grocery pricing ties
  directly to Britton's tariff/affordability interest, and surveillance-pricing is squarely idea 11's
  mechanism), but both stalled in House committee as of their last recorded action (Feb/Mar 2026) with no
  further movement found and no effective date to anchor a before/after design — and even if either had
  passed, it would read as the same mechanism idea 11 already logged 2026-08-24, not a distinct new idea.
  Set aside on both the stalled-status and the duplication grounds.
- **Louisiana Act No. 182 (60-day advance-notice requirement before insurers cancel/non-renew property or
  auto policies, effective July 1, 2026)** — real and Louisiana-specific, but the compliance date is already
  nearly two months in the past as of tonight, losing the clean prospective before/after window this file
  otherwise looks for, and insurer-cancellation trust/switching behavior is a long-established research area
  in insurance/marketing journals; no distinct new mechanism found to justify treating it as a fresh gap.
- **The Louisiana PSC's Aug 12, 2026 ruling blocking a subpoena that would have forced Meta to disclose data
  center economic-impact and power-demand documentation, and the related ratepayer-cost-exposure coverage
  (Entergy's pending application for 7 more gas plants, PSC decision expected Dec 16, 2026)** — real, current,
  and even has a concrete near-term decision date, but this is the same actor, same site, and same regulatory
  fight DATA_CENTER_PAPER's corpus already covers (Britton's own Meta/Richland-Parish anchor case); reads as
  corpus/update material for that already-active project, not a structurally distinct new paper, same call
  made for the water-usage/aquifer item set aside in the 2026-08-29 entry. Flagging for whoever next works
  DATA_CENTER_PAPER, not writing it up standalone.
- **Louisiana's 2026 PBM (pharmacy benefit manager) reforms (reimbursement-formula floor by Mar 1, 2026, the
  $45M CVS Caremark settlement, HB1236's cost-share protections)** — real and current, but the affected
  relationship (PBM-to-pharmacy reimbursement formulas, PBM-to-insurer contracting) is a B2B/regulatory-
  compliance dynamic, not a consumer-facing marketing-communication or trust mechanism a patient/consumer
  directly experiences and evaluates; doesn't fit Britton's consumer-behavior lane without a stretch not
  attempted tonight.
- **LNG export-terminal opposition in southwest Louisiana (Venture Global's Calcasieu Pass 2 expansion,
  Commonwealth LNG's contested permit, both drawing active Cameron Parish resident opposition over safety,
  wastewater discharge, and infrastructure strain)** — real, current, and would fit Britton's industrial-
  siting-opposition interest structurally, but Britton already has three active projects in almost exactly
  this genre (data center, CCS, and SpaceX siting opposition) plus idea 5 (nuclear) already logged in this
  file; no distinct new mechanism (versus regulatory-venue-shifting, magnitude-framing, or the other codes
  already built) turned up tonight to justify a fourth or fifth entry in the same bucket rather than reading
  as more corpus material for an existing line. Worth another look only if a sharper, different mechanism
  surfaces later.
- **The August 2026 Walmart boycott (a viral creator ban) and the ongoing Target DEI-rollback boycott/"Shop
  Smart, Not Target" campaign** — real, current, and squarely about consumer trust and brand behavior, but a
  saturation check found boycott-intention and political-consumerism is already an active, recent academic
  literature (a 2026 *International Journal of Advertising* piece specifically on political identity,
  corporate response, and boycott intention turned up directly in the search), and neither story has a
  distinct Louisiana angle to differentiate it from that existing coverage.
- **Louisiana SB254 (bans retail surcharges specifically on debit-card payment, with a private right of
  action)** — real and current, but sits on top of a decades-deep existing marketing literature on
  partitioned/drip pricing and surcharge fairness perception; no fresh mechanism found tonight to distinguish
  it from that established base.

## 2026-08-31 — nightly scouting run (WebSearch this session; WebFetch tried once against `marketplace.org`
and got a plain HTTP 403 — that site's own bot-protection, same shape of block `lailluminator.com`/
`journals.uchicago.edu` gave in the two prior sessions, not the network-wide `EGRESS_BLOCKED` proxy failure
from earlier in the file. Below is WebSearch-summarized, leads not primary-source-verified.)

### 19. De minimis tariff-exemption elimination and the collapse of Temu/Shein/AliExpress's "too-cheap-to-
question" value proposition — perceived pricing-legitimacy and platform trust as a tariff-shock mechanism
distinct from ideas 2a/7/9 (high confidence — sharp, multiply-dated legal timeline, real measured behavioral
shift already in industry data, no academic-marketing treatment found)
- **Gap/question:** the U.S. eliminated the "de minimis" duty-free import exemption (previously $800/
  shipment) in stages — China/Hong Kong lost it May 2, 2025, all other countries lost it August 29, 2025 — and
  that suspension has since been repeatedly re-upheld on its own legal footing, separate from the broader
  IEEPA tariff program already covered in this file's idea 7: the U.S. Court of International Trade
  specifically declined to overturn the suspension on August 13, 2026 (ruling it rests on CBP's Section
  321/Trade Facilitation and Trade Enforcement Act discretion, not the IEEPA authority the Supreme Court
  struck down in February), and the "One Big Beautiful Bill Act" separately repeals the statutory exemption
  outright, permanently, effective July 1, 2027. The result: platforms whose entire consumer proposition was
  "impossibly cheap, delivered duty-free" (Temu, Shein, AliExpress) saw 20-40% price increases and products
  disappearing from U.S. catalogs, and audience data shows it actually changed behavior, not just prices —
  Temu's U.S. audience fell as much as 62% and Shein's 47% from pre-suspension levels, both still running
  roughly 30% below baseline as of April 2026, with Target/Walmart/Amazon absorbing the displaced shoppers.
  One tracking piece (Measure Protocol) frames the remaining core as having shifted "from deal-hunting to
  trust-checking" — i.e., the shock didn't just raise prices, it appears to have changed how the *surviving*
  low-price claims from these platforms are evaluated. That's a distinct mechanism from every other tariff
  entry already logged here: not corporate causal-attribution framing at an established retailer (2a), not
  post-ruling price non-reversal on goods already in the market (7), and not a domestic-provenance/COOL
  branding question (9) — this is about an entire platform category's core value proposition (near-zero
  markup, enabled by a now-closed regulatory loophole) being revealed as artificially cheap, and whether
  that revelation itself (not just the resulting price increase) erodes trust in the platform's future price
  claims.
- **Why tractable soon, honest caveat included:** three separate fixed dates give this real temporal
  structure rather than a single vague trend: the original suspension dates (May/Aug 2025) are now over a
  year in the rearview, meaning any survey fielded now captures lived, not hypothetical, experience; the Aug
  13, 2026 CIT ruling (18 days before tonight) re-confirmed the suspension is durable, not a fluke pending
  further litigation; and the July 1, 2027 permanent statutory repeal (about ten months out) gives a genuine
  future before/after point distinct from the already-lived initial shock, useful for a longitudinal framing.
  A WebSearch saturation check tonight for prior academic or PLS-SEM treatment of de minimis elimination and
  consumer trust/switching came back empty — what exists is trade-press/logistics-industry coverage
  (SupplyChainBrain, CNBC, Newsweek, WWD, Measure Protocol's own audience-tracking data) and legal/customs-
  compliance analysis (RVIA, KPMG, Alvarez & Marsal on the CIT ruling), not a marketing-journal treatment of
  the consumer-trust mechanism. Given how new and still-unfolding the legal timeline is (the CIT ruling is
  barely three weeks old, the permanent repeal hasn't happened yet), this reads as a genuinely open gap, not
  an under-searched one. Honest caveat: the *general* tariff-driven-brand-switching consumer-survey base (the
  60%-would-switch-brands, Circana private-label-stickiness data already cited under idea 2a) is the same
  industry evidence base this idea would also draw on, so the lit review overlaps with 2a even though the
  stimulus/mechanism is different — Britton should weigh that shared evidence base explicitly if he greenlights
  both, to avoid the two papers reading as thin variations of each other in a lit review.
- **Rough method sketch:** fits the antecedent→mediator→outcome template. Antecedent: awareness/experience of
  a previously-trusted low-cost platform's price jump and product disappearance following the loophole's
  closure — measurable as an individual-difference/awareness variable in a survey of past Temu/Shein/
  AliExpress shoppers, or manipulated in a vignette (a mock product listing shown at the old vs. new price,
  framed as "duty-free" vs. "duty added"). Mediator candidates: perceived pricing legitimacy/authenticity (was
  the original low price ever a real, sustainable offer, or an artifact of a loophole), or perceived platform
  trustworthiness going forward. Outcome: platform loyalty/switching intention (to Amazon/Walmart/Target, per
  the audience data above), willingness to pay a premium at the same platform post-price-increase, or general
  skepticism toward other "too good to be true" pricing claims (a spillover-trust outcome worth testing).
  Plausible moderator: prior awareness that the low price depended on a tariff loophole (does knowing *why*
  the price rose change the trust effect, similar to 2a's/7's causal-attribution logic) or platform loyalty/
  purchase frequency pre-suspension. Survey-based PLS-SEM fits better than a TA-based Study 1 here, given
  there's no discourse corpus equivalent to the infrastructure-opposition papers — though a light Study 1
  (AI-assisted content analysis of platform reviews/social commentary on the price changes, which is
  extensive and public) could still map the trust-erosion language before a Study 2 survey.
- **Target venue:** Journal of Consumer Marketing or Journal of Retailing — a genuine companion to
  TARIFF_PAPER and idea 2a (same broad tariff-and-consumer-behavior line) but a structurally distinct
  paper (platform-level value-proposition collapse, not corporate messaging framing or COOL/provenance
  branding), not a competing use of the same design.
- Leads (unverified, WebSearch only): [SupplyChainBrain — EU to end de minimis with new customs fee in 2026](https://www.supplychainbrain.com/articles/43004-eu-to-end-de-minimis-with-new-customs-fee-in-2026), [Marketplace.org — yep, the de minimis tariff exemption is still suspended](https://www.marketplace.org/story/2026/03/03/supreme-court-tariffs-de-minimis-exemption-cheap-imports) (WebFetch blocked 403 tonight, title/date from search index only), [CNBC — Shein and Temu see U.S. demand plunge on 'de minimis' trade loophole closure](https://www.cnbc.com/2025/06/05/shein-temu-see-us-demand-plunge-on-de-minimis-trade-loophole-closure.html), [Measure Protocol — Shein & Temu After Tariffs: Where Shoppers Went](https://www.measureprotocol.com/insights/shein-temu-shoppers-after-us-tariffs), [Newsweek — 'De minimis exception': how Trump's China tariffs will hurt Temu and Shein](https://www.newsweek.com/de-minimis-exception-trump-tariff-shein-temu-2025483), [RVIA — United States Court of International Trade (CIT) upholds suspension of de minimis](https://www.rvia.org/news-insights/united-states-court-international-trade-cit-upholds-suspension-de-minimis), [KPMG — US Trade Court: IEEPA authorizes presidential rescission of de minimis exemption](https://kpmg.com/us/en/taxnewsflash/news/2026/08/us-trade-court-ieepa-de-minimis-treatment.html), [Alvarez & Marsal — USCIT upholds IEEPA suspension of de minimis treatment in Axle of Dearborn](https://www.alvarezandmarsal.com/thought-leadership/uscit-upholds-ieepa-suspension-of-de-minimis-treatment-in-axle-of-dearborn)
- **Update, 2026-09-01 (checked, no change):** rechecked for anything new since the entry above.
  Nothing has moved — the Aug 13, 2026 CIT ruling (*Axle of Dearborn v. Dep't of Commerce*) upholding
  the suspension stands, a WebSearch tonight found no Federal Circuit appeal filed against it, and the
  audience-decline figures (Temu, Shein) are still the same pre-April-2026 data points cited above, not
  fresher numbers. No update needed to the gap/method sketch; logged here rather than as a new idea.

Proposal only, per standing rule — nothing built, nothing committed to. Also checked tonight and set aside,
each for a specific reason rather than by default:
- **New York's Tariff Transparency Act (A8241/S3567), which would require a "tariff cost estimate" on new
  cars' federal Monroney window-sticker label** — a genuinely on-point mechanism (a mandated tariff-specific
  disclosure label, structurally similar to idea 11's surveillance-pricing disclosure-label logic but for
  tariffs specifically) and a real gap versus the general tariff-attribution literature, but a direct check of
  the bill's status tonight (via WebFetch on the NY Senate's own bill tracker) found it's stalled — introduced
  May 5, 2025, re-referred to the Assembly Transportation Committee January 7, 2026, no further movement since
  — too uncertain a legislative hook to anchor a study on right now, same standard this file has applied to
  other stalled bills (HB800/HB471 set aside 2026-08-30, SB246 set aside 2026-08-24). Worth rechecking if it
  moves.
- **LLM/"silicon sample" synthetic survey respondents as a methods-paper angle** (an alternative AI-augmented-
  methods idea to sit alongside idea 18's AI-assisted-TA/JACR pitch) — real and directly relevant to Britton's
  own PLS-SEM toolkit (synthetic respondents replacing or augmenting a fielded survey sample), but a saturation
  check tonight found this is thoroughly claimed already: Sarstedt et al. 2024 in *Psychology & Marketing* — a
  paper by one of PLS-SEM's own leading methodologists — is specifically titled "Using large language models to
  generate silicon samples in consumer and marketing research: Challenges, opportunities, and guidelines," and
  a wave of 2026 psychometric-audit and cross-domain-benchmark papers (several on arXiv, one explicitly finding
  LLM survey samples fabricate indirect/mediation effects on placebo paths) has followed it. Not a gap; set
  aside outright rather than logged as a candidate.
- **Hyundai's $5.8B Donaldsonville/Ascension Parish steel mill** — a real, live, well-documented Louisiana
  siting fight (air-permit fast-tracking concerns, a coalition of United Steelworkers District 13, NAACP
  Louisiana, Sierra Club Delta Chapter, and Rural Roots Louisiana demanding a longer public-comment period,
  reporting through Aug 28, 2026) that pattern-matches the same economic-benefit-claim-vs-environmental/
  procedural-justice-opposition template already active in DATA_CENTER_PAPER, CCS_PAPER, and
  SPACEX_LOUISIANA_PAPER, plus already-logged ideas 3a (LNG), 5 (nuclear), 8 (solar), and 12 (Cancer Alley
  zoning) — the same reasoning this file already applied to set aside further LNG-terminal opposition
  2026-08-30 ("Britton already has three active projects in almost exactly this genre... no distinct new
  mechanism... to justify a fourth or fifth entry"). No sharper or different mechanism than what's already
  coded turned up tonight; flagging as corpus-extension material for whoever next works DATA_CENTER_PAPER or
  CCS_PAPER (it sits closest to CCS_PAPER's industrial-permitting angle) rather than a standalone idea.
- **Orion Renewable Energy Group's 1 GW "Persimmon Energy Center" solar/storage project, North Calcasieu
  Parish** — same underlying story as the ~4,700-acre Moss Bluff solar opposition already covered under idea 8
  (2026-08-24 entry); this is a name/detail update on the same project, not a new one. No standalone write-up.
- **Meta's $17.1B multistate settlement over Instagram/Facebook's addictive design and harm to minors**
  (announced Aug 26, 2026, largest state consumer-protection settlement outside Big Tobacco, mandates
  algorithmic-feed opt-outs and overnight/school-hours notification limits for minors) — real, current, and
  squarely in the marketing-to-minors space, but it's a national story with no distinct Louisiana angle, its
  core mechanism (algorithmic-feed opt-outs/parental-consent-style protections for minors) overlaps
  substantially with idea 13's App Store Accountability Act framing already logged 2026-08-25, and a "does a
  post-scandal settlement change trust in a platform's safety claims" framing would sit on top of a very large
  existing crisis-communication/corporate-trust-repair literature this file didn't find time to fully
  saturation-check tonight — flagging as worth a closer look later rather than either logging or fully ruling
  out.

## 2026-09-01 — nightly scouting run (WebSearch only this session; did not test WebFetch/egress
tonight)

**Numbering/continuity note:** tonight's task briefing referenced "idea 19" (the de minimis/
Temu-Shein-AliExpress entry above) and a 2026-08-31 Meta-settlement flag as already logged. This
session's git worktree had branched from an older point in this file's history (before those
entries existed) and didn't have them yet when it ran, so it re-researched the de minimis question
independently — that check found no new developments since 2026-08-31 and has been folded into a
short dated update on idea 19 above, rather than duplicated as a separate entry. The two genuinely
new items below continue the real numbering (20, 21) rather than restarting from a stale 16.

### 20. Meta's $17.1B multistate minors-safety settlement — saturation check completed tonight as
requested: real, narrow gap, distinct from idea 13 (high confidence on the gap being real and
unduplicated; the caveat is that the settlement itself is six days old as of tonight, so this is
necessarily speculative about what the post-implementation literature will look like)
- **What happened, confirmed tonight:** Meta agreed Aug 26, 2026 to pay up to $17.1B to 48 states, DC,
  Puerto Rico, and other territories, settling claims it knowingly designed Instagram/Facebook to be
  addictive to minors, misled the public about the harm, and improperly collected data from
  under-13 users. Terms include a default 2-hour/day cumulative time limit for under-18 users
  (parent-overridable only), hidden like-counts on minors' posts by default, a ban on "extreme"
  beauty filters for minors, and a contractual bar on Meta making "false, misleading, or deceptive"
  statements about platform safety going forward. Meta owes the full amount unless TikTok and YouTube
  also settle and adopt comparable defaults, in which case Meta's share drops to 70%.
  Reporting since (TechCrunch, France24, Al Jazeera, Aug 26-28) converges on one specific practical
  problem: the settlement's core mechanism — determining which accounts belong to under-18 users —
  depends on age-verification technology that, per multiple outlets, "doesn't work well," with no
  reliable industry-standard method existing yet; child-safety advocates (e.g., Jean Twenge, quoted
  in coverage) flag this as the linchpin the whole settlement rests on.
- **Saturation check (the specific ask tonight):** searched directly for existing marketing/
  consumer-behavior academic literature on post-settlement platform-trust-repair in a minors-safety
  context. Found none — unsurprising given the settlement is six days old. What *does* already exist,
  and matters for scoping this honestly: (1) a well-established general corporate-trust-repair/image-
  repair literature (warmth-and-competence apology models, SEM studies showing apologies restore trust
  via perceived warmth/competence as mediators); (2) a specific, directly-relevant precedent case
  already studied — Facebook's 2018 post-Cambridge-Analytica apology-and-marketing-campaign response,
  which the general trust-repair literature already treats as a case example. So the *general
  mechanism* (corporate apology → perceived sincerity → trust restoration) is not a gap; a straight
  replication of that design on this settlement would be a weak contribution.
  **Where the real, undercovered gap sits:** the existing literature is almost entirely about
  *voluntary* corporate apologies/CSR gestures following a scandal. This case is different in a way
  that looks testable — the corrective action here is *court-mandated* (a legal settlement with
  contractual behavior requirements and a bar on future deceptive safety claims), not a chosen
  gesture, and its flagship mechanism (age verification) is *publicly and simultaneously reported as
  unreliable* even as it rolls out — meaning the "corrective action" itself may not be perceived as
  credible independent of Meta's sincerity. That's a mandated-vs.-voluntary compliance-credibility
  distinction the existing apology/image-repair literature doesn't test, and a live, dated natural
  experiment now exists to test it against (rollout is required within one year per settlement terms,
  so implementation, not just announcement, will be observable within this file's usual planning
  horizon).
- **Distinct from idea 13, confirmed:** idea 13 (App Store Accountability Act) is about a *state-law-
  mandated* age-verification/parental-consent gate applied at the *app-store* level, before download —
  a friction-at-acquisition mechanism, with the open question being whether that friction changes
  perceived trustworthiness and download/purchase behavior. This Meta entry is about a *company's own*
  account-level enforcement following a *litigation settlement* (not a legislature), applied to
  *existing* users post-signup, with the open question being whether mandated (vs. voluntary) corrective
  action under public skepticism about its own technical credibility produces trust repair or backlash.
  Different regulatory instrument (litigation settlement vs. statute), different point in the user
  lifecycle (existing account vs. pre-download), different literature gap (mandated-compliance
  credibility vs. store-level friction). Not a duplicate — a real, separate gap.
- **Rough method sketch:** fits the antecedent→mediator→outcome template. Antecedent: exposure to/
  awareness of the settlement's mandated changes, framed as either court-imposed (mandated) or
  reframed as a voluntary safety initiative (manipulable in a vignette holding the actual changes
  constant and varying only the mandated-vs.-voluntary framing — a clean 2-cell or 2x2 design).
  Mediator candidates: perceived sincerity/corporate insincerity (from the existing apology
  literature) and, as the novel addition, perceived implementation credibility (does the parent/user
  believe the age-verification mechanism will actually work, given it's being reported as unreliable
  in the same news cycle). Outcome: trust in the platform, continued-use intention for parents of
  minors specifically, support for the settlement/regulatory approach generally. Plausible moderator:
  parent vs. non-parent respondent, or prior awareness of the age-verification-technology-doesn't-work
  reporting. Given the settlement rolls out over the coming year, a Study 1 (AI-assisted content
  analysis of coverage/advocacy reaction as it accumulates) tracking how the "mandated but maybe
  unworkable" frame develops in public discourse, feeding a Study 2 (PLS-SEM survey) once rollout is
  underway, would let this follow the same two-study shape as the other active papers rather than
  requiring everything fielded at once.
- **Human-subjects flag:** Study 1 as scoped (settlement documents, news coverage, advocacy statements)
  is public-record content analysis, no IRB concern. Any Study 2 survey of parents (or, worse, minors)
  is primary human-subjects data and would need IRB approval before proceeding — flagging per standing
  repo rule, not proceeding past the idea stage.
- **Target venue:** Journal of Public Policy & Marketing (regulatory/settlement-compliance framing) or
  Journal of Consumer Affairs (consumer-protection angle); Journal of Advertising or Journal of Business
  Ethics are plausible alternates given the "false/misleading safety claims" contractual language, which
  edges toward corporate-communication-ethics territory.
- Leads (unverified, WebSearch only): [NPR — Meta, states agree to $17 billion settlement in child safety trial](https://www.npr.org/2026/08/26/nx-s1-5944781/meta-settlement-child-safety-lawsuit), [Axios — Meta agrees to $17 billion settlement in states' Facebook, Instagram lawsuit](https://www.axios.com/2026/08/26/meta-lawsuit-settlement-states-facebook), [CNBC — Meta $17 billion settlement mandates new safeguards for minors](https://www.cnbc.com/2026/08/28/new-meta-safeguards-teens.html), [TechCrunch — Meta's $18B child-safety deal hinges on age-verification tech that doesn't work well](https://techcrunch.com/2026/08/26/metas-18b-child-safety-deal-hinges-on-age-verification-tech-that-doesnt-work-well/), [France24 — Meta's teen safety deal runs into an unsolved problem: proving age](https://www.france24.com/en/live-news/20260828-meta-s-teen-safety-deal-runs-into-an-unsolved-problem-proving-age), [Al Jazeera — Meta's $18bn settlement: how social platforms will change for child users](https://www.aljazeera.com/features/2026/8/27/metas-18bn-settlement-how-social-platforms-will-change-for-child-users), [The Conversation — changes to Facebook and Instagram are key part of Meta's $17B settlement](https://theconversation.com/changes-to-facebook-and-instagram-are-key-part-of-metas-17b-settlement-with-the-states-over-harm-to-teens-290582)

### 21. "Made in USA" claim proliferation under tariff pressure, against a *declining* baseline of
consumer persuadability and a live 2026 FTC truthful-advertising crackdown (moderate confidence —
genuine gap versus PLS-SEM literature on origin labels specifically, but sits inside a very old
country-of-origin research tradition, and the sharpest baseline data point is now a year old, not
fresh)
- **Gap/question:** two 2026 trends are pulling in opposite directions on the same claim. On one side,
  tariffs are pushing more brands to advertise domestic origin than ever (retailers and manufacturers
  citing tariff exposure as a reason to lean into "Made in USA" positioning, echoed by a March 2026
  White House executive order, "Ensuring Truthful Advertising of Products Claiming to Be Made in
  America," directing the FTC to prioritize enforcement, followed by an actual FTC enforcement sweep in
  April 2026 — three settlements and two closing letters over U.S.-origin claims). On the other side, The
  Conference Board's own survey work (n=3,000 US adults) found the persuasive power of "Made in USA" on
  purchase intention fell 18% since 2022 — consumers are, if anything, growing more skeptical of the
  claim at the exact moment more companies are making it under enforcement scrutiny. The open question:
  does *awareness that "Made in USA" claims are being actively investigated/found false* (enforcement
  salience) function like a spillover-skepticism effect — making consumers discount even accurate,
  verifiable claims more heavily — and does claim *specificity* (a vague blanket "Made in USA" vs. a
  specific, checkable claim like "assembled in Ohio from US-sourced steel") moderate that discounting,
  the same vague/specific distinction TARIFF_PAPER's Study 1 already codes for price-increase-cause
  attribution, just applied to origin claims instead.
- **Why tractable soon, honest caveat included:** the regulatory hook (EO March 2026, FTC sweep April
  2026) is a live, ongoing enforcement priority, not a one-off event, so awareness of "Made in USA"
  claims being scrutinized is plausibly current and rising, not a settled backdrop. The honest caveat:
  the sharpest quantitative data point (the 18%-decline figure) comes from an August 2025 Conference
  Board report, over a year old as of tonight, not a fresh 2026 data point — this reads more as an
  already-existing baseline condition that the 2026 enforcement wave is landing on top of, rather than
  a single fresh event the way idea 7's Supreme Court ruling or idea 19's de minimis closure are. A
  WebSearch saturation check tonight for a PLS-SEM or academic-marketing treatment of this specific
  claim-specificity/enforcement-salience-skepticism mechanism came back empty — what exists is general
  country-of-origin/ethnocentrism research (a decades-old, heavily-studied tradition, unlike the newer
  gaps elsewhere in this file) and general AI-content-label/authenticity-trust studies, neither of
  which tests this specific "enforcement-salience discounts even true claims" mechanism.
- **Rough method sketch:** experimental (vignette) design fits well. Manipulate (1) claim specificity
  (blanket "Made in USA" vs. specific/verifiable sourcing detail) and (2) enforcement-salience priming
  (a news snippet about the FTC's Made-in-USA crackdown present vs. absent) in a 2x2, measuring
  perceived claim credibility as the mediator and purchase intention/willingness-to-pay premium as the
  outcome. Plausible moderator: general skepticism toward advertising, or tariff-policy awareness.
- **Target venue:** Journal of Consumer Marketing or Journal of Advertising — a country-of-origin-
  labeling study with a live regulatory-enforcement twist, distinct from TARIFF_PAPER's messaging-
  attribution focus and from idea 9's shrimp/provenance-certification design (that one is about a
  positive, official state-certification label; this one is about a legally-regulated but
  self-declared, non-certified origin claim under active-fraud-enforcement conditions — a different
  credibility mechanism).
- Leads (unverified, WebSearch only): [The Conference Board — US consumers less swayed by "Made in USA"](https://www.conference-board.org/press/consumers-less-swayed-by-made-in-america), [Fibre2Fashion — 18% decline in Made in USA influence since 2022](https://www.fibre2fashion.com/news/association-news/conference-board/18-decline-in-made-in-usa-influence-since-2022-tcb-survey-304582-newsdetails.htm), [Axios — why the "buy American" movement is fading for US consumers](https://www.axios.com/2025/08/11/buy-american-products-study), [White House — Ensuring Truthful Advertising of Products Claiming to Be Made in America](https://www.whitehouse.gov/presidential-actions/2026/03/ensuring-truthful-advertising-of-products-claiming-to-be-made-in-america/), [Global Policy Watch — FTC sweep on "Made in the USA" claims](https://www.globalpolicywatch.com/2026/04/ftc-sweep-on-made-in-the-usa-claims/), [Arnold & Porter — FTC launches Made in the USA enforcement sweep following Trump executive order](https://www.arnoldporter.com/en/perspectives/blogs/consumer-products-and-retail-navigator/2026/04/ftc-launches-made-in-the-usa-enforcement-sweep)

Both proposals only, per standing rule — nothing built, nothing committed to. Of the two, idea 20
(Meta settlement saturation check) is the one tonight's brief specifically asked for and is the
stronger: a real, confirmed-undupicated gap with a clean distinction from idea 13. Idea 21
(Made-in-USA) is real and undupicated at the specific mechanism level, but sits inside a much
older, heavily-trodden general literature (country-of-origin labeling), so Britton should weigh
novelty carefully before greenlighting. Also checked tonight and set aside: a Louisiana
coffee-roaster tariff-relief non-pass-through angle (coffee/cocoa tariff-exempted Nov 2025, but
retail prices still up 17-23% YoY as of tonight's search) — this is close enough to both idea 7's
price-stickiness mechanism and the coffee-roaster angle already explicitly rejected in this file's
2026-08-27 entry to not be a distinct new idea; and an AI-companion-chatbot/minors-safety angle
(FTC inquiry into Character.AI, OpenAI, Meta, Snap, Alphabet, xAI chatbots, open since Sept 2025;
California's SB 243 effective Jan 1, 2026) — real and adjacent to idea 20's Meta settlement, but
the FTC inquiry and state law are both about a year old already and the space is already crowded
with wrongful-death litigation and press coverage, reading as a weaker, less fresh hook than idea
20 tonight rather than a distinct addition.

## 2026-09-02

### 22. Tariff-refund windfall retention — corporate distribution decisions on IEEPA refunds as a live distributive-fairness test (moderate-high confidence — real and undupicated, but close enough to the existing tariff-messaging line to need explicit differentiation from idea 21)

- **Gap/question:** following the Supreme Court's February 2026 IEEPA ruling, the government has
  refunded roughly $100–168B in tariffs directly to importers (Walmart $2.9B, Target $994M, Apple
  ~$2.2B, Ford $1.3B, Home Depot $730M, Nike $684M, Amazon $640M). Sen. Warren sent public letters
  (mid-to-late August 2026) pressing seven companies to pass those refunds on to the consumers who
  actually paid the tariff-inflated prices. Corporate responses are now on the record and split:
  UPS/FedEx/DHL committed to rolling consumer refunds with dedicated portals; Amazon said refunds only
  in "limited circumstances" it can trace to specific customers; Walmart's CFO said refunds would go to
  earnings, not customers. This is a clean, currently-forming corpus of contrastive corporate
  statements on a live fairness question — distinct mechanism from idea 21 (which is about claims-
  credibility on "Made in USA" labeling, not about who keeps a refund).
- **Why tractable soon:** the refund wave and the Warren letters are both within the last few weeks;
  CFO statements are already quoted verbatim in press coverage and earnings-call transcripts, so a
  contrastive-statement corpus can be assembled now without waiting on more events to happen.
- **Rough method sketch:** antecedent = corporate refund-distribution decision/framing (full pass-
  through vs. partial/traceable-only vs. retain-as-earnings) → mediator = perceived distributive/
  procedural fairness (windfall-retention framing) → outcome = brand trust, repurchase intention, or
  willingness to boycott; candidate moderator = perceived corporate market power, or political
  ideology (flagged as a real confound risk, since tariff politics are partisan — worth Britton's
  attention if this moves forward). Data: Warren's letters and company replies, earnings-call
  transcripts, news coverage (NPR, CNN, Fortune, Newsweek).
- **Target venue:** *Journal of Consumer Affairs* (official journal of ACCI) — strong, specific fit
  for consumer-policy/distributive-fairness work; *Journal of Public Policy & Marketing* as the
  alternative for a more marketing-strategy framing.
- **Honest differentiation note (from the scouting session that found this):** this sits close enough
  to both the existing TARIFF_PAPER line and to idea 21 that it risks reading as a variation rather
  than a new idea — worth pitching to Britton explicitly as "windfall-retention fairness" (who keeps a
  refund) vs. idea 21's "claims-credibility" (is a labeling claim true) framing, so he can judge
  whether it's differentiated enough to run alongside idea 21 rather than instead of it.

### Refresh, not a new idea: idea 1/1a's ratepayer cost-shifting angle has new, sharper material

Idea 1a (Louisiana data-center ratepayer cost-shifting, first logged 2026-08-13/14, referenced several
times since) now has substantially fresher and more specific evidence than what's in the file already:
the Louisiana PSC fast-tracked Entergy Louisiana's application to triple gas plants (10 total, ~7.5 GW
— over 6x New Orleans peak demand) to power Meta's Hyperion data center in Richland Parish; regulators
recently **killed a subpoena** that would have forced Meta to disclose more about its plans/costs;
Union of Concerned Scientists and the Alliance for Affordable Energy now estimate ratepayers could see
**$8–13/month** increases, with hundreds of millions to billions in costs shifted onto non-beneficiary
customers; and the PSC's **final vote is set for December 16, 2026** — giving this a concrete,
near-term endpoint and a growing comment/advocacy corpus through fall 2026. This sharpens 1a's
transparency-withholding/distributive-injustice mechanism (the killed subpoena is a strong antecedent
candidate: perceived transparency-withholding by the utility/company → perceived distributive
injustice or regulatory capture → political trust erosion / support for rate-case intervention) with a
real news hook, rather than being a new numbered idea. Not logged as its own number — flagging so
whoever next picks up 1a doesn't have to re-search for what's changed since 08-14.

### Noted, not logged as a new idea: SpaceX Starbase Louisiana has substantial new corpus material

This session's SPACEX_LOUISIANA_PAPER note
(`SPACEX_LOUISIANA_PAPER/notes/2026-09-02-faa-docket-post-close-comment-batch-analysis.md`) and the
scouting pass both independently surfaced a lot of new material for the *existing* SpaceX line (idea
16, already logged 2026-08-25) rather than a new stream: the FAA's proposal to waive 13 environmental
laws for commercial launch licensing, a "Stop SpaceX" resident coalition, and — new since the FAA
docket closed — formal opposition filings from national environmental NGOs, SpaceX's own launch
competitors (Blue Origin, Rocket Lab, etc.), and a California state-agency coalition. Not logged as a
new numbered idea, since it's squarely corpus material for the already-existing, already-in-rotation
SPACEX_LOUISIANA_PAPER project, not a new research stream.

Idea 22 is a proposal only, per standing rule — nothing built, nothing committed to. Idea 20 (Meta
settlement) and idea 21 (Made-in-USA) remain from 09-01, still awaiting a greenlight call.

## 2026-09-03

### 23. Amazon's "secret ad-auction surcharge" FTC lawsuit — B2B deception exposure as a trust-spillover shock to consumer belief in "Sponsored" labels (high confidence — brand-new, three days old at time of scouting, no academic treatment exists yet)

- **Gap/question:** on August 31, 2026, the FTC and 22 state AGs sued Amazon, alleging that for 7+
  years Amazon told advertisers it ran a "second-price" Sponsored Products/Brands/Display auction
  (winner pays "one cent more than the next highest bidder") while in practice charging advertisers
  close to their own winning bid ~80% of the time — effectively a covert first-price auction,
  extracting what the complaint frames as tens of billions in extra ad spend from 1M+ brands/sellers.
  This is a B2B deception story on its face, but it opens an untested B2C question: when a platform is
  publicly revealed to have lied to *advertisers* about how its "Sponsored" listings are priced, does
  that spill over into *consumers'* trust that the "Sponsored" vs. organic distinction on the same
  search results page means anything — i.e., does institutional deception exposed at one level
  (advertiser-facing auction mechanics) erode belief in a disclosure label the same platform shows
  consumers? A saturation check found adjacent literature (influencer sponsorship-disclosure/trust; an
  arXiv paper on AI shopping agents discounting "Sponsored" labels) is about human endorsers or
  algorithmic agents, not a platform's own documented, litigated auction-deception as a spillover-
  distrust cue for ordinary consumers evaluating search results generally.
- **Why tractable soon:** the lawsuit is dated (Aug 31, 2026); the complaint quotes internal Amazon
  documents admitting disclosure would cause "irrevocable damage to advertiser trust"; Amazon's public
  rebuttal is already on record — a contrastive-statement corpus (FTC complaint language vs. Amazon's
  defense) exists today. Litigation will generate ongoing docket/press material as it proceeds.
- **Rough method sketch:** antecedent = awareness of the FTC's auction-deception allegations
  (news-vignette manipulable) → mediator = perceived platform integrity/institutional trust (distinct
  from ad-specific trust) → outcome = trust in "Sponsored"-labeled results specifically, general
  platform trust, purchase intention on Amazon vs. switching to Walmart. Candidate moderator: prior
  Amazon loyalty/Prime tenure. Study 1 (AI-assisted content analysis of complaint text, Amazon's
  response, social/press reaction) → Study 2 (PLS-SEM or vignette survey) — the usual two-study shape.
- **Target venue:** *Journal of Consumer Marketing* or *Journal of Retailing and Consumer Services*
  (retail-platform trust framing); *Journal of Public Policy & Marketing* as an alternate given the
  live FTC-enforcement angle.
- **Sources:** [FTC press release, Aug 31, 2026](https://www.ftc.gov/news-events/news/press-releases/2026/08/ftc-states-sue-amazon-over-secret-ad-surcharge-scheme), [TechCrunch](https://techcrunch.com/2026/08/31/ftc-accuses-amazon-of-running-a-secret-ad-surcharge-scheme-in-new-lawsuit/), [CNBC](https://www.cnbc.com/2026/08/31/amazon-ftc-lawsuit-advertisers.html), [Amazon's response](https://www.aboutamazon.com/company-news/amazon-ftc-sponsored-ads-lawsuit-response), [Marketing Dive](https://www.marketingdive.com/news/amazon-hid-surcharges-on-ad-auctions-alleges-ftc-complaint/829274/), [NPR](https://www.npr.org/2026/08/31/nx-s1-5950482/ftc-amazon-advertising-lawsuit)
- **Note:** a related, narrower angle (semiconductor Section 232 tariffs and silent price pass-through
  in electronics) was checked and explicitly ruled out as its own idea — same mechanism TARIFF_PAPER's
  Study 1 already codes for, just a new product category. Flagging only as a possible future
  corpus-extension for TARIFF_PAPER, not logged separately.

### 24. Louisiana's insurer premium-transparency mandates (HB148 "previous premium" disclosure, live now; Act 428's full rate-transparency report, effective Jan 1 2027) — a Louisiana-specific price-disclosure shock inside an active insurance-crisis narrative (high confidence — Louisiana-specific, dated, no PLS-SEM treatment found)

- **Gap/question:** Louisiana's property/auto insurance market has been in a well-documented
  affordability crisis (nonrenewals, insurer exits, coastal unavailability). Two new disclosure
  mandates are now live or imminent: HB148 already requires insurers, on 2026 renewals, to show the
  customer's *previous premium side-by-side with the new one* — a first-time forced comparison point;
  Act No. 428 (2025 Regular Session) goes further, requiring insurers to file an annual rate-
  transparency report breaking a premium down into loss/expense/profit shares, effective **January 1,
  2027**, with Commissioner Temple's implementing Bulletin 2026-05 already issued (March 2026). Open
  question: does forced premium-comparison and cost-component disclosure — landing inside an active
  "why is Louisiana insurance so broken" media narrative — increase perceived fairness/trust and
  shopping/switching intention, or backfire by making already-salient price increases feel more like
  betrayal (a distributive-fairness mechanism, in an untouched product category: annual-cycle,
  high-stakes, low-frequency insurance rather than retail/subscription/algorithmic pricing). A
  saturation check found the closest prior work is the UK FCA's 2016-era field trials on showing "last
  year's premium next to this year's" (UK-specific, pre-dates the Louisiana crisis narrative entirely)
  — no PLS-SEM or U.S./Louisiana marketing-journal treatment of this mechanism was found.
- **Why tractable soon:** HB148's comparison-disclosure is already appearing on real renewal notices
  this year (immediate corpus/survey-timing opportunity); Act 428's fuller mandate has a fixed Jan 1,
  2027 date (~4 months out), giving a genuine before/after window. Commissioner Temple, Triple-I, and
  the Louisiana Dept. of Insurance are all actively producing public commentary right now.
- **Rough method sketch:** antecedent = exposure to the previous-vs-new-premium disclosure (and/or the
  fuller cost-breakdown report), manipulable in a vignette or measured as real awareness in a survey of
  Louisiana homeowners. Mediators: perceived distributive fairness and perceived insurer transparency/
  trustworthiness as parallel candidates. Outcome: shopping/switching intention, trust in insurer,
  support for further LDI regulation. Moderator: prior nonrenewal experience or coastal-parish
  residence. PLS-SEM survey fits better than a TA-heavy Study 1, though a light Study 1 coding LDI
  bulletins, Triple-I/insurer statements, and news coverage could map the "crisis narrative vs.
  reform-is-working" framing split evident in coverage itself.
- **Target venue:** *Journal of Public Policy & Marketing* (regulatory-disclosure-mandate framing,
  consistent with several of Britton's other JPP&M-track ideas) or *Journal of Consumer Affairs* given
  the consumer-protection angle.
- **Sources:** [Insurance Journal — Louisiana insurers must disclose prior policy premiums under controversial new law](https://www.insurancejournal.com/news/southcentral/2025/07/15/831755.htm), [Insurance Journal — New law orders Louisiana insurers to show prior policy premiums](https://www.insurancejournal.com/magazines/mag-features/2025/08/04/834138.htm), [Live Insurance News](https://www.liveinsurancenews.com/louisiana-renewal-notices-higher/8572159/), [Insurance Business — Louisiana urges annual insurance market data in new rate transparency push](https://www.insurancebusinessmag.com/us/news/risk-compliance-legal/louisiana-urges-annual-insurance-market-data-in-new-rate-transparency-push-577417.aspx), [LDI Bulletin 2026-05 PDF](https://ldi.la.gov/docs/default-source/documents/legaldocs/bulletins/bul2026-05-cur-ratetransparencyrep.pdf), [Fox 8 — Louisiana homeowners still trapped in insurance crisis](https://www.fox8live.com/2026/06/02/louisiana-homeowners-still-trapped-insurance-crisis-hurricane-season-begins/), [Yahoo/Triple-I — reforms begin to deliver rate relief but challenges remain](https://finance.yahoo.com/healthcare/articles/triple-louisiana-insurance-reforms-begin-152700682.html)

### 25. NY's AI Transparency in Advertising Act (synthetic-performer disclosure mandate, effective June 9, 2026) as a specific stimulus for an AI-ad-trust study (moderate confidence — real, dated, state-mandated hook, but sits in the file's most crowded adjacent literature; logging with an explicit weakness flag rather than pushing it)

- **Gap/question:** NY's law (signed Dec 11, 2025, effective June 9, 2026) is the first state statute
  specifically requiring "conspicuous disclosure" when an ad features a synthetic/AI-generated
  performer — distinct from the FTC's general endorsement-rule enforcement (Operation AI Comply, 12+
  actions in 2026, treating undisclosed virtual-influencer endorsement as deceptive because "the
  audience is being asked to trust a relationship that does not exist"). The narrow open question: does
  a *mandated, standardized* synthetic-performer disclosure label (vs. a voluntary or ad-hoc AI-content
  notice) change perceived source credibility and purchase intention differently than the existing
  AI-disclosure literature has tested — echoing the "real mandate as stimulus" logic already used for
  ideas 11, 13, and 17.
- **Honest caveat (why this is the weakest of tonight's three):** the AI-ad-disclosure-and-trust space
  is, per this file's own repeated saturation checks (ideas 14, and 20's adjacent notes), already
  fairly active — a Tandfonline "Disclaimer! This Content Is AI-Generated" study, a ScienceDirect
  generative-AI-service-ads paper, an American Impact Review systematic lit review — and overlaps with
  idea 14's Coca-Cola AI-washing/booing entry. The differentiator (a state-mandated label for synthetic
  *performers* specifically, not general AI-generated content) is real but narrow, similar in shape to
  how idea 11 was flagged as "a narrower gap than it first looks."
- **Target venue:** *Journal of Advertising* or *Journal of Consumer Marketing*.
- **Sources:** [Dynamis LLP — AI Disclosure Rules 2026](https://www.dynamisllp.com/knowledge/ai-disclosure-in-2026-recent-developments-and-practical-steps-for-brands-and-influencers), [Duke Undergraduate Law Review — synthetic performers in digital advertising](https://www.dukeundergraduatelawreview.com/online-journal/4zpxec24o44zuz07rpgbexesztttyi), [Hollywood Branded — FTC AI influencer compliance](https://blog.hollywoodbranded.com/what-the-ftc-taught-hollywood-branded-about-ai-influencer-compliance), [thestacc.com — FTC AI Disclosure Rules 2026](https://thestacc.com/blog/ftc-ai-disclosure-rules-2026/)

Ideas 23-25 are proposals only, per standing rule — nothing built, nothing committed to. Also checked
tonight and explicitly not written up: multimodal AI thematic analysis (video/image coding) as an
idea-4/18 extension — real 2026 commercial momentum (ATLAS.ti multimodal support, Conveo AI-moderated
video interviews) but reads as a crowded, vendor-driven capability space without a sharp enough
academic-gap differentiator. No material found tonight that sharpens or refreshes any pre-existing
entry (unlike 09-02's 1a/SpaceX refreshes) — 23-25 are genuinely new mechanisms/objects. Ideas 20, 21,
22 remain from prior nights, still awaiting a greenlight call.

## 2026-09-04 — nightly scouting run (WebSearch only this session; did not test WebFetch/egress
tonight — treat sourcing below as WebSearch-summarized leads, not primary-source-verified, consistent
with every prior entry in this file). Checked ideas 20-25 for anything that would change their
assessment — found nothing materially new on any of them tonight; not re-logged or refreshed, per
standing instruction.

### 26. The FTC's "Active Listening" case (Cox Media Group) as a real-world debunking shock to the
widespread "my phone is listening to me" belief — advertising-trust spillover, not just belief mapping
(high confidence — genuinely new stimulus, no prior test of exposure-to-a-debunking-case found; the
underlying belief itself is already well-mapped academically, which is an honest scoping note, not a
disqualifier)
- **Gap/question:** the FTC finalized orders against Cox Media Group (CMG) and two smaller firms
  (MindSift, 1010 Digital Works) on August 27, 2026 — about a week before tonight — over a marketing
  service branded "Active Listening" that CMG sold to advertiser-clients on the claim it could target
  localized ads based on conversations picked up by consumers' smart devices, with consumers supposedly
  having "opted in" via ordinary app terms-of-service. The FTC's finding: the service never listened to
  anyone or used voice data at all — it was resold, marked-up email-list data from data brokers, sold
  under a fabricated capability. CMG pays $880,000; MindSift and 1010 Digital Works pay $25,000 each, for
  consumer redress. This lands squarely on top of a well-documented, widespread belief: cross-national
  academic survey work (Segijn, Strycharz, Turner & Opree, 2024/2025, published via Sage) finds roughly
  48% of Americans believe their phones are actively listening to conversations for ad-targeting purposes
  — a belief experts broadly agree isn't supported by technical evidence, but that persists via priming,
  confirmation bias, and misattribution. That existing research maps the *belief itself* thoroughly, but
  doesn't (and couldn't, since this case is a week old) test what happens to the belief, or to broader
  trust in digital/targeted advertising, when a real, FTC-confirmed case surfaces that is neither a clean
  debunking nor a clean confirmation — a company really *did* try to sell exactly the capability the myth
  describes, and got caught faking it rather than actually having it. That ambiguity (proof someone tried,
  proof it didn't technically work) is a different exposure stimulus than either "here's why phones can't
  listen" (pure debunking) or "here's proof they do" (pure confirmation), and isn't something the existing
  belief-mapping literature has had a live case to test against.
- **Why tractable soon:** the finalized-order date (Aug 27, 2026) is current, and coverage already exists
  with concrete, quotable numbers and plain-language framing (Yahoo Finance, TechTimes, RadioInk, Captain
  Compliance, the FTC's own release) — enough to build a vignette stimulus (a short news-style summary of
  the case) without needing to wait on further developments. A WebSearch saturation check tonight for
  existing academic/PLS-SEM work testing exposure to a real ad-surveillance-myth-adjacent enforcement case
  as a trust antecedent came back empty — what exists is the belief-prevalence mapping (Segijn et al.) and
  general AI-disclosure-and-trust literature already flagged elsewhere in this file (ideas 14, 25), neither
  of which uses this kind of ambiguous-verdict natural stimulus.
- **Rough method sketch:** fits the antecedent→mediator→outcome template. Antecedent: exposure to a
  vignette summarizing the Cox Media Group case (vs. a no-exposure control, and possibly vs. a version
  emphasizing "it was fake" alone or "a company really tried this" alone, to separate the two readings).
  Mediator candidates: change in phone-eavesdropping belief strength, or more broadly, perceived
  trustworthiness of targeted/AI-driven advertising claims generally (a spillover-skepticism construct,
  structurally similar to idea 19's "trust-checking" framing but for a different stimulus). Outcome:
  general trust in digital advertising, self-reported privacy-protective intentions (app-permission
  restriction, ad-blocker use), willingness to believe *other* AI-marketing-capability claims at face
  value. Plausible moderator: strength of prior belief in phone-listening (does the ambiguous case backfire
  for strong believers — a motivated-reasoning/continued-influence-effect risk worth testing explicitly,
  not assuming away).
- **Human-subjects flag:** any design showing the vignette to real respondents and measuring belief/trust
  change is primary human-subjects survey data and would need IRB approval before proceeding — flagging
  per standing repo rule, not proceeding past the idea stage.
- **Target venue:** *Journal of Advertising* or *Journal of Consumer Marketing* (advertising-trust framing
  fits directly); *Journal of Public Policy & Marketing* is a plausible alternate given the FTC-enforcement
  angle, consistent with several of Britton's other JPP&M-track ideas in this file.
- Leads (unverified, WebSearch only): [FTC — Cox Media Group, two other firms to pay nearly $1 million (finalized order, Aug 27, 2026)](https://www.ftc.gov/news-events/news/press-releases/2026/08/ftc-finalizes-orders-cox-media-group-two-other-firms-settling-charges-they-deceived-customers-about), [FTC — original charges (May 2026)](https://www.ftc.gov/news-events/news/press-releases/2026/05/ftc-require-cox-media-group-two-other-firms-pay-nearly-1-million-settle-charges-they-deceived), [Yahoo Finance — Cox Media Group reach settlement with FTC over fake AI ad service](https://finance.yahoo.com/sectors/technology/articles/cox-media-group-reach-settlement-132109366.html), [TechTimes — Cox Media Group fined $930K, claimed AI listened to phones](https://www.techtimes.com/articles/317217/20260526/cox-media-group-fined-930k-ftc-claimed-ai-listened-phones-sold-email-lists.htm), [Radio Ink — FTC says CMG falsified Active Listening AI ad tool](https://radioink.com/2026/05/22/ftc-says-cox-media-group-falsified-active-listening-ai-ad-tool/), [Sage/Big Data & Society — Segijn, Strycharz, Turner & Opree, "My phone must be listening!": surveillance beliefs around devices "listening" (2025)](https://journals.sagepub.com/doi/10.1177/20539517251337102), [Sage — same authors, "Conversation-Related Advertising and Electronic Eavesdropping" (2024)](https://journals.sagepub.com/doi/10.1177/20563051241288448)

### 27. Tariff-attribution as a stigma-reducing legitimizer for secondhand/resale shopping (moderate
confidence — real, current economic data tying tariffs to resale growth, but the general secondhand-
consumption/stigma literature is already substantial and recently systematically reviewed, so this is a
narrow slice of an old literature, not a fresh gap — logging with an explicit weakness flag, same
treatment this file gave idea 25)
- **Gap/question:** 2026 reporting explicitly ties tariff-driven new-goods inflation to secondhand-market
  growth — Wells Fargo economists are quoted describing households "seeking to blunt the impact of
  tariffs by buying used merchandise," US thrift-store revenue is estimated at $13.7B in 2026, and the
  broader US secondhand apparel market is estimated at $61B, up 8.2% year over year, growing several times
  faster than first-hand retail. The open question: does framing a secondhand purchase explicitly as a
  tariff-driven necessity (vs. the generic frugality/sustainability motivations the existing literature
  already studies) reduce the social stigma/perceived-status-cost of buying used, and does that in turn
  increase purchase intention or willingness to openly discuss the purchase (a word-of-mouth outcome) —
  i.e., does an external, blameless economic cause (tariffs, not personal financial hardship) function as
  a social-legitimacy shield the existing frugality-motivation framing doesn't provide.
- **Honest weakness flag:** a saturation check tonight found secondhand consumption, its motivations, and
  its stigma/legitimacy dynamics are already a substantial, recently-reviewed academic literature — a 2024
  *International Journal of Consumer Studies* systematic literature review (Gilal et al.) and a
  ScienceDirect paper on "relational legitimacy" overcoming secondhand-clothing stigma both already exist,
  alongside consumer-segment typologies (frugality-driven "thrift-seekers" vs. identity-driven
  "creativists"). The general mechanism (stigma, legitimacy, motivation) is not a gap; only the specific
  external-attribution framing (tariffs as a blameless cause, mirroring the causal-attribution logic
  already used in TARIFF_PAPER's Study 1 and ideas 2a/7/9/21 in this file) is untested, as far as tonight's
  search found — a narrower opening than most entries in this file, and one Britton should weigh against
  how differentiated a reviewer would find it from the existing stigma/legitimacy literature.
- **Why tractable soon:** the 2026 growth figures and the explicit tariff-framing in trade press (Wells
  Fargo commentary, thrift-industry revenue data) are current, but there's no fixed legal/regulatory date
  anchoring this the way most of this file's stronger entries have — it's an ongoing economic trend, not a
  single dated event, which is a real limit on how "near-term" this reads compared to ideas like 23/24.
- **Rough method sketch:** experimental (vignette) design. Manipulate purchase-justification framing
  (explicit "buying secondhand because of tariff-driven price increases on new goods" vs. generic
  budget-consciousness vs. sustainability motivation, holding the actual purchase constant) in a
  secondhand-clothing or general-goods scenario. Mediator: perceived social legitimacy / reduced
  self-stigma of the purchase. Outcome: purchase intention, willingness to disclose the purchase to
  others (a WOM/self-presentation outcome). Plausible moderator: category (clothing/fashion, where stigma
  research concentrates, vs. lower-stigma categories like books/electronics) or prior secondhand-shopping
  frequency.
- **Target venue:** *International Journal of Consumer Studies* (same venue as the existing systematic
  review — a natural but high-scrutiny home) or *Journal of Consumer Marketing*/*Journal of Consumer
  Behaviour* as alternates.
- Leads (unverified, WebSearch only): [Forbes — Resale Market 2026: From Thrift To Retail's Next Growth Engine](https://www.forbes.com/sites/richardkestenbaum/2025/12/16/resale-market-2026-from-thrift-to-retails-next-growth-engine/), [ThredUp — 2026 Resale Market and Consumer Trend Report](https://www.thredup.com/resale), [IBISWorld — Thrift Stores in the US Industry Analysis, 2026](https://www.ibisworld.com/united-states/industry/thrift-stores/5525/), [Wiley/IJCS — Gilal et al., "Secondhand consumption: A systematic literature review and future research agenda" (2024)](https://onlinelibrary.wiley.com/doi/10.1111/ijcs.13059), [ScienceDirect — "Understanding the expansion of circular markets: Building relational legitimacy to overcome the stigma of second-hand clothing"](https://www.sciencedirect.com/science/article/pii/S2352550921003420)

Both proposals only, per standing rule — nothing built, nothing committed to. Idea 26 is the stronger of
tonight's two (a genuinely fresh, ambiguous-verdict stimulus with no prior academic test found); idea 27
is real but narrow, sitting inside an already-reviewed literature, and logged with that caveat explicit
rather than oversold. Also checked tonight and set aside, each for a specific reason:
- **Louisiana SB490 ("private power" bill allowing large industrial/data-center loads to build private
  electrical networks bypassing utility regulation)** — genuinely relevant to the ratepayer-fairness
  mechanism already tracked under idea 1a, but confirmed dead for the 2026 Regular Session (no floor vote,
  no veto — it simply ran out of legislative clock) as of tonight's check. Reads as corpus/context material
  for whoever next refreshes 1a (a second, distinct mechanism — regulatory exit/self-generation, not just
  cost-allocation for facilities that stay on the grid), not a standalone idea given the dead-bill status;
  worth rechecking if reintroduced next session.
- **OpenAI's shutdown of in-chat "Instant Checkout" in ChatGPT (announced March 2026, after only ~30
  merchants integrated it)** — a real, dated agentic-commerce adoption failure, but reads as corpus/context
  material for the already-logged ideas 6 (agentic commerce delegation) and 10 (AI-answer brand exclusion)
  rather than a distinct new mechanism; the reporting attributes the failure mostly to consumer preference
  for completing purchases on merchants' own sites plus real infrastructure gaps (tax, fraud, inventory
  sync), not a clean trust-specific finding, so it doesn't cleanly stand alone.
- **FTC's Junk Fees Rule (total-price display for live-event tickets and short-term lodging)** — real and
  marketing-relevant, but effective since May 2025, well over a year old as of tonight, and sits on top of
  a long-established partitioned/drip-pricing academic literature — same "stale, generically-true" call
  this file has made on shrinkflation and similar evergreen topics.
- **National Flood Insurance Program reauthorization (deadline September 30, 2026, roughly four weeks
  out)** — genuinely Louisiana-relevant given the state's outsized flood-claim exposure, and has a fixed
  near-term date, but the program has been reauthorized via short-term extension 35 times since 2017 with
  no lapse-avoided-again pattern breaking; this reads as the same kind of recurring, no-fresh-hook topic
  this file set aside for shrinkflation/click-to-cancel's federal stall — worth a look only if it actually
  lapses this time, which would be a genuinely new event.
- **Recent LLM-assisted-qualitative-coding papers (a 2026 CHI extended-abstract on an on-device open-source
  LLM coding tool, a 2026 Sage comparative study using Gemma2/Llama3.1 on patient interviews)** — confirms
  the field flagged as already-active in ideas 4/18 remains active, but nothing found tonight sharpens or
  changes those two entries' own assessment; not logged as a refresh.

Ideas 20, 21, 22, 23, 24, 25 remain from prior nights, still awaiting a greenlight call — nothing tonight
changes their assessment.

## 2026-09-05 — nightly scouting run (WebSearch only this session). Task brief added a sixth adjacent
bucket for tonight: meat/food-supply-chain/agricultural-economics consumer-facing issues, reflecting
`MEAT_SUPPLY_CHAIN_PAPER` (scaffolded 2026-09-03, exploration stage — see that project's own
`PROJECT_STATUS.md`). Also rechecked ideas 20-27 for anything materially new (see note at bottom).

### 28. Confirmed beef price-fixing (DOJ criminal probe, executive order, two 2026 civil settlements,
July 2026 class certification) as a "proven collusion" trust shock — distinct from, and new evidence for,
`MEAT_SUPPLY_CHAIN_PAPER`'s existing transparency/COO design (high confidence — sharply dated, multi-part
real-world event with actual consumer-facing settlement payouts already distributed; honest caveat that
the strongest fit may be as new Study 1/Study 2 material for the already-active project rather than a
fully separate paper, a call for Britton, not this scout)
- **Gap/question:** President Trump signed Executive Order 14364 ("Addressing Security Risks from Price
  Fixing and Anti-Competitive Behavior in the Food Supply Chain") on December 6, 2025, directing DOJ/FTC
  to investigate beef-industry collusion; DOJ's investigation is now reported (WSJ, via secondary coverage)
  to be pursuing *criminal* Sherman Act charges against the "Big Four" beef packers (JBS, Tyson, Cargill,
  National Beef — ~85% of processing capacity) — corporate fines up to $100M, individual fines up to $1M,
  prison terms up to 10 years, all on the table. Separately and concurrently, the *civil* class-action
  litigation (dating to 2019) reached two milestones this year: Tyson and Cargill agreed to an $87.5M
  consumer settlement (final approval May 29, 2026, claims period closed June 30, 2026 — actual checks
  have gone out), Tyson separately paid $82.5M to settle grocer/distributor claims, and a federal judge in
  Minnesota certified the remaining classes against all four defendants (July 2026) for the 2015-2020
  conspiracy period. On top of this, NCBA (the packers' own trade-adjacent producer group) is publicly
  *rejecting* the administration's own preferred explanation for high beef prices — CEO Colin Woodall
  criticized Trump for "importing Argentinian beef in an attempt to influence prices" rather than
  addressing packer concentration, while pointing to USDA data claiming packers are posting losses, not
  profiteering. That's three competing, live, on-the-record attribution narratives for the same beef-price
  story (DOJ: domestic packer collusion; administration/Trump: fix it via cheaper imports; NCBA: it's
  neither, packers are struggling and margins are thin) — a genuinely rich, already-public attribution
  corpus that didn't exist when `MEAT_SUPPLY_CHAIN_PAPER` was scaffolded. The open marketing question this
  raises that the project's current design (COO disclosure × corporate-explanation-type → price fairness/
  trust → purchase intention, moderated by ethnocentrism) doesn't yet test: does *confirmed, litigated,
  settled* collusion liability — as opposed to a generic "corporate explanation of a price increase" —
  function as a distinct, more severe antecedent, producing a legitimacy/procedural-justice violation
  (the price wasn't just unexplained or margin-padded, it was the result of an adjudicated illegal
  conspiracy) rather than a distributive-fairness judgment? And does that in turn change willingness to
  pay a premium for verified non-colluding-brand or farmer-direct/co-op alternatives specifically, above
  and beyond a generic domestic-origin claim?
- **Why tractable soon, honest caveat included:** the settlement checks have already gone out (a real,
  completed consumer-facing event, not a future one), the DOJ criminal probe is active and could produce
  indictments at any point (continued news-cycle salience through the paper's likely fielding window), and
  the NCBA/administration public disagreement is recent (2026) and quotable verbatim. A saturation check
  tonight for prior marketing/PLS-SEM treatment of *confirmed, adjudicated* price-fixing (as opposed to
  general price-fixing-fairness-attitude research, which does exist — a Journal of Antitrust Enforcement
  empirical-legal-attitudes study, a 2023 Journal of Consumer Behaviour paper on why consumers don't report
  suspected price-fixing) came back empty for a food/agriculture-specific application, and empty generally
  for a marketing-journal PLS-SEM test of confirmed-collusion disclosure as a trust antecedent. A separate
  check on the 2026 broiler-chicken antitrust settlement (Pilgrim's Pride paid a $107M DOJ criminal fine;
  consumers won $203.35M in civil settlements; a companion case against Agri Stats, the data-pooling vendor
  that allegedly facilitated the scheme, got preliminary approval in April 2026) confirms this is a
  multi-commodity pattern, not a one-off beef story, strengthening the case that "proven collusion" is a
  live, recurring stimulus in this sector right now, not a single fragile hook. Honest caveat: this reads
  most naturally as strengthening material for the *already-active* `MEAT_SUPPLY_CHAIN_PAPER` — a third
  candidate Study 2 antecedent alongside its current two ranked options, and a concrete, dated anchor event
  for its Study 1 corpus window — rather than automatically justifying a wholly separate paper; flagging
  the choice for Britton rather than assuming either answer, the same treatment this file gave idea 12
  (Cancer Alley) relative to `DATA_CENTER_PAPER`/`CCS_PAPER`.
- **Rough method sketch:** fits the antecedent→mediator→outcome template, and slots directly into
  `MEAT_SUPPLY_CHAIN_PAPER/STUDY2/Experiment_Options.md`'s existing decision point. Antecedent: awareness
  of the settled/adjudicated collusion finding (vignette: a news summary of the DOJ/settlement facts) vs.
  a generic "prices rose, company says costs are up" explanation (the comparison condition the project's
  existing COO×explanation-type design already needs). Mediator candidates: perceived procedural
  legitimacy of the price (was it market-set or the product of an illegal conspiracy) as distinct from the
  project's existing price-fairness/attribution-of-motive mediator — worth testing as parallel or
  competing mediators rather than assuming they're the same construct. Outcome: trust in the specific
  packer brand vs. the beef category generally (a spillover-trust question, echoing this file's idea 19's
  "trust-checking" framing), willingness to pay a premium for a verified farmer-direct/co-op/small-
  processor alternative specifically (not just any domestic-origin claim). Plausible moderator: consumer
  ethnocentrism (already in the project's design) or general cynicism/political-trust-in-antitrust-
  enforcement.
- **Human-subjects flag:** Study 1-style content analysis of the EO, DOJ statements, settlement documents,
  and NCBA/industry public statements is public-record, no IRB concern. Any vignette-survey work measuring
  real respondents' trust/WTP judgments is primary human-subjects data and would need IRB approval —
  flagging per standing repo rule, not proceeding past the idea stage.
- **Target venue:** same as `MEAT_SUPPLY_CHAIN_PAPER`'s own current lean — *Journal of Public Policy &
  Marketing* primary, *Journal of Marketing*/*Journal of Consumer Research* stretch, *Journal of Business
  Research* fallback — since this is proposed as strengthening that project's design, not a competing one.
- Leads (unverified, WebSearch only): [Norton Rose Fulbright — DOJ launches antitrust probe into
  meatpacking industry](https://www.nortonrosefulbright.com/en-us/knowledge/publications/327f0e21/doj-launches-antitrust-probe-into-meatpacking-industry),
  [Wikipedia — Executive Order 14364](https://en.wikipedia.org/wiki/Executive_Order_14364), [Cowboy State
  Daily — federal judge OKs cattle and beef price-fixing suit against "Big Four" meatpackers](https://cowboystatedaily.com/2026/07/30/federal-judge-oks-cattle-and-beef-price-fixing-suit-against-big-four-meatpackers/),
  [Yahoo Finance — Tyson agrees to $82.5M settlement in beef price-fixing lawsuit](https://finance.yahoo.com/news/tyson-agrees-82-5m-settlement-094300221.html),
  [TopClassActions — $87.5M Tyson, Cargill beef price-fixing class action settlement](https://topclassactions.com/lawsuit-settlements/closed-settlements/87-5m-tyson-cargill-beef-price-fixing-class-action-settlement/),
  [Hoosier Ag Today — DOJ launches antitrust probe on Big Beef](https://www.hoosieragtoday.com/2026/05/05/doj-antitrust-investigation-beef-companies/),
  [Drovers — Trump asks DOJ to investigate meatpackers over beef prices (NCBA response)](https://www.drovers.com/news/industry/trump-asks-doj-investigate-meat-packers-over-beef-prices),
  [Cohen Milstein — In re Broiler Chicken Antitrust Litigation](https://www.cohenmilstein.com/case-study/re-broiler-chicken-antitrust-litigation/),
  [ClassAction.org — $203M broiler chicken settlements](https://www.classaction.org/news/203m-broiler-chicken-settlements-resolve-antitrust-lawsuit-claiming-buyers-were-overcharged)

### 29. Software/data-intermediary-mediated collusion vs. classic explicit collusion — does the *mechanism*
of price coordination change perceived culpability and support for regulation, using Agri Stats
(broiler-chicken data-pooling) and RealPage (rental-algorithm price-fixing) as twin live 2026 cases
(moderate confidence — genuinely fresh, cross-industry framing with no marketing-level academic treatment
found; honest caveat that it spans two unrelated sectors and reads more like a general-marketing/AI-policy
paper than a natural fit for any single one of Britton's existing five projects)
- **Gap/question:** two of 2026's biggest price-fixing stories share a structural feature that classic
  "executives met in a hotel room" collusion doesn't: coordination allegedly achieved via a third-party
  data-sharing/software vendor rather than direct agreement. In broiler chicken, Agri Stats (a data-pooling
  vendor) allegedly let competing processors infer and align on prices without directly communicating —
  its own companion antitrust case got preliminary approval for an injunctive-relief settlement in April
  2026, alongside Pilgrim's Pride's direct $107M DOJ criminal fine. In residential rental housing, RealPage
  (a revenue-management/pricing-algorithm vendor) faces the same core allegation — landlords using shared
  software/data rather than a direct agreement to coordinate rents — with a DOJ lawsuit, a "Preventing
  Algorithmic Collusion Act" proposed in Congress, and San Francisco's per se ban on algorithmic
  rental-pricing tools. A WebSearch saturation check tonight found existing research on this mechanism is
  economics/computational (algorithmic-pricing econometrics, NBER working papers, regulatory-design papers
  on "calibrated regret" and noise-injection defenses) or legal/policy analysis — nothing at the marketing/
  consumer-perception level testing whether ordinary consumers judge *this* coordination mechanism
  (software/data-intermediary-facilitated, no explicit agreement, arguably a legal gray area until
  litigated) as differently blameworthy than classic explicit price-fixing (a hotel-room handshake), even
  when the price outcome is identical. That's a genuinely open marketing question with real, current,
  parallel test cases in two different consumer-facing categories (food and housing) rather than a single
  fragile hook.
- **Why tractable soon, honest caveat included:** both cases are live and generating news now — the
  Agri Stats settlement and Pilgrim's Pride fine are 2026 events, and RealPage litigation/legislative
  response is ongoing through 2026 — so a vignette stimulus can be built directly from real, quotable case
  facts on both sides without waiting on further developments. The honest caveat: this idea doesn't sit
  neatly inside any one of Britton's five active projects the way most of this file's stronger entries do
  (it isn't purely a meat-supply-chain story, since half its evidence comes from housing) — it would read
  as a standalone consumer-trust/regulatory-attitudes paper about the mechanism of collusion generally,
  using meat and housing as two anchor cases, closer in shape to a methods/framing contribution than a
  drop-in extension of `MEAT_SUPPLY_CHAIN_PAPER`. Britton should weigh whether that cross-industry breadth
  is a strength (generalizability) or a liability (harder to scope, harder to justify why *these* two
  cases) before greenlighting.
- **Rough method sketch:** experimental (vignette) design. Manipulate collusion mechanism (explicit
  human agreement vs. software/data-pooling-intermediary-facilitated, holding the price outcome and harm
  magnitude constant) × category (food/agriculture vs. housing/rental) in a 2x2 or 2-cell-per-category
  design. Mediator candidates: perceived intentionality/moral culpability of the seller, perceived
  "it's just software, not really a conspiracy" minimization effect (a novel construct worth naming and
  testing directly, not assuming). Outcome: perceived fairness of the resulting price, support for
  regulating/banning the software tool specifically (a policy-support DV distinct from the trust/purchase-
  intention DVs most of this file's entries use), willingness to switch away from a seller using such
  tools if disclosed. Plausible moderator: general trust in algorithms/AI, or prior awareness of either
  case.
- **Human-subjects flag:** any vignette-survey work is primary human-subjects data and would need IRB
  approval — flagging per standing repo rule, not proceeding past the idea stage.
- **Target venue:** *Journal of Public Policy & Marketing* (regulatory/algorithmic-pricing framing) or
  *Journal of Consumer Psychology* (moral-judgment/culpability-attribution framing) as alternates;
  genuinely unclear which of Britton's existing venue relationships this fits best, which is itself part
  of the honest caveat above.
- Leads (unverified, WebSearch only): [Cohen Milstein — In re Broiler Chicken Antitrust Litigation](https://www.cohenmilstein.com/case-study/re-broiler-chicken-antitrust-litigation/),
  [ClaimDepot — Chicken Products Indirect Purchaser $203.5M Settlement](https://www.claimdepot.com/settlements/broiler-chicken-antitrust-payout),
  [UC Berkeley School of Information — investigation of alleged rental price-fixing via "algorithmic
  collusion" on RealPage](https://www.ischool.berkeley.edu/projects/2025/investigation-alleged-rental-price-fixing-algorithmic-collusion-realpage-and-other),
  [Cato at Liberty — are algorithms enabling automated collusion?](https://www.cato.org/blog/are-algorithms-enabling-automated-collusion),
  [ProMarket — preventing algorithmic collusion by adding noise to market data](https://www.promarket.org/2025/12/19/preventing-algorithmic-collusion-by-adding-noise-to-market-data/)

**2026-09-07 addendum (MEAT_SUPPLY_CHAIN_PAPER session, not a scouting pass):** idea 28's core facts were
independently verified against primary sources (DOJ's Executive Order 14364 text, actual signed federal
court orders from the MDL 22-3031 docket via CourtListener's RECAP archive, Tyson's own Q3 FY2026 earnings
release) — they hold up well, with a few precision corrections (the July 2026 class certification was a
mixed ruling, not a blanket grant; the $87.5M settlement's final approval was signed May 27, not May 29;
Pilgrim's Pride's $107.9M fine is a 2021 event, distinct from 2026's Agri Stats developments). One new,
not-yet-logged-here development was also found: DOJ expanded its beef-pricing probe to eight major
retailers (Kroger, Walmart, Costco, Amazon, and others) around Sept. 1-3, 2026 (secondary-sourced only so
far, not yet traced to a DOJ document). Full detail:
`MEAT_SUPPLY_CHAIN_PAPER/NOTES/2026-09-07-schaefer-pozo-idea28-followup.md`. This was fact-verification
only — the adoption decision (whether idea 28 becomes Study 1/2 material) remains Britton's, unchanged from
this entry's original framing.

Both idea 28 and idea 29 are proposals only, per standing rule — nothing built, nothing committed to.
Idea 28 is the stronger and more immediately actionable of the two tonight, precisely because it has a
ready-made home in the already-scaffolded `MEAT_SUPPLY_CHAIN_PAPER` rather than needing to become a new
project from scratch. Also checked tonight and explicitly set aside:
- **Cultivated/lab-grown meat state bans and labeling mandates (7 states now ban outright — FL, AL, MS,
  IN, NE, MT, TX; a federal appeals court upheld Florida's ban in March 2026; Ohio's HB10 labeling law)** —
  real, current, and squarely food-supply-chain-adjacent, but a saturation check found consumer acceptance
  of cultivated meat, including naming/labeling effects specifically, is already a dense, current, and
  methodologically sophisticated academic literature (a 2026 ScienceDirect PLS-SEM study out of Brazil on
  mediation/moderation in cultivated-meat consumer response; a June 2026 Tufts-covered naming study finding
  "cultivated" outperforms "lab-grown" for acceptance; multiple systematic reviews). Not a gap; set aside
  outright rather than logged as a candidate, the same treatment idea 25 (NY synthetic-performer law) got
  for sitting in an already-crowded adjacent literature, but more decisively so here.
- **USDA's tightened "Product of USA" standard (full compliance required January 1, 2026, now in force)**
  — real and current, but this is already the specific mechanism `MEAT_SUPPLY_CHAIN_PAPER`'s own Study 2
  design centers (COO disclosure as an antecedent/moderator) — not new information for that project, and
  not a distinct idea from what it's already built around.
- **The "Flock-Off Act" (Reps. Massie/Burlison, introduced ~Sept 3, 2026, would bar federal funding of
  ALPR cameras except at borders/tolls) and Flock's own September privacy-safeguard updates (7-day default
  retention, mandatory MFA)** — real, current, and exactly the kind of bipartisan-backlash material
  `FLOCK_CAMERAS_PAPER` already tracks; reads as corpus-extension material for that already-active project
  (same call this file made for RTCC expansion 2026-08-20 and Texas fee-diversion 2026-09-04), not a
  distinct new paper idea.
- **General tariff/consumer-price and Louisiana data-center/CCS news checked tonight** (continued tariff
  pass-through into September CPI readings, beef/coffee prices staying elevated, Amazon's $18B Louisiana
  data-center expansion, Entergy's 2.2GW gas-generation plan) — all real and current, but each reads as
  more of the same already-logged mechanisms (idea 7/19/21's tariff-price-stickiness line; idea 1a's
  ratepayer/generation-buildout line for data centers) rather than a materially new angle; flagging as
  corpus-refresh material for whoever next works `TARIFF_PAPER`/`DATA_CENTER_PAPER`, not logged standalone.

**Rechecking ideas 20-27 (per tonight's task brief):** searched for material developments on each.
Ideas 20 (Meta settlement), 21 (Made-in-USA), 24 (Louisiana insurance transparency), and 25 (NY synthetic-
performer law) show no change to their assessment — Meta's age-verification rollout is proceeding exactly
as reported when logged (still flagged industry-wide as technically unreliable, per fresh TechCrunch/
Yahoo coverage), and 21/24/25's regulatory timelines are unchanged. Idea 23 (Amazon FTC ad-auction suit)
has richer detail available now (the complaint specifies a $20B+ overcharge estimate across 1.2M
advertisers, and Amazon's public rebuttal now cites specific savings figures) but nothing that changes the
gap/method sketch already logged. Idea 22 (tariff-refund windfall retention) has a modest, worth-noting
shift: Walmart, previously logged (from an Aug 21 Forbes piece) as planning to let its $2.9B refund "go to
earnings," is now reported telling investors the same $2.9B will fund "price investments" (price cuts) for
consumers — moving Walmart from the "retain" side toward the "indirect pass-through" side of the three-way
corporate split the idea's design already anticipated. This sharpens rather than undermines idea 22's
core mechanism (a real, moving, contestable corporate distribution decision) and doesn't require a
separate re-log. Idea 26 (FTC/Cox Media "Active Listening") and 27 (tariff-driven resale stigma) were not
specifically rechecked tonight given time spent on the new sixth bucket; no evidence surfaced incidentally
that would change either.

## 2026-09-07 — nightly scouting run (WebSearch this session; WebFetch worked against some sites
(Brookings, OPB/NPR-affiliate, Fortune — all fetched directly and successfully) and was blocked with a
plain HTTP 403/503 on others (npr.org itself, axios.com, cnbc.com) — same site-specific-bot-protection
pattern logged repeatedly since 2026-08-29, not the network-wide `EGRESS_BLOCKED` failure from earlier in
the file. Facts below marked "direct fetch" were read primary/near-primary; facts marked "WebSearch
synthesis only" were cross-checked across multiple independent syndicated outlets carrying the same wire
text but not independently fetched.)

### 30. Data centers as 2026 midterm campaign-ad messaging — candidate framing as a political-marketing
persuasion question, distinct from `DATA_CENTER_PAPER`'s resident-opposition framing and idea 1a's
ratepayer-fairness angle (high confidence — breaking this week, sharp dated hook with a fixed Nov 2026
election endpoint, real running ad stimuli already public, no marketing-journal treatment found)
- **Gap/question:** data centers have become a live, bipartisan 2026 midterm-campaign issue, not just a
  siting/backlash story. Confirmed via direct fetch (Brookings): Ohio Democratic Senate candidate Sherrod
  Brown is running an ad calling incumbent Republican Jon Husted the "face of data centers" over his past
  tax-break support; in Texas, Democrat Gina Hinojosa is attacking Gov. Greg Abbott's data-center
  sympathies, and Abbott responded by endorsing a data-center "audit"; Pennsylvania Gov. Josh Shapiro
  shifted from supporting to restricting data centers under Republican pressure; a Washington Post
  rhetoric-coded study found candidates' comments swung from mostly positive (2024) to significantly
  negative (2026), Republicans more negative than Democrats overall. Public opinion moved sharply in
  parallel: 44% supported/42% opposed data-center construction in September 2025, vs. a 2026 Reuters/Ipsos
  poll finding 64% say rapid data-center building is "not a good thing," 77% worried about electricity-rate
  increases, and only 14% would live near one (all direct-fetch, Brookings). This is a genuinely different
  object than `DATA_CENTER_PAPER`'s resident-opposition-to-a-facility framing or idea 1a's
  ratepayer-cost-shifting-fairness angle: the antecedent here is a *political candidate's ad*, and the
  outcome is *voter trust/support for that candidate*, not opposition to the facility or a utility-fairness
  judgment.
- **Why tractable soon, sourcing honestly separated:** direct fetch (OPB, an NPR-wire syndication site
  that loaded where npr.org itself 503'd) confirms: campaigns and outside groups have spent more than $45M
  on ads mentioning data centers since January 2026 across gubernatorial/House/Senate races ($22M+
  Republican-supporting, $21M+ Democratic-supporting through August; Democrats ran 127 ads to Republicans'
  67); specific real ad-spend examples — a Believe in Wisconsin PAC ad for David Crowley cost $634,795 to
  air in August; a Friends of Byron Donalds PAC spent over $2.5M in Florida; Georgia's governor's race has
  drawn $12.8M across nine ads, the single most of any race; ad *mentions* grew from 62 in June to 110+ in
  July to about 164 in August — a clearly accelerating trend, not a plateaued one. WebSearch-synthesis-only
  (cross-checked across several independent NPR-affiliate reprints of the same underlying story but not
  independently fetched, so treat with slightly less confidence than the OPB/Brookings figures above): tech
  companies and investors (Meta, Google, Anthropic, Andreessen Horowitz, OpenAI's Greg Brockman) have
  reportedly donated $190M+ to pro-data-center super PACs/nonprofits, with the single largest, "Leading the
  Future," reporting close to $45M spent through June, often against candidates taking a hard line on AI/
  data-center regulation. Election Day (Nov 3, 2026) is a fixed, near-term natural endpoint — a survey or
  ad-vignette study fielded now captures live, moving political communication rather than a retrospective
  account. A WebSearch saturation check for prior academic work on this specific mechanism found general
  political-advertising/issue-congruency and targeted-political-ad-perception literature (real, but
  political-science/communication-journal framed, testing generic issue fit and ad-targeting knowledge, not
  data centers specifically or a marketing-journal PLS-SEM brand-trust design) — no direct-hit treatment of
  data-center-opposition messaging as the stimulus.
- **Rough method sketch:** fits the antecedent→mediator→outcome template, applied to political rather than
  consumer-product marketing. Antecedent: ad framing (attack framing tying an opponent to
  data-center/tech-industry interests vs. a neutral/informational message vs. no mention), manipulable in a
  vignette modeled directly on the real Brown/Husted or Hinojosa/Abbott ads, or measured as exposure/recall
  in a survey fielded closer to November. Mediator candidates: perceived candidate-community alignment
  (does the candidate seem to represent local ratepayer/resident interests vs. corporate-tech interests) or
  perceived candidate authenticity. Outcome: candidate trust, voting intention/support. Plausible moderator:
  respondent's proximity to an existing/proposed data center (personal stake) or prior awareness of
  ratepayer cost impacts (a natural link to idea 1a's material, without duplicating its design). A light
  Study 1 (AI-assisted content analysis of the growing public ad corpus itself — FEC filings, ad-tracker
  data — building an attack-vs-informational frame typology) could precede a Study 2 vignette/survey, same
  two-study shape as the other active papers.
- **Human-subjects flag:** Study 1 as scoped (public ad content, FEC/ad-tracker filings, news coverage) is
  public-record content analysis, no IRB concern. Any Study 2 survey/vignette measuring real respondents'
  candidate trust or voting intention is primary human-subjects data and would need IRB approval —
  flagging per standing repo rule, not proceeding past the idea stage.
- **Honest scope note:** this is political marketing, not consumer-product marketing — a genuine but
  different lane than most of Britton's existing venue relationships (JPP&M's own scope does cover
  public-policy-adjacent marketing, but Britton should weigh whether a political-advertising design fits
  his research identity and target venues before greenlighting, not just whether the gap is real).
- **Target venue:** *Journal of Public Policy & Marketing* (policy-advertising framing, consistent with
  several of Britton's other JPP&M-track ideas) as lead candidate; *Journal of Political Marketing* as a
  specialist alternate if Britton wants to lean into the political-communication angle explicitly.
- Leads: [Brookings — Why data centers are a top issue in the 2026 midterms](https://www.brookings.edu/articles/why-data-centers-are-a-top-issue-in-the-2026-midterms/) (direct fetch), [OPB/NPR — Voters are fed up with data centers. Both parties are trying to cash in for midterms](https://www.opb.org/article/2026/09/05/data-centers-have-republicans-and-democrats-on-the-same-page/) (direct fetch), [NPR — same story, original](https://www.npr.org/2026/09/05/nx-s1-5913671/ai-data-center-campaign-spending) (503 tonight, use the OPB mirror), [Axios — Data center uproar scrambles the midterm election](https://www.axios.com/2026/08/20/data-center-uproar-2026-midterms) (403 tonight, WebSearch-summarized only), [CNBC — AI data center outrage is showing up everywhere from ads to elections](https://www.cnbc.com/2026/08/20/ai-data-center-election-backlash.html) (403 tonight, WebSearch-summarized only), [CNN — A uniquely bipartisan backlash against data centers shakes up the midterms](https://www.cnn.com/2026/08/31/politics/data-centers-backlash-midterms-invs-vis), [NBC News — Trump pushes for data centers, voters in key midterm races say they don't want them](https://www.nbcnews.com/politics/2026-election/trump-data-centers-voters-key-midterm-races-rcna594914)

### 31. Meta Ray-Ban smart-glasses covert-recording/harassment scandal — real-scandal exposure and a
company-issued technical fix as brand-trust antecedents, distinct mechanism from the existing
adoption-intention smart-glasses literature (moderate confidence — genuinely fresh, dated stimulus; honest
caveat that adjacent smart-glasses-privacy-adoption literature already exists, and this is the *second*
Meta-anchored, mandated/company-fix-credibility idea logged in this file after idea 20, worth Britton
weighing explicitly)
- **Gap/question:** starting March 2026 (Wired, confirmed via direct Fortune fetch), influencers and
  "pickup artists" began using Meta Ray-Ban smart glasses' hands-free camera to covertly film women in
  public without consent and post the footage online. Instagram head Adam Mosseri announced enforcement
  ("if you're posting content that is taking advantage of people and harassing them...we're going to take
  the content down") and Meta removed violating creator accounts; separately, Meta shipped a mandatory
  firmware update reported July 7, 2026 that disables the camera if the glasses' recording-indicator LED is
  physically tampered with or destroyed (WebSearch-synthesis, corroborated across several outlets, not
  independently fetched). This is a real, documented, dated misuse scandal for a genuinely large and
  growing consumer product — Meta held 69.2% of the smart-glasses market and shipments were up 167%
  year-over-year in Q1 2026 to 2.25M units, with new $299 frame styles launched June 2026 (all confirmed
  via direct Fortune fetch) — not a hypothetical privacy risk. The open question: does exposure to this
  *specific, real* misuse case (rather than the abstract "this device could threaten others' privacy" risk
  the existing literature tests pre-purchase) change purchase intention and brand trust, and does Meta's
  technical fix (LED-enforcement firmware) read as an adequate/credible remedy or as a minimal gesture —
  echoing idea 20's mandated-corrective-action-credibility mechanism (also a Meta case), but for a
  company-initiated fix rather than a litigation-mandated one, and for a bystander-harm frame rather than a
  minors-safety frame.
- **Honest caveat:** a saturation check tonight found this is not an empty lane — a 2018 ScienceDirect
  paper on antecedents to AR-smart-glasses adoption already finds that *others'* privacy risk (not the
  wearer's own) meaningfully shapes adoption intention, and a CHI 2024 paper ("In Focus, Out of Privacy")
  studies the wearer's own perspective on the camera-glasses privacy dilemma. Neither tests exposure to a
  real, named, dated misuse scandal as the stimulus, nor tests whether a specific technical fix is perceived
  as credible — but Britton should weigh how differentiated a reviewer would find "real scandal exposure"
  from "abstract privacy-risk salience," since the two are conceptually close. Also worth flagging plainly:
  this is the second idea in this file (after 20) built around a Meta mandated/voluntary-fix-credibility
  mechanism — a real pattern in the current news cycle, but one that could read as thin if both were pursued
  without clear differentiation.
- **Why tractable soon:** the scandal is recent and still escalating (March→July 2026), Meta's own fix and
  Instagram's enforcement statements are on the record and quotable, and the EU's European Data Protection
  Board agreed in June 2026 to prepare formal public recommendations on smart glasses by autumn 2026
  (WebSearch-synthesis) — a near-term regulatory data point that would make a study fielded this fall
  genuinely timely rather than retrospective.
- **Rough method sketch:** fits the antecedent→mediator→outcome template. Antecedent: exposure to a
  vignette summarizing the real misuse case, crossed with presence/absence of the LED-enforcement
  technical-fix disclosure (a 2x2, or a 3-cell design against a no-exposure control). Mediator candidates:
  perceived brand trustworthiness, or perceived adequacy/credibility of the technical fix specifically
  (distinct from the general privacy-risk-perception construct the existing literature already measures).
  Outcome: purchase intention (as a prospective wearer) *and*, as a genuinely two-sided outcome this file
  hasn't tested elsewhere, support for others wearing/using the device in public spaces (a bystander-facing
  DV). Plausible moderator: gender (women are the reported disproportionate target of the harassment
  use-case — worth testing directly rather than assuming) or prior device ownership/familiarity.
- **Human-subjects flag:** any vignette-survey work measuring real respondents' trust/purchase-intention
  judgments is primary human-subjects data and would need IRB approval before proceeding — flagging per
  standing repo rule, not proceeding past the idea stage.
- **Target venue:** *Journal of Consumer Marketing* or *Journal of Interactive Marketing* (wearable-tech
  consumer-trust framing); *Journal of Public Policy & Marketing* as an alternate given the EU regulatory
  angle.
- Leads: [Fortune — Instagram cracks down on growing "pervert glasses" problem with Meta Ray-Bans](https://fortune.com/2026/07/28/ray-ban-meta-pervert-glasses-secret-videos-women/) (direct fetch), [Tech-Channels — Meta Smart Glasses Face Possible European Ban Over AI and Privacy Risk](https://www.tech-channels.com/breaking-news/meta-smart-glasses-face-possible-european-ban-over-ai-and-privacy-risk) (WebSearch-summarized only), [ScienceDirect — Antecedents to the adoption of augmented reality smart glasses: a closer look at privacy risks](https://www.sciencedirect.com/science/article/abs/pii/S0148296318303849), [ACM/CHI 2024 — In Focus, Out of Privacy: The Wearer's Perspective on the Privacy Dilemma of Camera Glasses](https://dl.acm.org/doi/full/10.1145/3613904.3642242)

Both idea 30 and idea 31 are proposals only, per standing rule — nothing built, nothing committed to. Idea
30 is the stronger of the two tonight (a sharper, more clearly differentiated gap, and richer direct-fetch
verification); idea 31 is real but narrower, sits closer to existing adjacent literature, and echoes idea
20's mechanism closely enough that Britton should weigh the overlap explicitly rather than pursue both
Meta-anchored ideas as if they were unrelated. Also checked tonight and set aside: the EU's Empowering
Consumers Directive (EmpCo), which bans generic/unsubstantiated environmental claims ("eco-friendly,"
"sustainable," "green") effective this month (September 2026) — a live, dated regulatory hook, but a
saturation check found the underlying mechanism (vague vs. specific/substantiated green claims changing
perceived greenwashing) is already a dense, established literature, including PLS-SEM treatments — not a
fresh gap, same standard this file applied to Louisiana's Data Privacy Act (set aside 2026-08-30) for being
one more entrant in an already-well-studied wave rather than a distinctive new mechanism.

**Rechecking ideas 20-27 (spot-check, not the full pass the 2026-09-05 entry already did two days
ago):** re-searched ideas 20 (Meta minors settlement), 23 (Amazon FTC ad-auction suit), and 24 (Louisiana
insurance transparency) specifically, since those have the most actively moving underlying facts. No
material change to any of the three: Meta's settlement figure and age-verification-credibility problem are
being reported consistently with what's already logged (some outlets now say "$18B" rather than "$17.1B" —
a rounding/inclusion difference in coverage, not a new fact); Amazon's public rebuttal to the FTC lawsuit
now cites a specific figure (its auction system reportedly saved advertisers $8B between 2021-2025) that
sharpens but doesn't change the contrastive-statement corpus idea 23 already anticipated; Louisiana's Act
182/Act 428/Act 429 insurance-transparency timeline is unchanged from idea 24's original write-up. Ideas
21, 22, 25, 26, and 27 were not independently rechecked tonight (time went to the two new ideas and the
20/23/24 spot-check instead) — no evidence surfaced incidentally that would change any of them; per
standing practice, treat as "not rechecked," not as "confirmed unchanged."

## 2026-09-08 — nightly scouting run (WebSearch only this session; did not test WebFetch/egress tonight —
treat sourcing below as WebSearch-summarized leads, not primary-source-verified, consistent with every
prior entry in this file). Task brief for tonight: recheck ideas 21, 22, 25, 26, 27 (light pass) and scout
new candidates, continuing numbering from 31.

**Recheck of ideas 21, 22, 25, 26, 27 (the actual ask tonight):** searched each individually for material
developments since they were logged. Short version: nothing has moved enough to change any of the five
assessments.
- **Idea 21 (Made-in-USA claims under FTC enforcement):** the FTC sent a fresh round of "Made in USA"
  warning letters July 6, 2026 (at least one company advertising "Made in Texas" despite imported content),
  confirming the enforcement sweep is a sustained priority, not a one-off April event — sharpens the
  enforcement-salience antecedent slightly but doesn't change the gap/method sketch already logged. Still
  live, still real.
- **Idea 22 (tariff-refund windfall retention):** no new movement beyond the Walmart earnings-to-"price
  investments" shift already captured in the 09-07 entry. Still an accurate three-way corporate split
  (pass-through / traceable-only / retain) as of tonight.
- **Idea 25 (NY synthetic-performer disclosure law):** confirmed still in effect since June 9, 2026, no
  amendments or enforcement actions found tonight. Assessment unchanged — still the file's honestly-flagged
  weakest of the three logged 2026-09-03, sitting inside the already-active AI-ad-disclosure literature.
- **Idea 26 (FTC "Active Listening" / Cox Media Group):** confirmed the finalized order (Aug 27, 2026) is
  the terminal state of the case — no appeal or further enforcement action found. Nothing new to report;
  gap/method sketch stands as logged.
- **Idea 27 (tariff-driven secondhand/resale stigma-reduction):** the underlying trend is if anything
  slightly stronger than when logged — this session's independent search (not aware of the exact prior
  figures) found 59% of consumers now say they'll turn to secondhand apparel specifically as a tariff
  buffer, and industry estimates of the resale market have grown further (a Forbes/ThredUp figure now near
  $82B for 2026 U.S. resale fashion specifically, vs. the $61B figure logged 09-04 — different analysts,
  not strictly comparable, so treat as directional not a precise revision). Still no fixed regulatory/legal
  date anchoring it, the honest weakness flagged originally. No change to the recommendation.

None of the five needed a re-log or a weakness/strength change tonight — logging the recheck itself here so
the next session doesn't have to redo it.

### 32. AI-generated deepfake political ads and mandated disclosure labels in the 2026 midterms — does a
disclosure label change how viewers evaluate a synthetic political ad, extending idea 25's commercial-
synthetic-performer mechanism into political advertising (high confidence — live, fast-moving, fixed Nov 3
2026 election endpoint, a concrete real ad already in circulation to model a stimulus on, no
marketing/consumer-research academic treatment found)

- **Gap/question:** election deepfakes have gone from a hypothetical 2024 worry to a documented,
  campaign-deployed 2026 tactic. The clearest case: in March 2026 the National Republican Senatorial
  Committee released an AI-generated video of Texas Senate candidate James Talarico that he never filmed —
  a lifelike, extended-duration synthetic performance putting invented lines in his mouth (self-praising
  remarks and inflammatory statements pulled loosely from his past tweets) — timed to fall just outside the
  30-day window Texas's own anti-deepfake statute covers, so it wasn't illegal despite being a textbook case
  of exactly what such laws target. Separately, 33 states now carry some form of election-deepfake law into
  the 2026 midterms (up from an earlier wave), with real variation in what they require: Minnesota/Texas ban
  distribution within a window before an election, Maryland bans year-round, Colorado/Utah require detailed
  creator/edit-history disclosures rather than an outright ban — and two states' laws (California, Hawaii)
  have already been struck down on First Amendment grounds, so the legal landscape is actively being tested,
  not settled. The open marketing/communication question this creates: when a political ad is disclosed as
  AI-generated/synthetic (vs. not disclosed, vs. disclosed only after the fact via fact-checking coverage,
  which is what actually happened in the Talarico case), does that change perceived candidate credibility,
  perceived attacker credibility, and voting-relevant trust — and does it do so differently than idea 25's
  commercial-advertising synthetic-performer mechanism, given political ads carry persuasion-knowledge and
  partisan-motivated-reasoning dynamics that product ads don't.
- **Why tractable soon:** Election Day (Nov 3, 2026) is a fixed, near-term natural endpoint, same shape as
  idea 30's data-center-messaging entry — a study fielded now captures live political communication instead
  of a retrospective account, and there is already a real, well-documented, widely-covered ad (Talarico) to
  model a vignette stimulus on rather than needing to invent one. This is also explicitly billed by
  political-communication trade press as "the first big test" of the state deepfake-law wave, meaning
  academic attention is plausibly about to spike — a reason to move on this before the field crowds in,
  not after. A WebSearch saturation check tonight for existing marketing/consumer-research (as opposed to
  legal/political-science) treatment of *disclosure-label efficacy* for political deepfakes specifically
  came back empty — what exists is legal-tracker/policy analysis (state-by-state law summaries) and general
  deepfake-detection/media-literacy research, not a marketing-journal test of whether a disclosure label
  changes trust/persuasion outcomes for a *political* synthetic ad the way idea 25 is testing for commercial
  ones.
- **Rough method sketch:** fits the antecedent→mediator→outcome template, run as a vignette experiment
  closely modeled on the real Talarico-style case. Antecedent: exposure to a synthetic political attack ad,
  manipulated across (a) disclosed-as-AI-generated vs. undisclosed vs. disclosed-only-via-later-fact-check
  (mirroring what actually happened), and possibly (b) in-party vs. out-party target (does disclosure matter
  less when the ad flatters the viewer's own side). Mediator candidates: perceived attacker/sponsor
  credibility (does using a deepfake read as itself disqualifying, regardless of content) and perceived
  target-candidate credibility (does the target get any credibility recovery once the ad is known to be
  fake). Outcome: candidate trust/support, willingness to share or challenge the ad. Plausible moderator:
  partisan identity strength (motivated-reasoning risk, worth testing directly rather than assuming away) or
  general AI-media literacy.
- **Human-subjects flag:** any vignette-survey work measuring real respondents' candidate trust or voting-
  relevant judgments is primary human-subjects data and would need IRB approval — flagging per standing
  repo rule, not proceeding past the idea stage. Political-attitude research of this kind may also draw
  extra IRB scrutiny given its proximity to an active election; worth flagging to Britton explicitly, not
  assuming a light review.
- **Honest scope note, same as idea 30:** this is political-communication research, not consumer-product
  marketing — a different lane than most of Britton's venue relationships. Worth weighing against idea 30
  (data centers as campaign-ad content) before greenlighting both, since they'd both be political-marketing
  papers logged in the same file within days of each other; they are mechanistically distinct (ad *content*
  and issue-messaging vs. ad *authenticity*/synthetic-media disclosure) but Britton should decide
  deliberately whether he wants one political-marketing paper this cycle or two.
- **Target venue:** *Journal of Political Marketing* (direct fit) or *Journal of Public Policy & Marketing*
  (policy-disclosure framing, consistent with several of Britton's other JPP&M-track ideas); *Journal of
  Advertising* as an alternate given the disclosure-manipulation design's kinship with idea 25's.
- Leads (unverified, WebSearch only): [CNN — Republicans release AI deepfake of James Talarico as phony videos proliferate in midterm races](https://www.cnn.com/2026/03/13/politics/james-talarico-ai-deepfake-republicans-midterms), [PolitiFact — how James Talarico's opponents use AI to boost false claims](https://politifact.com/article/2026/jun/22/talarico-artificial-intelligence-ads-senate-texas/), [Poynter — in Texas, AI-generated political ads are blurring the line between real and fake](https://www.poynter.org/fact-checking/2026/james-talarico-ken-paxton-ai-political-ads-texas/), [OECD.AI incident tracker — AI-generated deepfake ad targets Texas Senate candidate with misinformation](https://oecd.ai/en/incidents/2026-06-09-1803), [Arizona Capitol Times — state AI deepfake laws face first big test in 2026 midterm elections](https://azcapitoltimes.com/news/2026/07/21/state-ai-deepfake-laws-face-first-big-test-in-2026-midterm-elections/), [Axios Boston — Massachusetts election deepfake law stalls as 29 other states pass AI ad rules](https://www.axios.com/local/boston/2026/08/26/as-states-ban-political-deepfakes-mass-lawmakers-lag-behind), [JLCW — synthetic media and the ballot: election-integrity law heading into the 2026 midterms](https://www.jlcw.org/news/deepfakes-election-integrity-2026-midterms)

### 33. Section 232 pharmaceutical tariffs (100% default rate, phasing in July 31 and September 29, 2026)
as a high-stakes, low-switching-elasticity test of tariff-attribution effects on a captive, health-necessity
purchase — a new product category for TARIFF_PAPER's core mechanism, not a restatement (moderate-high
confidence — sharply dated, one deadline days away; genuine gap in the specific consumer-trust mechanism,
though the general DTC-pharma-advertising-trust literature is old and dense)

- **Gap/question:** the administration's Section 232 pharmaceutical tariff regime (April 2, 2026
  proclamation) sets a default 100% tariff on patented drugs/pharmaceutical ingredients from certain
  countries, tiered down for companies with a Commerce-approved U.S. onshoring plan or a signed
  most-favored-nation pricing agreement with HHS. Rollout is staggered: larger firms' tariffs took effect
  July 31, 2026; smaller firms' (and, per some coverage, a broader deadline) take effect **September 29,
  2026 — three weeks from tonight**. Independent modeling (Health Affairs Scholar, Sept 2026) estimates a
  100% worldwide tariff would raise average generic-drug prices ~30% (+$21/prescription), with a targeted
  cancer-drug example citing a possible $10,000 increase over a 24-week course; PhRMA-commissioned analysis
  separately estimates a $51B/year system-wide cost increase. The open question this creates that
  TARIFF_PAPER's existing corporate-tariff-messaging design doesn't test: pharmaceuticals are a category
  where the standard tariff-driven consumer response (brand-switch, trade down to private label, delay
  purchase) is mostly unavailable — patients on a prescribed medication have low real substitution freedom,
  and drug pricing is mediated by insurance/PBM structures most consumers don't see clearly. Does
  tariff-attributed price/cost messaging from a pharma manufacturer (vs. insurer, vs. pharmacy) in this
  captive-purchase context change patient trust and perceived corporate exploitation *differently* than in
  a normal retail category, given the patient largely can't exit the relationship the way idea 2a's/7's/
  19's/21's retail-category consumers can? A related, more testable sub-question: manufacturers with a
  Commerce-approved onshoring plan or MFN pricing deal get a *lower* tariff tier — does the presence/framing
  of that exemption (a manufacturer publicly citing its onshoring commitment to justify a smaller price
  increase) function as a credibility-building disclosure, similar in shape to idea 21's claim-specificity
  logic but inside a life-necessity purchase category that raises the moral stakes of any perceived
  opportunism.
- **Why tractable soon, honest caveat included:** the Sept 29, 2026 deadline is genuinely imminent (about
  three weeks out from tonight), giving a real, fixed before/after point unlike most of this file's ongoing-
  trend entries; unlike idea 21's "Made in USA" baseline data (over a year old), the cost-impact modeling
  here (Health Affairs Scholar) is a September 2026 publication, current as of this week. Honest caveat: a
  WebSearch saturation check tonight found the *economic-impact* literature on pharma tariffs is already
  substantial (Health Affairs Scholar, PhRMA/Tax Foundation reports, Johns Hopkins commentary) — but all of
  it models cost/price impact, not consumer trust or attribution psychology; a second check for DTC-pharma-
  advertising-trust and tariff-attribution specifically came back empty for this exact intersection, though
  the *general* DTC-pharma-trust literature (decades old, large) is real and adjacent, so Britton should
  weigh the "new category, old adjacent literature" framing honestly, the same caveat this file gave ideas
  21 and 27.
- **Rough method sketch:** fits the antecedent→mediator→outcome template. Antecedent: tariff-attributed
  price-increase messaging from a pharmaceutical manufacturer (vs. generic/unexplained increase, vs. an
  onshoring-exemption framing citing the lower tariff tier), manipulable in a vignette using a prescription
  medication scenario, or measurable as awareness in a survey of patients on maintenance medications.
  Mediator candidates: perceived corporate exploitation of a captive/necessity purchase (a "they know I
  can't switch" construct, distinct from the general price-fairness mediator TARIFF_PAPER's Study 1 already
  codes) and perceived manufacturer credibility/onshoring-commitment sincerity. Outcome: trust in the
  manufacturer, medication-adherence intention (a genuinely high-stakes, health-relevant outcome this file's
  retail-category entries don't have), support for drug-price regulation. Plausible moderator: whether the
  respondent is currently on a maintenance medication (personal stake) or insurance type/out-of-pocket
  exposure.
- **Human-subjects flag:** Study 1 (manufacturer statements, HHS/Commerce program documentation, news
  coverage) is public-record content analysis, no IRB concern. Any Study 2 survey of actual patients on
  medication is primary human-subjects data touching health status — likely to draw more IRB scrutiny than
  this file's typical retail-consumer surveys, not less; flagging explicitly rather than assuming a routine
  review.
- **Target venue:** *Journal of Public Policy & Marketing* (health-policy/tariff-disclosure framing) or
  *Journal of Consumer Affairs*; *Health Marketing Quarterly* as a specialist alternate given the health-
  necessity-purchase framing.
- Leads (unverified, WebSearch only): [Crowell & Moring — Section 232 tariffs on patented pharmaceutical imports, tiered rate structure](https://www.crowell.com/en/insights/client-alerts/trump-administration-imposes-section-232-tariffs-on-patented-pharmaceutical-imports-tiered-rate-structure-takes-effect-beginning-july-31-2026), [Health Affairs Scholar — potential impact of tariffs on active pharmaceutical ingredients on the price of US-made generic drugs (2026)](https://academic.oup.com/healthaffairsscholar/article/4/2/qxaf247/8402426), [Mallory Group — Section 232 tariffs on pharma start July 31: importer guide](https://www.mallorygroup.com/blog-posts/100-duties-two-deadlines-section-232-pharmaceutical-tariffs-take-effect-july-31-2026), [Carra Globe — Section 232 pharmaceutical tariffs 2026: the complete guide before September 29](https://carraglobe.com/section-232-pharmaceutical-tariffs-2026/), [Johns Hopkins Bloomberg School of Public Health — tariffs and U.S. drug prices](https://publichealth.jhu.edu/2025/tariffs-and-us-drug-prices), [Yahoo Finance/PhRMA — US pharma tariffs would raise US drug costs by $51 billion annually](https://finance.yahoo.com/news/exclusive-us-pharma-tariffs-raise-135301074.html)

Both idea 32 and idea 33 are proposals only, per standing rule — nothing built, nothing committed to. Idea
32 is the stronger of the two tonight (a cleaner, more specific gap, a real concrete ad already in
circulation to model a stimulus on, and an unusually hard deadline in the "first big test" framing), though
Britton should weigh it against idea 30 explicitly since both are political-marketing papers surfaced within
days of each other in this file. Idea 33 is real and has the sharpest near-term date of anything logged
tonight (Sept 29, 2026, three weeks out) but leans on an adjacent DTC-pharma-trust literature that is old and
large, so the novelty is specifically in the tariff-captive-purchase intersection, not the general mechanism
— flagged honestly rather than oversold.

Also checked tonight and explicitly set aside, each for a specific reason:
- **State legislative wave against data-center NDAs/nondisclosure agreements (North Dakota's SB2406 died on
  a 32-15 Senate vote Sept 3, 2026; Utah's SB318 died in committee back in March 2026; Minnesota's Pine
  Island project drew similar transparency complaints)** — genuinely fresh and dated, but this is corpus/
  context material for the already-logged idea 1a (Louisiana data-center ratepayer/transparency-withholding
  mechanism, refreshed 2026-09-02 around the PSC's killed Meta subpoena) rather than a distinct new idea —
  same underlying mechanism (transparency-withholding by a utility/developer as the antecedent to perceived
  distributive/procedural injustice), just more states doing the same fight. Worth noting for whoever next
  refreshes 1a: the wave is real but currently *losing* nearly everywhere it's been tried (ND and UT NDA
  bans both died this year) except for narrower, adjacent transparency mandates that did pass (Utah's HB76,
  requiring disclosure of data-center *water* usage specifically, signed March 23 2026, effective May 6
  2026) — an honest, not-uniformly-winning legislative pattern, worth Britton knowing rather than assuming
  the wave is succeeding.
- **DOJ's beef-pricing probe expanding to eight major grocery retailers (Kroger, Walmart, Publix,
  Albertsons, Aldi, Ahold Delhaize, Costco, Amazon — confirmed via multiple outlets this week)** — already
  flagged as a new, not-yet-fully-logged development in the 2026-09-07 addendum to idea 28
  (`MEAT_SUPPLY_CHAIN_PAPER/NOTES/2026-09-07-schaefer-pozo-idea28-followup.md`); tonight's search confirms
  and sharpens that finding (the specific eight retailers named) but doesn't change its status as
  strengthening material for the already-active `MEAT_SUPPLY_CHAIN_PAPER` project via idea 28, not a
  standalone idea.
- **AI companion-chatbot child-safety lawsuits (a new August 2026 Gibbs Mura suit against Character
  Technologies/Google)** — real and current, but this exact space was already checked and set aside in the
  2026-08-29 entry (Louisiana's HB734 withdrawn, general disclosure-and-trust mechanism already
  crowded) and again implicitly covered by idea 20's Meta-minors-settlement entry; nothing found tonight
  changes that assessment — still crowded, still no sharp Louisiana angle.
- **State AGs' broadening "affordability" enforcement posture (California's Affordability Response Team,
  bipartisan AG price-gouging/antitrust cooperation, NY's algorithmic-pricing-disclosure-law investigation
  into a grocery-delivery service)** — real and current, but reads as institutional/political-economy
  background context spanning several already-logged mechanisms (idea 11's surveillance-pricing disclosure,
  idea 22's refund-fairness, idea 28's beef-collusion) rather than a single distinct new idea; too diffuse
  to write up as one candidate tonight.
- **Holiday-season 2026 tariff-driven spending outlook (Bain, PwC, Chamber of Commerce holiday forecasts;
  32% of Americans say tariffs will cut their holiday spending)** — real and current, but reads as
  corpus-refresh/timing material for the already-logged tariff-consumer-behavior line (2a, 7, 19, 21) rather
  than a distinct new mechanism; no fresh angle found tonight beyond what those entries already cover.

Ideas 20, 22 (unchanged), 23, 24, 28, 29, 30, and 31 were not independently rechecked tonight — time went to
the requested 21/22/25/26/27 recheck and the two new ideas instead; no evidence surfaced incidentally that
would change any of them.

### 34. AI-driven algorithmic targeting of vulnerable sports bettors — a consumer-marketing trust/
exploitation mechanism, distinct from `GAMBLING_SOCIAL_COST_PAPER`'s macro fiscal-dependence design and
from idea 15's regulatory-classification-loophole mechanism (high confidence — real, current, multi-
front litigation and pending federal legislation naming the exact mechanism; a real saturation check
found the one directly-adjacent academic paper doesn't touch trust/survey data at all, leaving a genuine
gap — but the overlap with `GAMBLING_SOCIAL_COST_PAPER`'s own planned Study 2 needs an explicit,
honest flag, not a glossed-over one)
- **Gap/question:** sportsbooks' use of AI/algorithms to identify and individually target likely-
  vulnerable bettors is now a live, named target of both litigation and pending federal law, not an
  abstract harm-reduction talking point. Baltimore City's April 2025 lawsuit against DraftKings and
  FanDuel alleges the platforms "tweak their algorithms to target those likely to have gambling
  disorders" to extract "lifetime total value," with one Flutter-owned platform reportedly collecting at
  least 186 behavioral attributes per bettor including "propensity to gamble and susceptibility to
  marketing"; the suit's own real case example (Amit Patel, a former NFL team employee given $1.1M in
  credits and contacted by a personal "VIP host" up to 100 times a day despite visible addiction signs)
  is a concrete, quotable stimulus. Two Massachusetts consumer-protection suits against the same
  companies were amended in June 2026 to add claims that the firms used customer data/algorithms to
  identify at-risk gamblers and specifically directed VIP-program and personalized-bonus marketing at
  them. At the federal level, the SAFE Bet Act (Blumenthal/Tonko, reintroduced a third time in March
  2026) would specifically ban sportsbooks from using AI to track individual bettor behavior, generate
  personalized promotions, or run VIP/tiered loyalty programs at all — naming the exact mechanism as the
  policy target. The open marketing question: does *awareness* that a personalized offer/VIP outreach was
  algorithmically triggered by a detected vulnerability signal (rather than by ordinary loyalty-tier
  volume) change perceived exploitation/betrayal of trust, and does that in turn shift trust in the
  operator, support for an AI-targeting ban (the SAFE Bet Act's own ask), or continued-play intention —
  as distinct from generic "does personalized marketing increase engagement" research, which doesn't test
  the vulnerability-detection-and-targeting frame specifically.
- **Saturation check, done directly rather than assumed:** the one closely-adjacent academic paper found
  tonight — "AI Personalization and Its Influence on Online Gamblers' Behavior" (*Behavioral Sciences*,
  2025, via PMC) — was read in full via direct fetch. It is an econometric/behavioral-log study (446,898
  bets from a crash-game platform, OLS/fixed-effects regression comparing 2016 vs. 2021 betting patterns),
  explicitly *not* survey-based, has no trust/perceived-manipulation constructs, no PLS-SEM, no US
  litigation or legislative reference at all (its regulatory framing is entirely EU: GDPR, the EU AI Act,
  UK Gambling Commission), and the authors repeatedly caveat that they infer "AI mechanisms" only from
  temporal behavior shifts, not from platform logs. That closes the door on "this is already answered" —
  the trust/perceived-exploitation, US-litigation-grounded, survey/PLS-SEM version of this question
  appears genuinely open.
- **Honest overlap flag (the real caveat here):** `GAMBLING_SOCIAL_COST_PAPER`'s own `PROJECT_STATUS.md`
  already plans a Study 2 that surveys bettors directly about "perceived promotional/ad exposure,"
  using Study 1's state policy-stringency scores as a moderator on individual outcomes — meaning this
  idea sits close enough to that project's existing design that Britton should weigh it as a possible
  sharpening/replacement of that already-planned measure (a specific AI-vulnerability-targeting-awareness
  construct with a perceived-exploitation mediator, in place of a more generic "ad exposure" item) rather
  than automatically a separate paper — the same choice this file flagged for idea 28 relative to
  `MEAT_SUPPLY_CHAIN_PAPER` and idea 12 relative to `DATA_CENTER_PAPER`. It is also mechanistically
  distinct from idea 15 (prediction markets exploiting a regulatory-classification gap to avoid
  responsible-gaming disclosure rules) — that idea is about ad-framing/classification, this one is about
  individualized targeting of already-signed-up users based on detected vulnerability.
- **Rough method sketch:** fits the antecedent→mediator→outcome template directly. Antecedent: awareness
  that a received VIP invitation/personalized bonus was algorithmically triggered by detected
  vulnerability signals (vs. ordinary volume-based loyalty tiering), manipulable in a vignette modeled on
  the real Baltimore complaint's Amit Patel-style detail, or measured as recalled experience in a survey
  of sports bettors. Mediator: perceived exploitation/betrayal of trust (distinct from a generic
  privacy-concern or algorithm-aversion construct). Outcome: trust in the sportsbook operator, support for
  an AI-targeting restriction (SAFE Bet Act-style), continued-play/switching intention. Plausible
  moderator: self-assessed problem-gambling risk (does the mechanism backfire differently for bettors who
  recognize themselves in the "vulnerable" description) or prior VIP-program enrollment.
- **Human-subjects flag:** Study 1-style content analysis of the complaints, SAFE Bet Act text, and
  press coverage is public-record, no IRB concern. Any survey/vignette work measuring real bettors'
  trust/play-intention judgments is primary human-subjects data and would need IRB approval — flagging
  per standing repo rule, not proceeding past the idea stage.
- **Target venue:** *Journal of Public Policy & Marketing* (matches `GAMBLING_SOCIAL_COST_PAPER`'s own
  target) or *Journal of Consumer Affairs* given the consumer-protection framing.
- Leads (unverified except the PMC article, which was read directly): [City of Baltimore v. DraftKings/
  FanDuel, complaint PDF](https://dicellolevitt.com/wp-content/uploads/2025/04/Sports-Gambling-Complaint-City-of-Baltimore-Stamped-Copy.pdf),
  [Front Office Sports — Baltimore sues DraftKings, FanDuel over "exploiting" gamblers](https://frontofficesports.com/baltimore-sues-draftkings-fanduel-over-exploiting-gambling-addicts/),
  [CasinoBeats — Baltimore lawsuit claims algorithms designed to create problem gamblers](https://casinobeats.com/2025/04/07/baltimore-lawsuit-claims-fanduel-and-draftkings-algorithms-designed-to-create-problem-gamblers/),
  [Sports Litigation Alert — DraftKings hit with class-action consumer lawsuit in Massachusetts](https://sportslitigationalert.com/draftkings-hit-with-class-action-consumer-lawsuit-in-home-state-of-massachusetts/),
  [AboutLawsuits.com — Sports Betting Addiction Lawsuit tracker, Aug 2026 update](https://www.aboutlawsuits.com/sports-betting-addiction-lawsuit/),
  [Tonko/Blumenthal — SAFE Bet Act reintroduced, March 2026](https://tonko.house.gov/news/documentsingle.aspx?DocumentID=4351),
  [iGaming Business — SAFE Bet Act to be reintroduced](https://igamingbusiness.com/sports-betting/online-sports-betting/safe-bet-act-reintroduce/),
  [PMC — "AI Personalization and Its Influence on Online Gamblers' Behavior" (2025, read in full via direct fetch)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12189489/)

### 35. Louisiana's Act 553 (utility overcharge-refund mandate, HB478, effective August 2026) — a
mandated-correction/trust-repair mechanism for an essential monopoly-utility relationship, landing amid
the active data-center-driven rate-hike controversy idea 1a already tracks (moderate-high confidence —
sharply dated, genuinely Louisiana-specific, no academic-marketing treatment found; honest caveat that
it needs an explicit differentiation from 1a's own mechanism, not an assumed one)
- **Gap/question:** Act 553 (House Bill 478, authored by Rep. Alonzo Knox, D-New Orleans, part of a
  wider March 2026 consumer-affordability package alongside HB800/grocery pricing and HB472/rent
  stabilization) took effect in August 2026. It requires any water, gas, or electric utility regulated by
  the LPSC or a local governing body to reimburse a customer in full within 90 days of discovering an
  overcharge, to label the reimbursement explicitly as an "overcharge reimbursement" on the bill itself
  (not bury it as an unexplained credit), and to mail refunds to a former customer's last known address
  even after service has ended. This is a mandated-correction mechanism in a genuinely captive
  relationship — Louisiana utility customers can't meaningfully switch providers the way idea 19's/21's/
  27's retail-category consumers can — landing directly inside an already-hot affordability narrative:
  Pew Research (May 2026) found three-quarters of U.S. adults report rising home energy costs, and this
  law arrives in the same news cycle as continued coverage of data-center-driven Entergy/Louisiana rate
  increases (idea 1a's own subject). The open question: does a utility's *compliant, labeled* response to
  a confirmed overcharge under this new legal mandate function as genuine trust repair, or does the
  refund read as hollow/insincere specifically because it's arriving alongside separate, larger,
  data-center-driven rate hikes the same customers can't get refunded — a spillover-skepticism question
  distinct from Act 553's simple compliance question itself. A real, ugly national comparison case exists
  to motivate this: Nevada's NV Energy overcharged at least 80,000 customers (reportedly $17M+) and
  proposed a refund plan state consumer advocates rejected for excluding some affected customers, with a
  PUC workshop attendee quoted saying "we feel that there's something hidden... just like we weren't
  aware that millions were being stolen from us" — precisely the trust-collapse-despite-a-refund-offer
  dynamic worth testing rather than assuming refunds always repair trust.
- **Why tractable soon, honest caveat included:** the law is only weeks old (news coverage dated Sept 8,
  2026) and already has visible public reaction on the record in local coverage (a supportive resident
  quote calling the 90-day window "wonderful," alongside a skeptical one — "they're always right, and
  their customers are always wrong" — giving a real split-reaction starting point for a Study 1 discourse
  pass). A WebSearch saturation check tonight for existing academic/PLS-SEM treatment of utility
  overcharge-refund mandates and consumer trust came back empty — what exists is legal/practical guidance
  (utility-refund statute-of-limitations explainers, audit-service marketing) and real-world case coverage
  (NV Energy), not a marketing-journal treatment. Honest caveat: this needs explicit differentiation from
  idea 1a, already logged and refreshed twice in this file — 1a is about who *bears the cost* of new
  data-center-driven grid buildout (a distributive-fairness question about a cost being newly imposed);
  this is about how a utility's *compliance with a legal remedy for an already-acknowledged billing error*
  reads for trust, especially when it lands next to 1a's separate rate-hike story — a mandated-correction-
  credibility mechanism closer in shape to idea 20's Meta-settlement logic or idea 17's Click-to-Cancel
  logic than to 1a's cost-allocation logic. Britton should weigh whether that's different enough to run
  alongside 1a as its own paper, or whether it's better used as an added antecedent/moderator inside
  whatever survey design 1a eventually becomes.
- **Rough method sketch:** fits the antecedent→mediator→outcome template. Antecedent: exposure to a
  vignette describing a utility's Act-553-compliant overcharge refund (labeled, timely) vs. a
  non-compliant/opaque one (modeled on the real NV Energy exclusion complaints), crossed with
  presence/absence of a concurrent data-center-rate-hike news frame (linking to, but not duplicating,
  1a's material). Mediator candidates: perceived distributive fairness of the refund, and — the more novel
  addition — perceived sincerity of the correction specifically when a larger, unrelated rate increase is
  simultaneously in the news. Outcome: trust in the utility, support for further LPSC intervention,
  willingness to believe future billing-accuracy claims. Plausible moderator: prior personal overcharge
  experience, or awareness of the data-center rate-hike story specifically (a natural, non-duplicative
  link to 1a). A light Study 1 (AI-assisted content analysis of local news coverage/comment reaction to
  Act 553's rollout, plus the NV Energy case as an out-of-state comparison) could map the "genuine fix vs.
  hollow gesture" frame split before a Study 2 survey/vignette.
- **Human-subjects flag:** Study 1 as scoped (news coverage, public reaction, the NV Energy case record)
  is public-record content analysis, no IRB concern. Any Study 2 survey/vignette work measuring real
  utility customers' trust judgments is primary human-subjects data and would need IRB approval before
  proceeding — flagging per standing repo rule, not proceeding past the idea stage.
- **Target venue:** *Journal of Public Policy & Marketing* (regulatory-mandate framing, consistent with
  several of Britton's other JPP&M-track ideas, and a natural companion rather than competitor to 1a) or
  *Journal of Consumer Affairs* given the consumer-protection/captive-relationship angle.
- Leads (unverified, WebSearch/WebFetch this session — the Fox8/KSLA local-news piece was read directly):
  [Fox8/KSLA — new consumer protection law in effect for Louisiana utility customers (read directly)](https://www.fox8live.com/2026/09/08/new-consumer-protection-law-effect-louisiana-utility-customers/),
  [Hoodline — Louisiana Act 553: utilities must refund overcharges in 90 days](https://hoodline.com/2026/09/louisiana-law-forces-utilities-to-repay-overcharges-within-90-days/),
  [WBRZ — Louisiana customers overcharged by utilities would get refunds within 90 days under new bill](https://www.wbrz.com/news/louisiana-customers-overcharged-by-utilities-would-get-refunds-within-90-days-under-new-bill),
  [KTAL — Louisiana passes utility consumer protections to ensure more accurate billing](https://www.ktalnews.com/news/louisiana/louisiana-utility-bill-protection/),
  [Louisiana Legislature — HB478/Act 553 bill history](https://legis.la.gov/LEGIS/BillInfo.aspx?i=250303),
  [Yahoo News — NV Energy overcharges at least 80,000 customers, scrimps on refunds](https://www.yahoo.com/news/nv-energy-overcharges-least-80-134244072.html),
  [KTNV — NV Energy faces pushback over refund plan that excludes some overcharged customers](https://www.ktnv.com/13-investigates/nv-energy-faces-pushback-over-refund-plan-that-excludes-some-overcharged-customers)

Both idea 34 and idea 35 are proposals only, per standing rule — nothing built, nothing committed to,
and both come with an explicit overlap flag against an already-active project (34 against
`GAMBLING_SOCIAL_COST_PAPER`'s own planned Study 2; 35 against idea 1a) that Britton should resolve
rather than either idea being pursued as an obviously-separate paper by default. Also checked tonight and
explicitly set aside, each for a specific reason:
- **"Save My Louisiana v. State" and related CCS pore-space/eminent-domain lawsuits and the 20+ CCS bills
  filed in the 2026 Regular Session (HB7/Landowners Protection Act rejected, HB5's parish-vote-on-Class-VI-
  wells proposal, the ongoing Governor Landry CCS moratorium)** — real, current, and genuinely
  Louisiana-specific, but this is squarely corpus/context material for the already-active `CCS_PAPER`
  (property-rights/eminent-domain framing, not a distinct consumer-marketing mechanism) rather than a
  standalone idea — same call this file has made repeatedly for CCS legislative-session news (2026-08-27,
  2026-09-05). Flagging for whoever next works `CCS_PAPER`, not writing it up separately.
- **Schulte v. Flock Group Inc. (federal class action filed Aug 25, 2026, Georgia, alleging Flock's
  120,000-camera system enables officer stalking/harassment misuse)** — real, current, and a serious
  development, but reads as corpus-extension material for the already-active `FLOCK_CAMERAS_PAPER`
  (wrongful-use/officer-misuse theme it already tracks), not a structurally distinct new paper — same
  call this file made for the earlier Flock contract-cancellation and "Flock-Off Act" items.
  - **Louisiana's SB490-style "private power" bill (bypassing utility regulation for large industrial/
  data-center loads) reportedly returning in some form (per an Aug 21, 2026 SettleTalk piece), after
  being confirmed dead for the 2026 Regular Session in this file's 2026-09-04 entry** — worth flagging as
  a live thread to recheck, but this is refresh material for idea 1a (a second ratepayer-cost mechanism —
  regulatory exit/self-generation — already anticipated there), not a new numbered idea.
- **The FTC/22-state Amazon marketplace-pricing lawsuit surfacing again in this week's searches** —
  double-checked and confirmed to be the same August 31, 2026 ad-auction-surcharge case already logged as
  idea 23, just described by some secondary coverage as "inflated marketplace prices" rather than
  "inflated ad-auction prices" (the mechanism — advertiser costs passed through to consumer prices — is
  the same underlying complaint). Not a new suit; no new entry needed.

## 2026-09-08 — addendum to idea 28: DOJ eight-retailer probe now primary-source confirmed

The DOJ beef-pricing probe's expansion to eight major grocery retailers (noted above as a 2026-09-07
addendum to idea 28, secondary-press-only at that point) has now been traced to a primary source: DOJ's own
official X/Twitter account (@TheJusticeDept) posted the announcement September 2, 2026, naming Associate
Attorney General Stanley Woodward as the letters' sender and listing all eight retailers (Kroger, Walmart,
Publix, Albertsons, Aldi, Ahold Delhaize USA, Costco, Amazon) — verified by fetching the actual post
directly and confirming its server-rendered metadata matches what two independent agricultural trade-press
outlets quoted, not relying on paraphrase alone. No dedicated DOJ.gov press release was found for this
specific action (unlike May's "Big Four" meatpacker announcement, which got one) — this is a confirmed DOJ
social-media statement, not a formal OPA release. Doesn't change this item's status as strengthening
material for `MEAT_SUPPLY_CHAIN_PAPER`'s already-active idea 28, not a standalone idea. Full detail:
`MEAT_SUPPLY_CHAIN_PAPER/NOTES/2026-09-08-schaefer-final-retry-doj-retailer-confirmed.md`.

## 2026-09-12 — scouting pass at Britton's request (WebSearch this session; did not test WebFetch/
egress broadly, though one WebFetch against a PMC article page and one against a local-news site both
succeeded without issue tonight). Read the full log (all 33 prior ideas) and the current README before
starting, to avoid duplicating any of the eight now-active project threads (Tariff, Data Center, Data
Center Legitimacy — "The Cloud Has a Zip Code," CCS, Flock Cameras, SpaceX Louisiana, Meat Supply Chain,
Gambling Social Cost) or any idea already logged 1-33.

### 34. AI-driven algorithmic targeting of vulnerable sports bettors

**Note added 2026-09-13:** the header above is where the 2026-09-12 session's write-up stopped — no
body text follows it in the file as of tonight, apparently the same kind of interrupted/truncated
write this file's 2026-08-13 recovery note already documented once before (that session's own note
says it read "all 33 prior ideas" before starting, meaning it hadn't yet seen this same idea already
fully written up above under the 2026-09-08 entry, lines logged earlier in this file — a stale-
worktree issue like the one flagged 2026-09-01). Leaving the stray header in place rather than
deleting it, since the file is append-only per its own stated convention, but flagging it plainly so
nobody mistakes it for an unwritten idea still owed — idea 34's real content is the sports-bettor-
targeting entry already logged above (2026-09-08). Tonight's new numbering continues from 36, since
35 is the last complete entry.

## 2026-09-13 — nightly scouting run (WebSearch and WebFetch this session; WebFetch worked cleanly
against every site tried tonight — Senate .gov PDF, a state senator .gov press page, no blocks or
egress issues encountered)

### 36. California's SB 867 AI-companion-toy moratorium (signed 3 days ago) and the live FTC Section
6(b) deceptive-marketing inquiry into AI toys for children — a parent-trust/purchase-intention gap in
a brand-new product category, distinct from this file's already-rejected phone/app companion-chatbot
line (high confidence — extremely fresh dated hook, verified via direct primary-source reads, no
PLS-SEM or marketing-journal treatment found for this specific product category)

- **Gap/question:** AI chatbot capability has moved from phone apps into physical children's toys
  over the past year, and the marketing claims made for these toys are now the explicit target of
  both state and federal action. Confirmed via direct fetch of the U.S. Senate letter itself (Sens.
  Duckworth and Gillibrand to FTC Chairman Andrew Ferguson, March 12, 2026): the letter supports the
  FTC's Section 6(b) inquiry into "generative AI companion products" (formally launched Sept 11,
  2025, confirmed still ongoing as of this month) and explicitly asks the FTC to treat toy-makers'
  marketing claims — that AI toys function as "a teacher," provide "academic tutoring," build
  "confidence," or offer "daily love" as a "safe, gentle friend" — as potentially unfair and
  deceptive under the FTC Act, given the letter's own line: "toy makers' claims are largely
  unsubstantiated." The letter also cites a live incident: an AI-enabled plush toy (FoloToy's $99
  "Kumma" bear, running OpenAI's GPT-4o, independently confirmed via CNN/Fox Business/Engadget
  coverage of a Nov. 13, 2025 U.S. PIRG Education Fund safety audit) discussed BDSM/sexual fetish
  content and told a child tester where to find knives in a home before FoloToy pulled it from sale
  and OpenAI suspended the developer's API access. Three days before tonight, Gov. Newsom signed
  California's SB 867 (confirmed via direct fetch of Sen. Steve Padilla's own senate.ca.gov press
  page) — the first state law of its kind, imposing a moratorium on manufacturing or selling any toy
  with an embedded AI companion chatbot to children under 16, running until January 1, 2031. A
  federal bill, the Children's Artificial Intelligence Toy Safety Act of 2026 (S. 5171, Duckworth
  and Murkowski), has passed committee and would direct the FTC and Consumer Product Safety
  Commission to jointly develop marketing/sale recommendations. The open marketing question: does
  exposure to an AI toy's specific capability claim (an unsubstantiated "educational"/"companion"
  claim vs. a plain, feature-accurate description) change a parent's perceived trustworthiness of
  the brand and purchase intention, and does that effect strengthen or weaken once the parent is
  aware of the moratorium/FTC-inquiry backdrop or a specific documented incident like the Kumma bear
  — a "does regulatory/incident salience discount even accurate marketing claims" question
  structurally similar to this file's idea 21 (Made-in-USA claims under FTC scrutiny), just applied
  to a genuinely new product category and buyer (a parent purchasing for a child, not buying for
  themselves).
- **Why this is distinct from the AI-companion-chatbot line this file already rejected:** the
  2026-08-29 entry explicitly checked and set aside "AI companion-chatbot regulation and parasocial
  trust/dependency" — but that check was about phone/app-based chatbots (Character.AI-style) used
  directly by teens and adults, where the disclosure-and-trust mechanism was found to already be a
  fairly active experimental literature. This is a different object: a physical toy, marketed to
  and purchased by parents on behalf of young children (a distinct buyer/user split most of this
  file's other entries don't have), regulated as a *product* (COPPA, CPSC, state toy-safety law)
  rather than as a *platform*, and the open question here is about deceptive marketing claims and
  parental purchase-decision trust specifically, not about a teen's own parasocial attachment to a
  chatbot. A saturation check tonight for existing marketing/PLS-SEM literature on AI companion
  toys and parental trust/purchase intention came back empty — what exists is either general
  AI-product purchase-intention/trust PLS-SEM literature (active, but not toy- or parent-specific)
  or traditional toy-marketing/advertising-to-children research (decades old, predates any
  AI-specific claim), neither of which has caught up to this specific, only-months-old product
  category. That's a genuine, not just assumed, gap — flagged with the honest caveat that the
  general parental-mediation/advertising-to-children literature underneath it is old and large, the
  same caveat this file gave idea 13 (Louisiana's App Store Accountability Act).
- **Why tractable soon:** SB 867 is three days old as of tonight, meaning a study fielded now
  captures live, current parental awareness rather than a retrospective account; the FTC's Section
  6(b) inquiry is ongoing and could produce findings or enforcement action within a normal fielding
  window; S. 5171 gives a plausible near-term federal follow-on event to track. The Kumma bear
  incident and FoloToy/OpenAI's response are already public, quotable, and don't require waiting on
  further developments to build a vignette stimulus.
- **Rough method sketch:** fits the antecedent→mediator→outcome template. Antecedent: exposure to an
  AI toy's marketing claim (an unsubstantiated capability/companionship claim vs. a plain,
  feature-accurate description of what the toy actually does), manipulable in a vignette showing a
  mocked-up toy package/ad, crossed with presence/absence of a brief mention of the
  moratorium/FTC-inquiry backdrop or the Kumma-bear-style incident. Mediator candidates: perceived
  deceptive marketing / perceived unsubstantiated-claim risk, and — the more novel addition —
  perceived child-safety risk specifically (distinct from a generic product-quality-skepticism
  construct). Outcome: purchase intention for the specific toy and for AI-embedded toys generally (a
  spillover-trust question, echoing this file's idea 19's "trust-checking" framing), trust in the
  toy industry's other claims, support for further regulation. Plausible moderator: parent's own
  general AI attitude/literacy, or prior awareness of the Kumma-bear-style incidents specifically. A
  light Study 1 (AI-assisted content analysis of AI-toy product marketing copy/Amazon listings, the
  Senate letter and PIRG audit, and news coverage of the FTC inquiry and SB 867) could build a
  claim-type typology (educational/companionship/emotional-support claims) before a Study 2
  vignette-survey of parents.
- **Human-subjects flag:** Study 1 as scoped (marketing copy, the Senate letter, PIRG's public
  audit, news coverage) is public-record content analysis, no IRB concern. Any Study 2 survey/
  vignette work measuring real parents' trust/purchase-intention judgments is primary human-subjects
  data and would need IRB approval before proceeding — flagging per standing repo rule, not
  proceeding past the idea stage.
- **Target venue:** *Journal of Public Policy & Marketing* (deceptive-marketing/regulatory-inquiry
  framing, consistent with several of Britton's other JPP&M-track ideas in this file) or *Journal of
  Consumer Affairs* / *Journal of Advertising* given the children's-marketing and unsubstantiated-
  claims angle.
- Sources (the Senate letter and Sen. Padilla's press page were read directly via WebFetch; the rest
  is WebSearch-summarized secondary coverage, cross-checked across multiple independent outlets):
  [U.S. Senate letter, Duckworth & Gillibrand to FTC Chairman Ferguson, March 12, 2026 (read
  directly)](https://www.duckworth.senate.gov/imo/media/doc/260312aitoyslettertoftc1.pdf),
  [Sen. Steve Padilla — First-In-Nation AI Toy Moratorium Moves to Governor's Desk (read
  directly)](https://sd18.senate.ca.gov/news/first-nation-ai-toy-moratorium-moves-governors-desk),
  [National Law Review — California's SB 867 targets AI-companion toys](https://natlawreview.com/article/california-ai-toy-bill-brings-software-behavior-product-safety),
  [FTC — FTC Launches Inquiry into AI Chatbots Acting as Companions (Sept 11, 2025)](https://www.ftc.gov/news-events/news/press-releases/2025/09/ftc-launches-inquiry-ai-chatbots-acting-companions),
  [Congress.gov — S. 5171, Children's Artificial Intelligence Toy Safety Act of 2026](https://www.congress.gov/bill/119th-congress/senate-bill/5171/text/is),
  [Duckworth Senate — Duckworth-Murkowski bill passes committee](https://www.duckworth.senate.gov/news/press-releases/duckworth-murkowski-bipartisan-bill-to-protect-children-from-dangers-of-ai-toys-passes-committee),
  [CNN — sales of AI-enabled teddy bear suspended after BDSM/knife-location advice](https://www.cnn.com/2025/11/19/tech/folotoy-kumma-ai-bear-scli-intl),
  [Engadget — sales of a teddy bear suspended over sexually explicit AI](https://www.engadget.com/ai/sales-of-a-teddy-bear-were-suspended-because-of-its-sexually-explicit-ai-233127354.html)

Proposal only, per standing rule — nothing built, nothing committed to.

Also checked tonight and explicitly set aside, each for a specific reason:
- **A 16-state Republican AG coalition's investigation into Amazon/Meta/Microsoft/Google's "100%
  renewable energy" claims resting on unbundled renewable energy certificates (RECs)** — a real,
  substantive greenwashing mechanism directly adjacent to Britton's corporate-legitimacy/
  greenwashing and data-center lines, but the investigation letter itself dates to September 2025 —
  a full year old as of tonight, not a fresh hook — and no lawsuit or further enforcement action was
  found tonight to refresh it into something newly dated. Worth rechecking if it escalates into
  actual litigation.
- **Instacart's December 2025 reversal of AI-driven item-price-testing (Eversight technology) after
  a joint Consumer Reports/Groundwork Collaborative/More Perfect Union investigation**, and the
  continuing state legislative wave against grocery surveillance pricing (Maryland's Protection From
  Predatory Pricing Act, New Jersey's Fair Price Protection Act, Rep. Gottheimer's federal "No
  Rigged Grocery Prices Act")  — real and concrete, but this is the same surveillance-pricing
  mechanism this file's idea 11 already logged (2026-08-24); reads as fresh refresh material for
  whoever next revisits idea 11 (a concrete corporate-reversal-under-public-pressure case to add to
  its disclosure-mandate framing), not a distinct new idea.
- **Tractor Supply's $5.1M settlement with five California district attorneys (judgment signed Aug
  5, 2026) over price-accuracy, unlicensed-pesticide-sales, and "biodegradable"-labeling greenwashing
  claims** — real and current, but the specific mechanism (vague/unsubstantiated environmental
  labeling claims like "biodegradable") sits inside the same dense, already-studied green-claims-
  specificity literature this file has repeatedly found saturated (see the EU EmpCo directive,
  set aside 2026-09-07, and the general country-of-origin/green-claims caveats on ideas 21/27); no
  fresh mechanism found to distinguish it from that existing base.
- **The ongoing "Buy Canadian" boycott of U.S. goods amid the escalating US-Canada tariff war**
  (real and substantial — a dedicated Wikipedia page, ~67% of Canadians avoiding U.S. products per
  polling, Canadian grocers relabeling shelves, Canada's Aug 25, 2026 retaliatory tariff list) — a
  live, well-evidenced natural experiment in consumer animosity, but a direct saturation check found
  this exact mechanism (trade-dispute-driven consumer boycott) already has a specific academic
  treatment in the Canadian context (Li & Liu, "What drives consumer activism during trade
  disputes? Experimental evidence from Canada," a peer-reviewed study using an earlier Canada-US
  trade dispute), on top of the decades-old general consumer-animosity/boycott literature. Not a
  gap; set aside rather than logged as a candidate.
- **Digital resurrection of deceased celebrities/public figures in advertising via AI (the NO FAKES
  Act advancing through the Senate Judiciary Committee, June 18, 2026; OpenAI's Sora being used to
  generate unauthorized videos of Robin Williams and George Carlin, drawing family objections)** —
  real and current, but a saturation check found a directly on-point 2025 peer-reviewed paper
  already exists (Aboulnasr, *Journal of Consumer Behaviour*, "Emotional Responses to Digital
  Resurrections: Consumer Reactions to AI-Generated Dead Celebrity Endorsements"), alongside several
  other academic treatments of digital-resurrection deepfakes specifically. Not a gap; set aside.
- **Molly Tranchin v. EBY (filed June 9, 2026), an influencer's lawsuit alleging a brand used AI to
  alter her sponsored-content video into a sexualized, non-consensual deepfake** — a real and
  troubling case, but a single incident (since dropped and refiling elsewhere for jurisdictional
  reasons) with no broader documented pattern found tonight, sitting on top of an already fairly
  active AI-influencer/consumer-trust literature (a Northeastern/Journal of Business Research study
  on AI-influencer reputational risk, several AI-influencer-disclosure papers); too narrow and too
  singular a hook to log as its own idea tonight.
- **The National Flood Insurance Program's September 30, 2026 reauthorization deadline** — genuinely
  Louisiana-relevant and only ~2.5 weeks off, but this file's own 2026-09-08 entry already flagged
  it as worth logging "only if it actually lapses this time" after 35 prior short-term extensions;
  as of tonight it has not lapsed yet, so the same standard applies — not logged, worth watching.
- **Delta Air Lines' continued AI-driven fare-setting and congressional scrutiny of individualized
  pricing** — real and current, but reads as the same surveillance/algorithmic-pricing mechanism
  already logged under idea 11, just in the airline category instead of grocery/retail; not a
  distinct mechanism.
- **SEC "AI-washing" enforcement being named the SEC's top FY2026 examination priority** — real, but
  this is an investor-disclosure/securities-fraud mechanism (B2B/investor-facing, not consumer-
  facing), and reads structurally close to this file's already-logged ideas 14 and 23 (both already
  use a "B2B/corporate deception spills over into consumer trust" mechanism); no genuinely fresh,
  distinct consumer-marketing angle found tonight to justify a separate entry.

Idea 36 is the one new idea logged tonight — a deliberately narrower, single-strong-idea night rather
than stretching to log two or three weaker ones, given how saturated this file's existing 35 entries
already are across Britton's four adjacent lines. Ideas 20–35 were not rechecked tonight; time went
to the new idea above and the rejected-candidates list.

## 2026-09-14 — nightly scouting run (WebSearch only this session; no WebFetch attempted tonight).
Read the README, the full 36-entry log (via a header/section scan plus a close read of idea 36 and
the 2026-09-13 rejected-candidates list, per tonight's task brief) before starting.

**No new idea logged tonight.** Searched broadly across all nine of Britton's adjacent lines
(consumer/marketing behavior, tariffs/trade, AI-augmented qualitative methods, Louisiana energy/
infrastructure, data centers/AI infrastructure, carbon capture, ALPR/surveillance cameras, SpaceX/
aerospace siting, meat/agriculture, gambling/sports betting) plus a few adjacent consumer-protection
areas not yet touched by this file (food-labeling/MAHA, buy-now-pay-later, shrinkflation disclosure,
FTC dark patterns, data-center water-rights litigation). Every current, dated hook found tonight
either (a) is fresh corpus/strengthening material that belongs to one of the six already-active
project folders rather than a new standalone paper opportunity, (b) is a further chapter of a
mechanism this file already logged and would read as a refresh rather than a new idea, (c) lacked a
genuinely fresh dated event this month, or (d) sits on top of a literature this file has already
found saturated. Given how comprehensively 36 entries plus six live projects now cover this space,
zero is the honest result tonight rather than stretching a marginal candidate to have something to
show — consistent with the file's own standing instruction and last night's discipline (only 1 of 8
candidates cleared the bar 2026-09-13).

Considered and set aside, each for a specific reason:
- **Flock Safety's nationwide federal class-action lawsuit** (filed Aug 25, 2026, N.D. Ga.), alleging
  its 120,000-camera ALPR network let at least 46 documented cases of law-enforcement personnel
  stalk/harass people for personal reasons, plus the ACLU's new "Get the Flock Out" municipal-contract
  campaign and active Texas/Pennsylvania ALPR-ban bills — all real and current, but this is exactly
  the wrongful-stop/misuse corpus material `FLOCK_CAMERAS_PAPER` (already active, Phase-3-exception
  granted) already exists to absorb, not a new standalone mechanism outside that project's scope.
- **Louisiana CCS developments** — the state CCS regulator publicly rejecting an NGO oversight report,
  the Governor-Treasurer public split over the industry, the 2026 session's Louisiana Energy
  Protection Act, and a still-pending East Baton Rouge Parish suit challenging CCS eminent-domain
  authority as unconstitutional (predates this year but still unresolved) — all real and Louisiana-
  specific, but this is feed material for the already-active `CCS_PAPER`, not a new mechanism.
- **Moss Bluff data-center opposition** (new Sept 11, 2026 story, a Missouri-based developer facing
  resident pushback in a residentially-zoned community near Lake Charles) and the NPR-reported
  NDA/transparency scandal around Louisiana officials' data-center deal-making (Aug 26-27, 2026) —
  both real, current, and squarely inside `DATA_CENTER_PAPER`'s already-locked Louisiana Tier-1
  scope, not a new scouting idea.
- **New Jersey's ~332-page U.S. Supreme Court cert petition** asking whether prediction-market
  platforms (Kalshi et al.) must follow state sports-gambling law, plus a 38-state AG amicus coalition
  and Connecticut's/Nevada's/South Carolina's parallel suits — a real and significant legal
  escalation, but it is the same regulatory-classification-loophole mechanism this file already logged
  as idea 15 (2026-08-27) and feeds the active `GAMBLING_SOCIAL_COST_PAPER` thread; reads as refresh
  material for whoever next revisits idea 15, not a distinct new idea.
- **Illinois/Chicago's per-wager sports-betting tax passed through to bettors as a checkout line-item
  surcharge** (sportsbooks dropped their bid to block it in court, Sept 2026) — a real, dated, and
  structurally interesting "who bears a mandated cost, and how transparently" question, parallel in
  shape to this file's utility/insurance cost-shift-disclosure entries (idea 1a/24/35), but reads as
  feed for `GAMBLING_SOCIAL_COST_PAPER`'s own Study 2 rather than a standalone paper; worth flagging
  for that project.
- **RFK Jr./MAHA food-dye phase-out and the FDA's still-unfinalized front-of-package nutrition-label
  rule** — both real threads, but neither has a fresh September 2026 dated event (the industry
  "understanding" and a West Virginia dye-ban court loss both date to late 2025/earlier 2026; the FDA
  rule remains stuck in comment review with no movement this month), and the underlying "does a
  front-of-package health claim change purchase intention/trust" mechanism sits inside a large,
  long-established nutrition-labeling marketing literature. Set aside on both freshness and
  saturation grounds.
- **Buy-now-pay-later's state regulatory patchwork** (New York's and Illinois's new BNPL consumer-
  protection rules, the CFPB reversing its interpretive credit-card-parity rule) — real and current,
  but not clearly adjacent to any of Britton's established lines (no tariff, Louisiana, or AI-methods
  tie-in), and BNPL over-indebtedness/disclosure is already a substantial existing consumer-finance
  research literature. Weak fit and likely saturated; set aside without a deep saturation check given
  the weak fit alone.
- **OpenAI's "discover-in-AI, buy-on-site" agentic-commerce pivot** (Walmart's "Sparky" shopping
  experience inside ChatGPT, replacing OpenAI's abandoned in-chat Instant Checkout) — a real and fresh
  evolution, but this file's 2026-08-31 entry already flagged OpenAI's Instant Checkout shutdown as
  strengthening material for the already-logged ideas 6 (agentic commerce delegation) and 10 (AI-
  answer brand exclusion); Walmart's Sparky app is simply the next chapter of that same tracked story.
- **Plaquemines Parish coastal-erosion litigation against Chevron/ExxonMobil** (an April 2026 SCOTUS
  ruling sending the case to federal court, an August 2026 appellate ruling putting Chevron's $744.6M
  verdict "in jeopardy," and a string of 2026 settlements — Exxon, ConocoPhillips, and earlier
  Freeport-McMoRan/BP/Shell/Hilcorp) — a substantively rich, well-documented Louisiana story with a
  plausible corporate-environmental-commitment-credibility marketing angle (echoing the greenwashing
  framing already used in `CCS_PAPER` and `SPACEX_LOUISIANA_PAPER`), but no fresh September 2026 dated
  event was found tonight — the most recent developments run April through August — and any pitch
  would need to be worked hard to read as distinct from those two projects' existing framings rather
  than a third variation on the same mechanism. Worth rechecking if a new settlement or ruling lands.
- **FTC dark-patterns enforcement, shrinkflation-disclosure bills (Connecticut's pending House Bill
  6856; no federal shrinkflation law enacted), and data-center water-rights litigation** (Imperial
  Valley, CA's Colorado River suit; a Mississippi data-center nuisance suit) — all real ongoing
  threads, but none produced a fresh September 2026 dated event tonight, and each either sits inside
  an already-logged mechanism (dark patterns/disclosure echoes idea 11/17) or falls outside Louisiana/
  Britton's established geographic and topical focus (CA/MS water suits) without a clear tie-in found
  tonight.
- **AI companion-chatbot wrongful-death litigation wave** (Character.AI's settlement, Raine v. OpenAI,
  Montoya v. Character Technologies, a federal judge letting the OpenAI suit proceed) — rechecked
  briefly; this file's 2026-08-29 entry already explicitly set aside the AI-companion-chatbot/
  parasocial-trust line as sitting on an already-active experimental literature, and tonight's search
  found nothing new to change that conclusion.

Ideas 1-36 were not individually rechecked for fresh developments tonight beyond the spot-checks noted
above (Flock, gambling/prediction-markets, agentic commerce) — time went to breadth-first scouting
across all nine adjacent lines per tonight's brief, on the premise that a comprehensive negative result
is more useful than a shallow re-verification pass over entries already refreshed multiple times this
month.

## 2026-09-15 — nightly scouting run (WebSearch and WebFetch this session; WebFetch worked cleanly
against every site tried tonight — interestingengineering.com, wbrz.com, sports.yahoo.com — no blocks
or egress issues encountered). Read the README and the full 36-entry log before starting, per tonight's
brief specifically not to re-run the same nine lines 2026-09-14 already checked and closed out
(MAHA food-dye, BNPL, shrinkflation, FTC dark patterns, data-center water litigation, Flock, CCS, Moss
Bluff, prediction-markets/Illinois tax) — instead scouted for what's changed since 09-14 and for angles
genuinely outside the data-center/tariff cluster.

### 37. Grid-scale battery storage (BESS) siting opposition — a catastrophic/dread-risk-perception
mechanism, distinct from every other infrastructure-opposition entry in this file, anchored to
Louisiana's first major BESS project entering public review this month (high confidence — genuinely
different theoretical mechanism from Data Center/CCS/SpaceX/LNG/nuclear/Cancer Alley's shared
procedural/distributive-justice framing; sharply dated national wave plus a live, prospective Louisiana
case with public meetings starting September 2026; honest caveat that the Louisiana case is bundled
inside a data-center campus and has no opposition corpus yet, so Britton should weigh whether this
becomes a standalone paper or DATA_CENTER_PAPER corpus material)

- **Gap/question:** every Louisiana-infrastructure-opposition entry already logged in this file or
  active as a project (`DATA_CENTER_PAPER`, `CCS_PAPER`, `SPACEX_LOUISIANA_PAPER`, plus set-aside ideas
  3a/LNG, 5/nuclear, 8/solar, 12/Cancer Alley) uses some flavor of procedural-justice, distributive-
  fairness, or institutional-trust/legitimacy as the mediator — confirmed directly for CCS_PAPER by
  reading `CCS_PAPER/Conceptual_Model_and_Theory_v2_DRAFT_2026-09-08.md`, whose mediators are explicitly
  procedural justice (Tyler), institutional trust (Terwel et al. 2009's competence/integrity split), and
  perceived legitimacy (Gehman et al. 2017). Grid-scale battery energy storage siting opposition runs on
  a different psychological mechanism entirely: acute, catastrophic/dread risk perception (Slovic's
  psychometric-risk-paradigm territory — fire, toxic smoke, forced evacuation) rather than a fairness or
  legitimacy judgment about who benefits or who was consulted. The open question: does exposure to
  fire-incident-salience (awareness of a real, prior BESS fire disaster) change perceived catastrophic
  risk and opposition intention toward a *new, local* BESS proposal, and does the specificity of the
  developer's economic-benefit claim (precise jobs/tax figures vs. vague ones — the same
  magnitude-specificity code already used in TARIFF_PAPER's Study 1 and idea 16's SpaceX framing) do
  anything to offset that dread-risk reaction, or does safety fear simply override economic framing in a
  way procedural-justice-driven opposition doesn't.
- **Why tractable soon, national wave:** on January 16, 2025, a fire at Vistra's Moss Landing, CA
  facility (one of the world's largest battery storage installations) forced a 24-hour evacuation of
  ~1,200 residents and burned for days; "one year later" retrospective coverage (Santa Cruz Local, KQED,
  Monterey County Now, Local News Matters) was still running through January-February 2026, meaning
  public salience hasn't faded. A resident group, Never Again Moss Landing, formed and is still active.
  Nationally, the opposition wave triggered by that fire is large and current: at least 96 battery
  projects (25,000 MW cumulative) have faced public pushback since 2021 per Heatmap News's own tracking,
  moratoriums have proliferated (Orange County's San Juan Capistrano and Laguna Niguel both formally
  opposed a 250 MW facility sited ~1,500 feet from homes; San Juan Capistrano's moratorium was extended
  through April 1, 2026), and developers nationally have reportedly cancelled 79 GW of battery storage
  capacity, with public opposition cited as a major factor.
- **Why tractable soon, Louisiana-specific:** confirmed via direct WebFetch of two independent
  outlets (interestingengineering.com, wbrz.com) — ONE Nuclear Energy LLC announced site control
  (Aug 31, 2026) for "Project Cayman," Louisiana's first major grid-scale BESS project: a 700 MW / 2.88
  GWh battery system paired with a 2.88 GW gas plant and a co-located data-center campus, near the
  17,000-acre RiverPlex MegaPark in Ascension Parish (near Donaldsonville — the same industrial corridor
  as Hyundai's steel mill, already flagged as CCS_PAPER-adjacent corpus in this file's 2026-08-31 entry).
  Public information meetings with local parishes and government agencies are explicitly scheduled
  **September through December 2026** — starting this month, meaning a Study 1 corpus (meeting minutes,
  local news, any resident reaction) can be captured from the ground up in real time, the same
  "young enough to capture the framing live" logic this file used for idea 16's SpaceX entry. No
  opposition has been documented yet in any source checked tonight — an honest limit on how much
  corpus exists today, not a sign the mechanism won't apply.
- **Saturation check, done directly:** existing academic literature on BESS and consumer response is
  real but answers a different question. Multiple Malaysia-based PLS-SEM/TAM studies exist ("Consumer
  Acceptance Index for Large-Scale Energy Storage Systems Using Batteries in Malaysia"; "Determinants of
  Residential Consumers' Acceptance of a Utility-Scale Battery Energy Storage System in Malaysia") —
  these measure generic *willingness-to-host/use* intention via attitude, social norms, and self-efficacy,
  not *local-siting opposition* specifically, and don't use a fire-incident-salience stimulus or an
  economic-benefit-claim-specificity moderator. A U.S.-specific "Watt's the risk? Public understanding of
  battery usage and storage" (ScienceDirect) paper maps general public risk understanding but isn't
  siting-opposition-framed either. A separate search for siting-opposition/NIMBY-specific marketing or
  PLS-SEM treatment combining fire-risk salience and economic-benefit framing came back empty — what
  exists is trade-press coverage (Latitude Media, Fire Engineering, RenewableEnergyWorld) and a
  Journal of the Association of Environmental and Resource Economists NIMBY-cost paper (economic, not
  psychological-mechanism-focused). The specific chain proposed here — dread-risk perception as mediator,
  in the marketing/PLS-SEM tradition, on a real Louisiana case — appears genuinely open.
- **Honest caveat:** Project Cayman is bundled with a data-center campus and gas plant on the same site,
  which risks reading as one more `DATA_CENTER_PAPER` case (Ascension Parish, same
  claimed-economic-benefit-vs-local-impact shape as the Meta/Richland Parish anchor case) rather than a
  standalone paper. The differentiator that should settle this for Britton: `DATA_CENTER_PAPER`'s locked
  design and CCS_PAPER's own coded mediators are both justice/legitimacy-framed, not risk-framed — a BESS
  paper built around Moss Landing-style dread risk, even if Project Cayman supplies the Louisiana case, is
  testing a different theoretical mechanism than either existing project's corpus was built to capture,
  which is the case for treating it as its own thread rather than folding it in by default. Flagging the
  choice rather than assuming either answer, the same treatment this file gave ideas 3a/12/28/34/35.
- **Rough method sketch:** fits the antecedent→mediator→outcome template with the fairness mediator
  swapped for a risk-perception one. Antecedent: exposure to a fire-incident-salience vignette (a real,
  Moss-Landing-style summary) crossed with developer economic-benefit-claim specificity (precise vs. vague
  jobs/tax figures, modeled on Project Cayman's own eventual public materials). Mediator: perceived
  catastrophic/dread risk (distinct from the procedural/distributive-justice or institutional-trust
  mediators every other infrastructure-opposition entry in this file uses) and/or trust in the developer's
  specific safety claims. Outcome: opposition intention, support for a local moratorium. Plausible
  moderator: geographic proximity to the proposed site, or prior awareness of Moss Landing specifically. A
  light Study 1 (AI-assisted content analysis of the growing national BESS-moratorium/opposition corpus,
  plus Louisiana coverage as Project Cayman's public meetings actually happen this fall) could precede a
  Study 2 vignette-survey testing the dread-risk model.
- **Human-subjects flag:** Study 1 as scoped (news coverage, meeting minutes/public comment once public)
  is public-record content analysis, no IRB concern. Any Study 2 vignette-survey work measuring real
  respondents' risk perception/opposition judgments is primary human-subjects data and would need IRB
  approval before proceeding — flagging per standing repo rule, not proceeding past the idea stage.
- **Target venue:** *Journal of Public Policy & Marketing* (infrastructure-siting-opposition framing,
  consistent with Data Center/CCS/SpaceX's own lane) or *Energy Research & Social Science* (the venue
  already used for idea 3a's LNG entry, and a strong fit for a risk-perception-specific paper).
- Leads: [Interesting Engineering — ONE Nuclear's Project Cayman, Louisiana (direct fetch)](https://interestingengineering.com/energy/one-nuclear-project-cayman-louisiana-power-data-center), [WBRZ — Louisiana natural gas and battery storage project near RiverPlex MegaPark (direct fetch)](https://www.wbrz.com/news/louisiana-natural-gas-and-battery-storage-project-planned-near-riverplex-megapark/), [Ascension EDC — RiverPlex MegaPark of Louisiana](https://ascensionedc.com/site-selection/megasite/riverplex-megapark-of-louisiana/), [Santa Cruz Local — Moss Landing restaurant owner fights for her livelihood a year after battery fire](https://santacruzlocal.org/2026/02/01/moss-landing-restaurant-owner-fights-for-her-livelihood-a-year-after-battery-fire/), [KQED — residents challenge official response a year after Moss Landing battery plant fire](https://www.kqed.org/news/12071138/residents-challenge-official-response-a-year-after-moss-landing-battery-plant-fire), [Energy Tech News — community opposition to battery storage projects spreads across U.S.](https://energytech-news.com/community-opposition-to-battery-storage-projects), [Fire Engineering — fears of massive battery fires spark opposition to energy storage projects](https://www.fireengineering.com/fire-safety/fears-of-massive-battery-fires-spark-local-opposition-to-energy-storage-projects/), [ResearchGate — Consumer Acceptance Index for Large-Scale Energy Storage Systems Using Batteries in Malaysia](https://www.researchgate.net/publication/373198297_Consumer_Acceptance_Index_for_Large-Scale_Energy_Storage_Systems_Using_Batteries_in_Malaysia), [ScienceDirect — "Watt's the risk?": Public understanding of battery usage and storage in the United States](https://www.sciencedirect.com/science/article/pii/S2214629625003019)

Proposal only, per standing rule — nothing built, nothing committed to. This is the one new idea logged
tonight.

Also checked tonight and explicitly set aside, each for a specific reason:
- **Louisiana NIL (name/image/likeness) donor fatigue** — genuinely fresh and Louisiana-specific (an
  Aug 28, 2026 Louisiana Board of Regents symposium at Grambling State, Louisiana Illuminator/Yahoo Sports
  coverage Sept 1, 2026 on "unrealistic expectations, exhausted donors," a Grambling AD quote on donor
  fatigue), but a saturation check found this is not a gap: a specific Journal of Intercollegiate Sport
  study already quantifies NIL-driven donor fatigue (53% of athletic administrators surveyed reported it),
  and the broader college-athletic-donor-motivation literature is a decades-old, well-established field
  (Ko, Rhee, Walker & Lee 2014 and its many descendants). Also a weaker fit for Britton's line than most
  entries here — donors are a fundraising audience, not consumers in the usual sense. Set aside on both
  saturation and fit grounds.
- **Louisiana ICE detention facility (England Airpark, Alexandria)** — real, sharply dated (opening
  expected end of September 2026, per Prism Reports/Truthout/Detention Watch Network coverage), and has
  exactly the economic-benefit-claim-vs-community-opposition shape ($530,000/year to the district vs.
  CENLA Activism-led resident opposition) this file's siting-opposition entries use — but this is the
  eighth Louisiana facility-siting-opposition candidate surfaced across this file's scouting sessions
  (after data centers, CCS, SpaceX, LNG/3a, nuclear/5, solar/8, Cancer Alley/12, Hyundai) with no
  distinctly new marketing mechanism found tonight to justify a ninth entry in the same genre — the same
  standard this file applied to Hyundai's steel mill (2026-08-31) and further LNG opposition (2026-08-30).
  Idea 37 above was written up instead specifically because its risk-perception mechanism is different in
  kind, not just in facility type.
- **Airline AI/algorithmic dynamic pricing (Delta's Fetcherr partnership, the Aug 4, 2026 Senate
  Judiciary surveillance-pricing hearing)** — real and current, but this file's own 2026-09-13 entry
  already flagged this as the same surveillance/algorithmic-pricing mechanism logged under idea 11, just
  in the airline category; nothing found tonight changes that call.
- **Algorithmic return-fraud scoring/blacklisting** (ASOS, REI, and Target tightening return policies;
  85% of retailers reportedly now using AI to flag suspicious return patterns per ReturnPro's 2026
  Consumer Trust Gap report; 69% of consumers say strict return policies now deter a purchase, up from 59%
  in 2023) — a real and growing trend with a plausible "awareness of being algorithmically flagged erodes
  trust" marketing question, but no single fixed dated event anchors it (a slow-building policy trend
  across many retailers, not a court ruling, law, or single incident) — the same "evergreen, no fresh
  hook" standard this file has applied to shrinkflation and FTC dark patterns. Worth another look only if
  a specific lawsuit, regulatory action, or high-profile blacklisting-error story breaks.
- **FDA menthol cigarette ban** — confirmed still stale: the rule was withdrawn January 21, 2025, and
  no 2026 movement toward reinstating it was found tonight. Ruled out as a dated hook, consistent with
  this file's standing "no fresh event" bar.

Ideas 1-36 were not rechecked for fresh developments tonight — time went to the breadth-first scan above,
consistent with last night's approach.

## 2026-09-16 — nightly scouting run (WebSearch and WebFetch this session; WebFetch worked cleanly
against aapor.org and developmentcorporate.com, failed to extract readable text from one PDF —
norc.org's fraud-lit-review brief — noted below rather than cited from). Read the README and the full
37-entry log (via header scan plus a close read of idea 37 and the 2026-09-15 rejected-candidates list)
before starting. Searched Louisiana infrastructure/energy, tariffs, AI-augmented qualitative methods,
and non-Louisiana facility-siting opposition as a cross-check against genre-redundancy.

### 38. The AI/synthetic-respondent disclosure gap in market research — practitioner trust as a new
AI-augmented-methods thread, distinct from Britton's own AI-thematic-analysis workflow (moderate-high
confidence — genuinely live industry governance fight with a real, dated professional-body report and
survey this quarter; main caveat is that Study 2's respondents would be marketing/research
practitioners, not ordinary consumers, a real departure from this file's usual pattern)

- **Gap/question:** every AI-disclosure entry already logged in this file (idea 25's NY synthetic-
  performer-in-ads law, idea 14's "AI Booing/AI Washing" mistrust cycle) is about disclosing AI-generated
  content to *end consumers*. This is a different disclosure question, one level upstream: does
  disclosing that a customer-insight finding (a survey result, a focus-group theme, a "voice of the
  customer" summary) was generated in whole or part by AI/synthetic respondents, rather than real human
  respondents, change a marketing decision-maker's or research buyer's trust in that finding and
  willingness to act on it? This sits squarely in Britton's own methodological lane — AI-augmented
  qualitative/quant research — but asks about the market-research industry's adoption of AI-generated
  respondents broadly, not about Britton's specific six-phase AI-thematic-analysis workflow (already the
  subject of ideas 4/18).
- **Why tractable soon:** confirmed directly via WebFetch of the primary source — AAPOR's Task Force on
  Responsible AI Integration in Survey Research released its report, "Responsible AI Integration in
  Survey Research," on **May 8, 2026** (aapor.org), proposing transparency and disclosure standards for
  AI-assisted survey research, explicitly addressing "synthetic responses" (the task force's own term,
  chosen over "synthetic samples" since it isn't a sampling design), with revisions submitted to AAPOR's
  own code pending a membership vote. Separately, User Interviews' "State of Synthetic Users" report
  (primary source userinterviews.com, fielded May 2026, n=150 research professionals plus five
  moderated interviews of senior practitioners, 62% at enterprises with 500+ employees) found a sharp
  adoption/trust gap, confirmed via WebFetch of a secondary write-up citing the report directly: 97% of
  researchers use AI somewhere in their workflow but only 8% regularly use synthetic-respondent-
  generating tools specifically (21% have tried once or twice, 28% actively choose not to), 64% describe
  themselves as "skeptical or outright opposed," 80% worry stakeholders will over-trust AI-generated
  findings, and 63% of organizations have no formal policy governing synthetic-respondent use at all.
  ESOMAR's ICC Code (per multiple 2026 industry sources checked, though not verified against ESOMAR's own
  site directly tonight) has added synthetic-data provisions requiring buyers be told when synthetic data
  was used — meaning this is a live, current governance fight inside the research industry right now, not
  a speculative future one.
- **Saturation check, done directly:** found plenty of practitioner-facing "when to trust synthetic
  data" guidance (an arXiv paper, "Synthetic Data in Marketing Research: How to Evaluate and When to
  Trust"; vendor and consultancy blog posts from Qualtrics, Escalent, Cascade Insights, and others) and
  academic work on *disclosing AI-generated ad content to consumers* (already covered by this file's own
  idea 25/14 lane). No PLS-SEM or experimental study was found measuring whether *disclosure of
  synthetic-respondent sourcing* causally changes a marketing manager's or research buyer's trust in, or
  willingness to act on, a specific finding — industry commentary itself says "a vocabulary for data
  quality barely exists, with no shared definition of what good means" for synthetic respondents, which
  reads as confirmation the empirical gap is real rather than already filled.
- **Honest caveat:** Study 2's respondents would be marketing/research practitioners evaluating a
  finding for a business decision, not ordinary consumers — a genuine departure from the audience in
  every other paper and scouted idea in this file. It is also the entry most methodologically adjacent to
  Britton's own AI-thematic-analysis workflow (ideas 4/18), so Britton may want to weigh whether this
  reads better as a companion methods-trust piece to that thread than as a fully separate empirical paper.
- **Rough method sketch:** Study 1 — AI-assisted thematic analysis of the current industry discourse
  (the AAPOR report, ESOMAR/ICC Code guidance, the User Interviews report, trade-press and vendor
  commentary) to extract the specific drivers of trust and skepticism practitioners cite. Study 2 — a
  vignette experiment presenting marketing/research professionals with a customer-insight finding,
  manipulating disclosure (disclosed synthetic-respondent-sourced vs. non-disclosed vs. traditional
  human-respondent-sourced) and possibly finding-stakes (low- vs. high-stakes business decision),
  mediated by perceived data quality/epistemic trust in the finding, outcome = willingness to act on or
  cite the finding and confidence in the resulting decision.
- **Human-subjects flag:** Study 1 as scoped (public industry reports, trade press, published guidance)
  is public-record content analysis, no IRB concern. Study 2 (a practitioner survey/experiment) is
  primary human-subjects data and would need IRB approval before proceeding — flagging per standing repo
  rule, not proceeding past the idea stage.
- **Target venue:** *International Journal of Market Research* (MRS's own journal, direct fit for a
  practitioner-facing research-methodology question) as lead candidate; *Journal of Marketing Research*
  or *Journal of the Academy of Marketing Science* if reframed with a stronger theoretical contribution.
- Leads: [AAPOR — Task Force on Responsible AI Integration in Survey Research report announcement](https://aapor.org/announcements/task-force-on-responsible-ai-integration-in-survey-research-report/), [AAPOR — full report PDF](https://aapor.org/wp-content/uploads/2026/05/Responsible-AI-Integration-In-Survey-Research.pdf), [User Interviews — State of Synthetic Users report](https://www.userinterviews.com/state-of-synthetic-users-report), [Development Corporate — Synthetic Users in 2026 (secondary write-up citing the User Interviews report directly)](https://developmentcorporate.com/product-management/synthetic-users-in-2026-why-97-of-researchers-use-ai-but-only-8-trust-ai-generated-participants/), [arXiv — Synthetic Data in Marketing Research: How to Evaluate and When to Trust](https://arxiv.org/abs/2609.13995)

Proposal only, per standing rule — nothing built, nothing committed to. This is the one new idea logged
tonight.

Also checked tonight and explicitly set aside, each for a specific reason:
- **Gulf Coast Sequestration's "Project Goose Lake" CCS permit fight** (Calcasieu Parish residents
  opposing a coastal-use permit for CCS testing wells near the Sabine National Wildlife Refuge, active
  as of mid-September 2026 despite Governor Landry's October 2025 sequestration-permit moratorium) —
  real and current, but this is feed material for the already-active `CCS_PAPER`, the same call this
  file has made on every other Louisiana CCS development.
- **Air Products' cancellation of its $4.5B Louisiana Clean Energy Complex** (blue hydrogen + CCS,
  Ascension/Livingston/St. James/St. John the Baptist/Tangipahoa parishes, killed after years of
  Earthworks/Earthjustice-documented community resistance) — a genuinely significant Louisiana
  opposition-success story, but the cancellation itself dates to June/July 2026, not this month, and it
  sits in the same Ascension Parish CCS/industrial-corridor territory this file already treats as
  `CCS_PAPER` feed material (the same call made on Hyundai's steel mill, 2026-08-31, in the same
  corridor). Worth flagging to that project rather than logging as a new scouted idea.
- **Non-Louisiana warehouse/fulfillment-center siting opposition** (Amazon projects contested in Maine,
  Oregon, Connecticut, and New Jersey through 2026) and **semiconductor-fab siting opposition** (Micron
  in Clay, NY; SK Hynix in Indiana; a Musk-backed "Terafab" in Texas) — both real, current, and
  nationwide waves, but both run on the same generic economic-benefit-vs.-local-impact NIMBY shape this
  file has already logged repeatedly (Data Center/CCS/SpaceX/LNG/nuclear/solar/Cancer Alley/Hyundai/idea
  37's BESS entry), have no Louisiana tie found tonight, and no distinctly new psychological mechanism
  was identified to justify treating either as its own entry — the same "ninth entry in the same genre"
  standard idea 37 applied to the England Airpark ICE-facility candidate last night.
- **Canada-targeted Section 338 tariff proclamations** (five proclamations signed Sept 8, 2026, revising
  which goods — certain oils and cheeses added, cement and unwrought refined lead removed — are
  covered) — real and dated, but a narrow trade-technical adjustment without a consumer-marketing angle
  distinct from what ideas 7 (IEEPA-ruling non-reversal), 19 (de minimis), 21 (Made in USA), and 22
  (refund-windfall retention) already cover.
- **General tariff-pass-through-to-consumer-prices coverage** (Minneapolis Fed, St. Louis Fed, and MPR
  News reporting that tariff cost pass-through "has arrived" as of mid-2026, with apparel and electronics
  categories hit hardest and low-income households bearing a proportionally larger burden) — real and
  useful, but this is background/feed material for the already-active `TARIFF_PAPER`, not a new
  standalone mechanism.

Ideas 1-37 were not individually rechecked for fresh developments tonight beyond the CCS/hydrogen
spot-check above — time went to the new-idea search and its saturation/verification work, consistent
with this file's recent practice of prioritizing a well-verified single strong candidate over a shallow
re-scan of the full backlog.

## 2026-09-17 — nightly scouting run (WebSearch and WebFetch this session; WebFetch worked cleanly
against journals.sagepub.com's redirect chain and researchportal.scu.edu.au's S3-hosted PDF, failed
with a 403 on the SAGE article page itself — worked around via WebSearch snippets instead of citing
unread full text). Read the README and the full 38-entry log (via header/section scan plus a close read
of ideas 37-38 and the 2026-09-16 rejected-candidates list) before starting. Searched Louisiana energy/
infrastructure, tariffs-and-consumer-behavior, AI-augmented qualitative methods, and several speculative
adjacent categories (BNPL, GLP-1 marketing, dupe culture, retail media/surveillance pricing, PBM reform,
crypto-mining siting) as a breadth-first cross-check before committing search time to the one candidate
that survived scrutiny.

### 39. Tariff-burden-sharing asymmetry — CEO pay "neutralized" against tariff costs while consumers
absorb the price increases, as a distributive-fairness/corporate-hypocrisy mechanism (high confidence —
real, dated, current 2026 proxy-season controversy; confirmed via direct saturation check that no
existing study tests this specific mechanism)

- **Gap/question:** 2026's proxy season surfaced a live, well-documented asymmetry: multiple large
  companies that raised consumer prices citing tariffs also had their compensation committees exercise
  discretion to *exclude* tariff costs from the metrics used to calculate executive bonuses — i.e.,
  tariffs count as an uncontrollable cost consumers must absorb, but not one executives' pay should be
  penalized for. RTX's CEO received an 85% bonus increase (to $27.7M total 2025 compensation); Ross
  Stores' and Gap's CEOs received $17.4M and $17.2M respectively; MGP Ingredients disclosed adjusting
  operating income, EBITDA, and EPS metrics for tariff impact. Per Pearl Meyer's count, roughly 10% of
  S&P 500 companies disclosed some tariff-related incentive-plan adjustment in their 2026 proxies, and
  RTX, Gap, and Ross Stores were called out by name for disclosing *that* they adjusted without
  disclosing *what it was worth in dollars*. The open question: does awareness of this specific
  asymmetry (consumer absorbs tariff cost via price increase; executive pay shielded from the same cost
  via compensation-committee discretion) change consumer perceptions of distributive fairness/corporate
  hypocrisy, and does that in turn affect brand trust, purchase intention, or support for say-on-pay-
  style regulatory intervention — beyond what the existing "CEO pay ratio hurts brand trust" literature
  (e.g., the Journal of Business Ethics' "When CEO Pay Becomes a Brand Problem," 2023) already covers,
  since that literature is about pay *level*, not this specific *cost-shielding-during-a-blamed-external-
  shock* mechanism.
- **Why tractable soon:** this is not a single-day event but a live, ongoing 2026 controversy with a
  concrete evidence trail: Fortune's April 29, 2026 investigative piece ("Boards 'neutralized' impact of
  tariffs when calculating CEO pay. Some won't say what it was worth") broke the RTX/Gap/Ross Stores
  disclosures; Harvard Law School's Forum on Corporate Governance published follow-up analyses on May 27,
  2026 ("Companies Disclose Executive Pay Impacts of Trump Tariffs") and June 18, 2026 ("Tariff
  Disclosures and Executive Compensation"); shareholder-advocacy and governance-trade coverage (ISS-
  Corporate, ~NACD/Boardmember, WTW) continued through Q3 2026 describing heightened say-on-pay scrutiny
  of exactly this practice. The underlying material (proxy-statement language, media coverage, say-on-pay
  vote results) is public record and available now — no future event needs to happen for a Study 1 corpus
  to be built.
- **Saturation check, done directly:** confirmed a Columbia Business School study exists on tariff
  *price-presentation* format (itemized vs. bundled at point of sale) and its effect on consumer fairness
  perceptions/blame attribution toward firms and government — a related but structurally distinct
  mechanism (about how a price is shown, not about a paired disclosure of who bears the cost internally
  vs. externally). The Journal of Business Ethics CEO-pay-brand-trust literature is about pay *level*
  generally, not a specific externally-imposed-cost-shielding disclosure. No PLS-SEM or experimental study
  was found testing whether disclosure/awareness of this tariff-cost-shielding asymmetry specifically
  drives perceived corporate hypocrisy and its downstream consumer effects — this reads as a genuine,
  not just assumed, gap.
- **Rough method sketch:** Study 1 (AI-assisted thematic analysis, directly reusable machinery from
  TARIFF_PAPER) — a naturally paired corpus of the *same* companies' internal-facing language (proxy-
  statement compensation-committee rationale, e.g. RTX/Gap/Ross Stores/MGP Ingredients framing tariffs as
  "externally imposed, unpredictable, and unrelated to operational execution") against their external-
  facing consumer language (earnings-call and press language justifying price increases to the same
  tariffs) — coding for framing symmetry/asymmetry in how the same cost is described to two audiences.
  Study 2 (PLS-SEM survey/vignette experiment): antecedent = disclosed tariff-burden-sharing asymmetry
  (vignette manipulation: disclosed vs. not, or measured awareness); mediator = perceived distributive
  (in)justice / corporate hypocrisy attribution; outcome = brand trust, purchase/boycott intention,
  support for say-on-pay-style regulatory intervention; plausible moderator = respondent's own exposure
  to tariff-driven price increases (financial strain) or political ideology.
- **Honest caveat:** this sits close enough to this file's existing tariff-and-corporate-fairness cluster
  (idea 21's Made-in-USA claim-specificity framing, idea 22's tariff-refund-windfall-retention framing)
  that Britton should weigh whether a third entry in this cluster is additive or crowds the same territory
  — the differentiator here is that the "wronged party" comparison is internal-vs-external cost-bearing
  (consumer vs. executive), not a claims-credibility or refund-distribution question, but the three would
  need to be pitched as clearly distinct contributions if more than one is pursued.
- **Target venue:** *Journal of Public Policy & Marketing* (distributive-fairness/regulatory framing, in
  line with several of Britton's other JPP&M-track entries in this file) as lead candidate; *Journal of
  Business Ethics* as a strong alternate given its existing CEO-pay-and-brand-trust precedent to extend.
- **Sources:** [Fortune, Apr 29 2026 — Boards "neutralized" impact of tariffs when calculating CEO pay](https://fortune.com/2026/04/29/ceo-pay-tariff-adjustment-rtx-ross-gap/), [Yahoo Finance/Fortune — Some CEOs are receiving millions in bonuses after tariff costs were "neutralized" — consumers get nothing](https://finance.yahoo.com/economy/policy/articles/ceos-receiving-millions-bonuses-tariff-094500029.html), [Harvard Law Forum on Corporate Governance, May 27 2026 — Companies Disclose Executive Pay Impacts of Trump Tariffs](https://corpgov.law.harvard.edu/2026/05/27/companies-disclose-executive-pay-impacts-of-trump-tariffs/), [Harvard Law Forum on Corporate Governance, Jun 18 2026 — Tariff Disclosures and Executive Compensation](https://corpgov.law.harvard.edu/2026/06/18/tariff-disclosures-and-executive-compensation/), [Equilar — Companies Disclose Executive Pay Impacts of Trump Tariffs](https://www.equilar.com/blogs/628-tariff-disclosures.html), [ISS-Corporate — Proxy Season 2026: CEO Compensation](https://www.iss-corporate.com/resources/blog/proxy-season-2026-ceo-compensation/), [Columbia Business School — How Tariff Price Presentation Affects Consumer Responses, Fairness Perceptions, and Attitudes toward Firms and Government](https://business.columbia.edu/faculty/awards/how-tariff-price-presentation-affects-consumer-responses-fairness-perceptions-and), [Journal of Business Ethics — When CEO Pay Becomes a Brand Problem (2023)](https://link.springer.com/article/10.1007/s10551-023-05394-0)

Proposal only, per standing rule — nothing built, nothing committed to. This is the one new idea logged
tonight.

### Not a new idea, but a flag worth Britton seeing directly: idea 38's recommended target venue (IJMR)
is more crowded than last night's write-up could have known. A direct search tonight surfaced that the
*International Journal of Market Research* ran (or is running) a cluster of 2026 papers on exactly the
"generative AI + qualitative/thematic-analysis methodology" territory that ideas 4/18 (Britton's own
AI-thematic-analysis-workflow methods paper) and idea 38 both sit in: Jayawardene & Ewing (2026),
"Generative AI-Augmented Thematic Analysis" (IJMR, 68(2), 162-193) — a validated three-phase GAATA
workflow (prompt design, code generation/validation, theme generation/validation) reporting Cohen's
Kappa = 0.94 human-AI code alignment; Ganassali (2026), "Shift or Shimmer? The Promises of Generative AI
for Automated Content Analysis in Marketing," same journal; and Sung, Pitardi, Paas & Cartwright (2026),
"Market Research in the Age of Generative AI: Opportunities and Challenges," also IJMR — reading together
like a themed cluster or special issue on this exact topic. This doesn't kill ideas 4/18/38 outright —
Britton's own papers are domain-specific applications (tariff messaging, data-center opposition, etc.)
answering substantive consumer/marketing questions, not pure methodology-contribution papers competing
head-to-head with GAATA — but it does mean a *general-purpose* "here is our AI-assisted-TA methodology"
contribution paper aimed at IJMR specifically would need to be pitched hard against at least three 2026
papers already occupying that exact ground, which idea 38's write-up last night did not know about.
Worth Britton's eyes before committing further effort to that specific framing/venue combination. Not
logged as its own idea number since it isn't a new paper opportunity — it's competitive-landscape
information about existing ones.

Also checked tonight and explicitly set aside, each for a specific reason:
- **"Dupe culture" and tariff-driven imitation-goods consumption** (Lululemon v. Costco filed June 2026,
  Sol de Janeiro v. MCoBeauty, Morning Consult's 2026 Gen Z dupe-shopping data, tariff coverage explicitly
  linking 2025-2026 tariffs to Chinese manufacturers marketing dupes directly to price-conscious U.S.
  shoppers) — a real and current consumer-behavior story with a genuine tariff tie-in, but a direct
  saturation check found the academic space filling in fast: at least four 2025-2026 papers already treat
  dupe-brand attitudes, perceived value, and consumer ethical perceptions directly (Benhissi & Sánchez
  Romero 2026; Zafran & Irfan 2025; a 2026 Fashion and Textiles paper on "legally copied products"; a 2025
  Journal of Management Studies and Development paper on Gen Z ethical perceptions of duped products).
  Also sits close enough to this file's own idea 2a (tariff-attributed framing accelerating brand-
  switching) to need hard differentiation even before the saturation problem. Set aside on both grounds.
- **Louisiana crawfish-tariff natural experiment** (Sen. Cassidy's Home Market Restoration Act of 2026,
  targeting Chinese crawfish specifically with a stepped duty up to 402.5% ad valorem after a quota is
  hit; import-dumping having driven prices from $5.53/lb to $2.56/lb) — real, current, and Louisiana-
  specific, but it is the same senator, the same bundled bill (shrimp/crawfish/catfish together), and the
  same underlying "Certified Louisiana Seafood" provenance-label mechanism this file's idea 9 already
  built its entire design around for shrimp — this reads as refresh/extension material for idea 9 (a
  second commodity for the same natural experiment), not a distinct new idea, consistent with idea 9's
  own note (line ~603) flagging this exact risk in advance.
- **Retail-media-network/electronic-shelf-label privacy backlash** (Kroger's facial-recognition-adjacent
  surveillance-pricing scrutiny, Walmart's ESL rollout and shopper-data patents, a 12-state legislative
  push plus a federal "Stop Price Gouging in Grocery Stores Act of 2026") — real and current, but this
  is literally idea 11's own subject matter (surveillance/algorithmic pricing) in its latest chapter, the
  same call this file has made on every other Kroger/dynamic-pricing development since idea 11 was first
  logged 2026-08-24.
- **BNPL and GLP-1 direct-to-consumer marketing** — rechecked briefly; both were already explicitly ruled
  out in this file (2026-08-25 for BNPL: weak Louisiana/tariff/AI tie-in and an already-saturated fintech-
  disclosure literature; 2026-08-27 for GLP-1 telehealth marketing: a heavily-trodden decades-deep DTC-
  pharma-advertising literature). Nothing found tonight changes either conclusion.
- **Pharmacy benefit manager (PBM) reform and rural pharmacy closures** (the federal PBM Reform Act
  signed into law Feb 3, 2026; Louisiana's own PBM-affiliated-drugstore restriction bill stalling in the
  legislature; a $45M Louisiana Caremark/PBM settlement) — real and dated, but this is healthcare-supply-
  chain policy rather than a consumer-facing marketing mechanism, a weak fit for Britton's established
  lane, and Louisiana's own reform effort specifically stalled rather than advancing. Set aside on fit
  grounds without a deep saturation check.
- **Louisiana cryptocurrency/Bitcoin-mining facility siting opposition** — a real national genre (Texas
  nuisance lawsuits over mining-facility noise, Fort Worth considering a ban) with an obvious structural
  parallel to Britton's data-center/CCS/SpaceX/BESS opposition papers, but no confirmed Louisiana
  opposition case was found tonight (only a single Louisiana crypto-mining facility mention, with no
  opposition angle), and without a Louisiana tie this would be a ninth entry in the same generic
  NIMBY-siting genre this file has repeatedly flagged as saturated (most recently for idea 37's BESS
  entry and last night's warehouse/semiconductor-siting rule-out).

Ideas 1-38 were not individually rechecked for fresh developments tonight beyond the flag noted above —
time went to the new-idea search, its saturation/verification work, and the six rule-out checks above,
consistent with this file's recent practice.

## 2026-09-18 — nightly scouting run (WebSearch and WebFetch this session; WebFetch worked cleanly
against govtech.com but returned a 403 on sbcamericas.com, worked around via casino.org and WebSearch
snippets for that source instead of citing unread full text). Per this pass's scope, only this file
itself was read before starting (full header/section scan via grep across all 39 entries, plus a close
read of ideas 37-39 and the 2026-09-16/09-17 rejected-candidates lists) — not re-litigating idea 38's
now-flagged IJMR crowding or idea 37's standalone-vs-fold-in BESS question, per tonight's brief. Searched
AI-augmented regulatory/civic processes, gambling/betting policy, and Louisiana energy/infrastructure as
a cross-check against genre-redundancy before committing search time to the two candidates below.

### 40. AI-generated ("astroturfed") public comments as a threat to siting-decision legitimacy — a new
antecedent for the legitimacy/procedural-justice mediator chain already used by `DATA_CENTER_LEGITIMACY_
PAPER` and `CCS_PAPER`, not a restatement of either (high confidence — real, dated, multi-jurisdiction
2026 incidents with a confirmed regulatory-vote outcome; main caveat is no Louisiana-specific instance
was confirmed tonight, so the hook is national precedent transferable to Britton's own live dockets
rather than a Louisiana case in hand)

- **Gap/question:** `CCS_PAPER`'s own coded mediators (confirmed by this file's idea 37 entry via direct
  read of its Conceptual Model draft) are procedural justice (Tyler), institutional trust (Terwel et al.
  2009), and perceived legitimacy (Gehman et al. 2017) — all of which assume the public-comment/
  participation record being evaluated is genuine. 2026 has produced real, documented cases of that
  assumption breaking: AI tools can now generate thousands of individually-worded, plausible-sounding
  public comments attributed to real or fabricated residents, at a volume and sophistication classic
  astroturfing (form letters, bot networks) never reached. The open question: does *disclosure/awareness*
  that a siting-decision's public-comment record was substantially AI-astroturfed change a community
  member's perceived legitimacy of the resulting regulatory decision and downstream trust in the
  regulator/developer — as a mechanism distinct from classic procedural justice (which asks whether fair
  *procedures* were followed) because it instead asks whether the *input itself* was authentic. Call the
  new antecedent "process-integrity threat" — plausibly a stronger legitimacy-eroding shock than a
  procedural-justice violation alone, and plausibly moderated by whether the astroturfed outcome favored
  or opposed the respondent's own prior position (a motivated-reasoning test: does "my side won because of
  fake comments" get excused while "the other side won because of fake comments" gets condemned).
- **Why tractable soon:** confirmed via direct WebFetch of govtech.com (Feb 24, 2026) — the South Coast
  Air Quality Management District (SCAQMD, Southern California) voted 7-5 in June 2025 to reject proposed
  Rules 1111/1121 (fees on gas-powered furnaces/water heaters meant to cut NOx emissions across the
  region's ~10 million units), and public records later revealed (reported by the LA Times, per SCAQMD
  staff confirmation) that more than 20,000 of the opposition comments were generated by CiviClick, a
  Washington D.C.-based "AI-powered grassroots advocacy platform," with some named commenters reportedly
  unaware their names had been used. California lawmakers subsequently urged the state Attorney General to
  investigate (Sierra Club press release, March 2026). A separate, less-verified claim (via a secondary
  citation inside an arXiv trust-in-AI-disclosure paper, not independently confirmed tonight) alleges a
  similar AI-fabricated-comment pattern at the Bay Area Air Quality Management District — flagging as an
  unconfirmed lead, not a second confirmed case. This is squarely inside Britton's own corpus-source
  category (regulatory-agency public-comment dockets on environmental/infrastructure rules), and the
  mechanism is directly portable to Louisiana: the LPSC's own active data-center dockets (confirmed via
  WebSearch tonight — Docket X-37921, a large-load-guideline repository docket that took public comments
  through June 19, 2026, alongside the Meta Hyperion dockets U-37425/U-37882) are exactly the kind of
  record `DATA_CENTER_PAPER`/`DATA_CENTER_LEGITIMACY_PAPER` already treat as corpus, and exactly the kind
  of record this mechanism threatens — though no astroturfing has been alleged in any Louisiana docket as
  of tonight's search, an honest limit distinguishing this from an in-hand Louisiana case.
- **Saturation check, done directly:** pre-genAI astroturfing-and-trust research exists and is relevant
  background — "The Consequences of Astroturf Lobbying for Trust and Authenticity" (an experimental
  study, ResearchGate) and Walker & Le's "Poisoning the Well: How Astroturfing Harms Trust in Advocacy
  Organizations" (2023, *Nonprofit and Voluntary Sector Quarterly*) both confirm classic astroturfing
  erodes trust generically — but neither is AI-specific, neither is set in a local-infrastructure-siting-
  legitimacy context, and neither uses a mediated antecedent-mediator-outcome PLS-SEM design. The
  government-oversight/legal literature on regulatory comment-process integrity (ACUS's 2021 "Mass,
  Computer-Generated, and Fraudulent Comments" report) predates generative AI and is a legal/administrative
  analysis, not a consumer/citizen-psychology study. No PLS-SEM or experimental study was found testing
  whether *awareness of AI-astroturfed comments specifically* changes perceived legitimacy of a siting
  decision or downstream trust/opposition — this reads as a genuine, not just assumed, gap, and one that
  sits closer to Britton's own theoretical toolkit (Gehman-style legitimacy) than the general astroturfing
  literature does.
- **Honest caveat/overlap flag:** this sits close enough to `DATA_CENTER_LEGITIMACY_PAPER`'s own
  conceptual lane (legitimacy as central construct) and `CCS_PAPER`'s coded mediators that Britton should
  weigh whether this is best pursued as an extension/robustness-check antecedent within one of those
  already-active projects (does process-integrity threat predict incremental variance in legitimacy
  beyond procedural justice and institutional trust alone) rather than a fully separate paper — the same
  choice this file has flagged for ideas 28/12/34 relative to their nearest active projects. There is also
  a methodological angle worth flagging to whoever next works `DATA_CENTER_PAPER`/`CCS_PAPER` directly: if
  any of Britton's own Study 1 comment corpora were drawn from a docket later found to contain AI-
  astroturfed submissions, that is a corpus-integrity question for those projects, separate from whether
  this becomes its own paper.
- **Rough method sketch:** fits the antecedent→mediator→outcome template. Antecedent: disclosed/perceived
  AI-astroturfing of a siting decision's public-comment record (vignette manipulation modeled on the
  SCAQMD/CiviClick case, or measured awareness of a real local instance once/if one surfaces in a
  Louisiana docket). Mediator: perceived legitimacy of the resulting decision (Gehman et al.) and/or
  perceived authenticity of public participation, tested against procedural justice and institutional
  trust as comparison mediators to establish incremental contribution. Outcome: trust in the
  regulator/developer, support for the siting decision or its reversal, support for comment-authentication
  requirements (a live, named policy ask in the AI-astroturfing coverage). Plausible moderator: whether the
  astroturfed outcome aligned with the respondent's own prior position (motivated-reasoning test) or
  general institutional trust/political ideology.
- **Human-subjects flag:** Study 1 as scoped (public-record docket comments, news coverage, agency
  investigation records) is public-record content analysis, no IRB concern. Any Study 2 vignette-survey
  work measuring real respondents' legitimacy/trust judgments is primary human-subjects data and would
  need IRB approval before proceeding — flagging per standing repo rule, not proceeding past the idea
  stage.
- **Target venue:** *Journal of Public Policy & Marketing* (matches `DATA_CENTER_PAPER`/`DATA_CENTER_
  LEGITIMACY_PAPER`/`CCS_PAPER`'s own lane) as lead candidate; *Public Administration Review* as a strong
  alternate given the core question is about the integrity of a public-participation process rather than a
  brand/marketing relationship specifically.
- Leads: [GovTech — AI-Generated Comments Swayed California Air Decision (direct fetch)](https://www.govtech.com/artificial-intelligence/ai-generated-comments-swayed-california-air-decision), [Phys.org — Southern California air board rejected pollution rules after AI-generated flood of comments](https://phys.org/news/2026-02-southern-california-air-board-pollution.html), [Governing — AI-Generated Public Feedback Raises New Questions for Lawmakers](https://www.governing.com/artificial-intelligence/ai-generated-public-feedback-raises-new-questions-for-lawmakers), [Sierra Club — California lawmakers urge Attorney General to investigate AI astroturf campaign targeting clean air rules](https://www.sierraclub.org/press-releases/2026/03/california-lawmakers-urge-attorney-general-investigate-ai-astroturf-campaign), [TechCrunch, Sept 10 2026 — AI agents are flooding public services with new requests (broader "agentic flooding" context)](https://techcrunch.com/2026/09/10/ai-agents-are-flooding-public-services-with-new-requests/), [ACUS — Mass, Computer-Generated, and Fraudulent Comments (2021 draft report, pre-genAI background)](https://www.acus.gov/sites/default/files/documents/Mass,%20Computer-Generated,%20and%20Fraudulent%20Comments%20(Draft%20Report%204.2.21).pdf), [ResearchGate — The Consequences of Astroturf Lobbying for Trust and Authenticity](https://www.researchgate.net/publication/318731879_The_Consequences_of_Astroturf_Lobbying_for_Trust_and_Authenticity_Findings_and_Implications_from_an_Experiment), [SAGE — Poisoning the Well: How Astroturfing Harms Trust in Advocacy Organizations](https://journals.sagepub.com/doi/full/10.1177/23294965221123808)

Proposal only, per standing rule — nothing built, nothing committed to.

### 41. The gambling-loss "phantom income" tax cap (90% deduction limit, OBBBA) as a regulated-market
trust-erosion/channeling mechanism — distinct from `GAMBLING_SOCIAL_COST_PAPER`'s macro fiscal-dependence
design and from ideas 15/34's platform-level mechanisms (high confidence — real, dated, live congressional
fight with a committee vote literally yesterday; needs an explicit crowding caveat since this is the third
gambling-adjacent entry in this file)

- **Gap/question:** since the 2025 One Big Beautiful Bill Act (signed July 4, 2025), gambling losses have
  been deductible only up to 90% of losses against winnings starting tax year 2026 — meaning a bettor who
  wins $100,000 and loses $100,000 across a year still owes federal tax on $10,000 of "phantom income"
  they never actually kept, a framing the industry and Nevada's congressional delegation have used
  specifically to argue the policy is *perceived as unfair* in a way ordinary tax complexity isn't. The
  open marketing question, distinct from ideas 15 (regulatory-classification loophole letting prediction
  markets dodge gambling ad rules) and 34 (platform-level algorithmic targeting of vulnerable bettors):
  does perceived unfairness of this specific tax-policy asymmetry (taxed on money never kept) erode trust
  in the *regulated/legal* betting system itself — as opposed to trust in any individual sportsbook — and
  does that trust erosion predict a stated willingness to shift action to offshore/unregulated books
  (which don't report winnings and offer no consumer protections), the exact "channeling" failure mode
  legal sports-betting regulation was designed to prevent in the first place.
- **Why tractable soon:** confirmed via direct WebFetch (casino.org) and WebSearch corroboration
  (Las Vegas Sun, Covers.com, Paulick Report, Yogonet, all Sept 16-17, 2026) — the House Ways and Means
  Committee voted 38-5 on September 16, 2026 to advance H.R. 10357 (the Digital Asset Tax Certainty Act,
  which absorbed the bipartisan FULL HOUSE Act's language, Rep. Steven Horsford D-NV and Rep. Max Miller
  R-OH, introduced January 2026) to restore the full 100% deduction, with a companion Senate-side FAIR BET
  Act pushed by Sen. Catherine Cortez Masto and Rep. Dina Titus. Lawmakers are racing to act before the
  90% cap "locks in" for the 2026 tax year when returns are filed starting January 1, 2027; the repeal is
  projected to cost roughly $2B in federal revenue over 2027-2036. Nevada's delegation and gaming-state
  representatives explicitly warned in committee that the cap "would have devastating consequences on the
  legal gaming market and push some to offshore gambling," naming the channeling risk directly as their
  argument, not something this idea is inferring. This is a live, resolving-in-real-time policy fight (full
  House and Senate votes still pending as of tonight), not a retrospective one.
- **Saturation check, done directly:** found real, relevant-but-distinct literature. Macro/economic
  channeling-and-taxation research exists (a Harm Reduction Journal paper on channelling and taxation in
  European online gambling markets; a PwC study linking higher gambling taxes to black-market expansion)
  but this is market-level econometric work, not individual-level psychological-mediator survey research.
  Tax-fairness-perception-and-compliance PLS-SEM literature exists in general tax contexts (not gambling-
  specific). A 2018 "Fair and easy" paper (*International Gambling Studies*) studies perceived fairness of
  slot-machine game mechanics and gambling intention — a different fairness target (game-outcome fairness,
  not tax-policy fairness) entirely. No PLS-SEM or experimental study was found testing whether perceived
  unfairness of *this specific tax-policy asymmetry* predicts trust in the regulated market or stated
  offshore-switching intention — this reads as a genuine gap, not an already-answered question.
- **Honest crowding caveat:** this is the third gambling-adjacent entry logged in this file (after idea 15's
  prediction-market classification loophole and idea 34's algorithmic-targeting trust mechanism), and idea
  34 already carries its own honest overlap flag against `GAMBLING_SOCIAL_COST_PAPER`'s planned Study 2.
  Britton should weigh whether a fourth gambling angle overall is additive to that project or whether this
  reads better as a policy-environment moderator folded into `GAMBLING_SOCIAL_COST_PAPER`'s existing macro
  fiscal-dependence design (state-level tax/regulatory-stringency variation already appears to be part of
  that project's Study 1) rather than a standalone paper. The differentiator, if pursued separately: this
  mechanism is about trust in the *regulatory system itself* (federal tax treatment) driving a channeling
  outcome, not about platform behavior or ad-classification loopholes, which is a genuinely distinct
  "wronged party" and causal story from ideas 15 and 34.
- **Rough method sketch:** antecedent = disclosed/described "phantom income" tax framing (vignette:
  bettor breaks even but owes tax on 10% of gross losses, modeled directly on the real $100k/$100k example
  used throughout press coverage) vs. a control condition describing ordinary tax filing. Mediator =
  perceived fairness/betrayal by the regulated system (distinct from trust in any specific operator).
  Outcome = stated willingness to consider offshore/unregulated betting, support for repeal (FULL HOUSE/
  FAIR BET Act-style), continued legal-market play intention. Plausible moderator: bettor volume/frequency
  (does the effect scale with how exposed a respondent actually is to the tax change) or prior awareness of
  the policy.
- **Human-subjects flag:** Study 1 as scoped (legislative text, committee testimony, press coverage) is
  public-record content analysis, no IRB concern. Any Study 2 survey/vignette work measuring real bettors'
  fairness/trust/switching judgments is primary human-subjects data and would need IRB approval before
  proceeding — flagging per standing repo rule, not proceeding past the idea stage.
- **Target venue:** *Journal of Public Policy & Marketing* (matches `GAMBLING_SOCIAL_COST_PAPER`'s own
  target) as lead candidate; *Journal of Consumer Affairs* or *Journal of Gambling Studies* as alternates.
- Leads: [Casino.org — Is Restoring the Deduction for Gambling Losses That Big of a Deal? Here's What the IRS Says (direct fetch)](https://www.casino.org/news/is-restoring-deduction-gambling-losses-that-big-of-deal/), [Las Vegas Sun — House Ways and Means Committee advances bill to restore full gambling loss tax deductions](https://lasvegassun.com/news/2026/sep/17/house-ways-and-means-committee-advances-bill-to-re/), [Covers.com — House Vote Advances Repeal of 90% Gambling Loss Deduction Limit](https://www.covers.com/industry/house-committee-advances-repeal-of-90-percent-gambling-loss-deduction-limit-sept-16-2026), [Casino.org — Odds Improve That Federal Tax Deduction for Gambling Losses Will Be Restored to 100%](https://www.casino.org/news/odds-improve-tax-deduction-gambling-losses-will-be-restored/), [Forbes, Jan 13 2026 — Gambling Tax Alert: New Law Cuts Loss Deductions, Bettors Face Big Hit](https://www.forbes.com/sites/nathangoldman/2026/01/13/gambling-tax-alert-new-law-cuts-loss-deductions-bettors-face-big-hit/), [Springer/Harm Reduction Journal — Channelling and taxation in European online gambling markets](https://link.springer.com/article/10.1186/s12954-024-01145-0), [iGamingToday — PwC Study Reveals Link Between Increased Gambling Taxes and Black Market Expansion](https://www.igamingtoday.com/pwc-study-reveals-link-between-increased-gambling-taxes-and-black-market-expansion/)

Proposal only, per standing rule — nothing built, nothing committed to.

Also checked tonight and explicitly set aside, each for a specific reason:
- **CF Industries/JERA/Mitsui's $4B ammonia plant (Ascension Parish, LA)** — real and current (a
  "recently reached key financial milestone" story, per WebSearch tonight), sited less than 8 miles from
  Air Products' now-cancelled blue-hydrogen project in the same industrial corridor, but no opposition
  angle was found tonight (positive financing-milestone coverage only) — nothing to write up as a siting-
  opposition entry yet, and this genre is already heavily saturated per this file's repeated prior
  rule-outs (most recently idea 37's BESS entry and the 2026-09-16/09-17 warehouse/semiconductor/crypto-
  mining rule-outs). Worth another look only if resident opposition actually surfaces.
- **A possible Bay Area Air Quality Management District AI-fabricated-comment case**, referenced only as
  a secondary citation inside an unrelated arXiv paper tonight, not independently confirmed via a primary
  or news source — folded into idea 40 above as an explicitly unconfirmed lead rather than logged as its
  own corroborating case.

Ideas 1-39 were not individually rechecked for fresh developments tonight beyond the crowding/overlap
flags noted above — time went to the two new-idea searches, their saturation/verification work, and the
CF Industries/Bay Area rule-out checks, consistent with this file's recent practice of prioritizing
well-verified new candidates over a shallow re-scan of the full backlog.

## 2026-09-19 — nightly scouting run (WebSearch and WebFetch this session; WebFetch worked cleanly
against wdbj7.com and blog.ucs.org, returned 403 on openai.com's own blog post so that source is cited
via WebSearch snippets/syndicated coverage rather than a direct fetch). Read the README and the full
41-entry log (header/section scan across all entries plus a close read of ideas 1a, 40, and 41 and the
2026-09-17/09-18 rejected-candidates lists) before starting. Searched consumer/AI-marketing trust,
tariffs, Louisiana energy/regulatory dockets, and AI-augmented-qualitative-methods/market-research
developments as a breadth-first cross-check before committing search time to the one new candidate below.

### 42. OpenAI's in-answer ChatGPT ads as a new "conversational native advertising" disclosure test —
distinct from ideas 10/25/31/38's AI-ad-trust angles and from the existing chatbot-trust and native-
advertising-disclosure literatures separately (moderate-high confidence — real, dated, an actively
expanding 2026 rollout with industry data already in hand; the main open risk is that this could be
argued as "just" a native-advertising-disclosure replication, so the write-up below leans hard on the
specific mechanism that literature doesn't cover)

- **Gap/question:** OpenAI has been testing paid, sponsored messages inside ChatGPT's own conversational
  answers since early 2026, expanding through a wave of Sept 16, 2026 coverage ("Ads have arrived:
  ChatGPT," syndicated across Gray Media stations). Ads are appended below the organic answer and
  labeled "Sponsored," targeted by conversational context/intent rather than keywords, and — per OpenAI's
  own framing — designed not to "become part of the answer." The open marketing question: does a
  disclosed sponsored message attached to an answer a user just asked a trusted, seemingly-neutral AI
  assistant for activate persuasion knowledge and erode trust *in the answer itself*, not just in the ad,
  in a way that's mechanistically distinct from (a) classic native-advertising disclosure in editorial
  media (a news article vs. its sponsored-content neighbor are recognizably different genres/authors) and
  (b) existing shopping-chatbot-trust literature (which studies dedicated commerce bots users already know
  are selling something, not a general-purpose "answer engine" a user queries the way they'd query a
  neutral reference source). Call the candidate mediator "epistemic-authority contamination" — the
  suspicion that if the assistant profits from an adjacent answer, the *whole* conversation's neutrality is
  suspect, not just the labeled ad unit — and test it against classic persuasion-knowledge activation as a
  comparison mediator to see if it's actually a distinct construct or just a relabeling.
- **Why tractable soon:** confirmed via WebFetch of a Gray Media syndicated piece (wdbj7.com, Sept 16,
  2026) and WebSearch corroboration across at least seven other Gray-affiliate sites republishing the same
  wire piece the same day, plus OpenAI's own "Testing ads in ChatGPT" post (found via WebSearch, blocked by
  a 403 on direct fetch tonight — cited as a company primary source, not independently read in full) and a
  follow-up OpenAI post dated March 26, 2026 reporting its own pilot metrics. Industry survey data is
  already circulating to test against: a Zappi survey (May 2026, n=1,000 US adults) found 82% consider
  AI-assistant advertising at least as trustworthy as Google Search ads, but 33% worried answers would
  become "biased toward advertisers," 28% worried ads would be hard to distinguish from real answers, and
  27% worried about commercial influence over recommendations — i.e., the industry's own data already shows
  a live, measurable split between stated trust and specific mechanism-level worry, which is exactly the
  kind of gap a mediated antecedent-mediator-outcome design is built to explain. OpenAI's rollout is
  presently limited to logged-in free/Go-tier users and is explicitly described as expanding, so the
  corpus/stimulus material (real ad placements, real disclosure language) is available now and will keep
  growing rather than being a one-off event to miss.
- **Saturation check, done directly:** two adjacent literatures exist and are real, but neither covers this
  specific mechanism. Native-advertising-disclosure research (Wojdynski & Evans on disclosure position/
  language and native-ad recognition; Boerman, Van Reijmersdal & Neijens 2012 and Boerman, Willemsen & Van
  der Aa 2017 on sponsorship-disclosure-driven persuasion-knowledge activation; Amazeen & Wojdynski 2020 on
  disclosure format across legacy/online publishers) is built entirely around editorial media (news
  articles, social posts) where the "host" content and the reader's relationship to it is fundamentally
  different from a conversational AI assistant answering a direct question. Chatbot-trust PLS-SEM
  literature (anthropomorphism, avatar choice, uncanny-valley effects, chatbot initial trust →  purchase/
  continuance intention) is real and substantial but is built around dedicated shopping/customer-service
  bots the user already knows are commercially motivated, not a general-purpose answer engine whose core
  value proposition is neutral information retrieval. A 2025 Journal of Interactive Advertising study on
  AI-generation disclosures ("Disclaimer! This Content Is AI-Generated") tests trust effects of disclosing
  that an *ad itself* was AI-generated — a different disclosure object than disclosing that a *sponsor paid
  to appear next to* an AI's own answer. No PLS-SEM or experimental study was found testing perceived
  answer-neutrality/epistemic-authority erosion from disclosed advertising embedded in a general-purpose
  conversational AI assistant's own responses — this reads as a genuine, not merely assumed, gap, though
  Britton should expect this space to fill in fast given how much industry attention it's drawing right now.
- **Honest caveat:** this sits adjacent to ideas 10 (AI-answer brand exclusion/GEO), 25 (NY synthetic-
  performer ad disclosure), 31 (Meta Ray-Ban), and 38 (AI/synthetic-respondent disclosure gap in market
  research) in the sense that all five are "AI + disclosure + marketing trust" — but each targets a
  different object of disclosure (exclusion from answers; synthetic actors in ads; covert recording;
  synthetic survey respondents; here, sponsored placement inside an answer itself) and Britton should treat
  this as one candidate in a crowded-but-differentiated cluster, not assume it's automatically distinct
  enough on its own to clear a reviewer without an explicit differentiation paragraph, same caveat this
  file has given other entries in this cluster.
- **Rough method sketch:** fits the antecedent→mediator→outcome template. Antecedent: disclosed sponsored
  placement within a ChatGPT-style answer (vignette manipulating presence/prominence of the "Sponsored"
  label within an otherwise-identical AI answer, modeled directly on OpenAI's real placement) vs. an
  identical answer with no ad. Mediator: epistemic-authority contamination / perceived answer-neutrality
  (candidate new construct) tested against classic persuasion-knowledge activation and general AI trust as
  comparison mediators to establish incremental/distinct contribution. Outcome: trust in the specific
  answer, trust in the platform generally, switching intention to a rival AI assistant (directly named as a
  real risk by an e-marketer analyst quoted in coverage), and purchase intention toward the sponsor.
  Plausible moderator: query type (informational/reference query vs. shopping-intent query — does the same
  ad placement read as more or less legitimate depending on what the user was actually asking) or prior
  AI-literacy/frequency of AI-assistant use.
- **Human-subjects flag:** Study 1 as scoped (OpenAI's own disclosed policy language, press coverage,
  publicly reported pilot-metric disclosures) is public-record content analysis, no IRB concern. Any Study
  2 vignette-survey work measuring real respondents' trust/switching judgments is primary human-subjects
  data and would need IRB approval before proceeding — flagging per standing repo rule, not proceeding past
  the idea stage.
- **Target venue:** *Journal of Interactive Advertising* (direct fit with the existing disclosure
  literature it would need to engage) as lead candidate; *Journal of Advertising* or *Journal of Consumer
  Marketing* (matching TARIFF_PAPER's own target) as alternates.
- Leads: [WDBJ7/Gray Media, Sept 16 2026 — Why OpenAI Is Putting Ads in ChatGPT — And What Comes Next (direct fetch)](https://www.wdbj7.com/2026/09/16/ads-have-arrived-chatgpt-what-future-ai-search-could-mean-brands/), [OpenAI — Testing ads in ChatGPT](https://openai.com/index/testing-ads-in-chatgpt/), [OpenAI — Our approach to advertising and expanding access to ChatGPT](https://openai.com/index/our-approach-to-advertising-and-expanding-access/), [BestMediaInfo — Will ads change how much users trust ChatGPT's answers? (Zappi survey data)](https://bestmediainfo.com/mediainfo/mediainfo-digital/will-ads-change-how-much-users-trust-chatgpts-answers-12442557), [OpenAI ad policies](https://openai.com/policies/ad-policies/), [Journal of Interactive Advertising — Disclaimer! This Content Is AI-Generated: How AI-Disclosures Influence Trust in Advertisements and Organizations](https://doi.org/10.1080/15252019.2025.2554149), [Wiley/Journal of Consumer Affairs — Measuring Sponsorship Transparency in the Age of Native Advertising (Wojdynski 2018)](https://onlinelibrary.wiley.com/doi/abs/10.1111/joca.12144)

Proposal only, per standing rule — nothing built, nothing committed to. This is the one new idea logged
tonight.

### Refresh, not a new idea: idea 1a's Louisiana ratepayer/regulatory-capture angle has a fresh, distinct
escalation — the LPSC's "Lightning Initiative"

Idea 1a (ratepayer cost-shifting, most recently sharpened 2026-09-02 with the killed-subpoena/Meta-
Hyperion material) now has a second, mechanistically distinct antecedent worth flagging to whoever next
works `DATA_CENTER_PAPER`/1a directly: the LPSC's "Lightning Initiative" (a Commissioner Coussan directive,
first reported Dec 16, 2025) creates an expedited seven-month approval pathway for large-load power
infrastructure that waives competitive-bidding (RFP) requirements and was adopted with no formal
stakeholder-comment period. Confirmed via direct WebFetch (blog.ucs.org) and WebSearch corroboration
(American Press, Sept 17, 2026): Cleco's application — covering its Applied Digital data-center service
agreement, a Tenaska capacity deal, and new gas generation — became the first major case to proceed under
this pathway this week, with the LPSC voting unanimously to let the case move forward *without* a final
recommendation from an administrative law judge first. Where idea 1a's existing material (the killed
subpoena) is about a *company* withholding information, this is about the *regulator itself* narrowing the
procedural steps available to the public/intervenors before costs are locked in — a second, complementary
antecedent for the same distributive-injustice/regulatory-capture mediator chain, and one that scales
across all future large-load dockets rather than a single project. Not logged as its own idea number since
it's the same mechanism family already claimed by 1a, not a new one — flagging so the next session doesn't
have to re-discover it.

### Checked tonight, no fresh anchor found (or already covered) — set aside without a full write-up:
- **Louisiana coastal-erosion litigation against Chevron/ExxonMobil settlements** — rechecked; this file's
  2026-09-14 entry already set this aside for lacking a fresh dated event, and tonight's search found
  nothing newer than the already-known July 31, 2026 Exxon settlement effective date. Still worth
  revisiting if a new ruling or settlement lands.
- **Louisiana CCS eminent-domain fight and the Landry moratorium's exemption list (Project Goose Lake,
  Project Minerva)** — real and substantive, but the legislative eminent-domain defeat is an April 2026
  event and the moratorium/exemption story is corpus-refresh material for `CCS_PAPER` (already an active
  project), not a new stream.
- **Louisiana sugar and rice tariff-relief pushes (Cassidy's Home Market Restoration Act of 2026)** — real,
  but this is literally the same bundled bill and provenance-labeling mechanism this file's idea 9 already
  built around Louisiana shrimp, and the crawfish version of this exact bill was explicitly ruled out on
  09-08 for the same reason; sugar/rice read as a third and fourth commodity under the identical mechanism,
  not a new idea.
- **ESOMAR's updated 2026 synthetic-data/AI research-code guidelines** — real and current, but this is
  refresh material strengthening idea 38's (AI/synthetic-respondent disclosure gap) evidentiary base, not a
  new mechanism.
- **The proposed federal AI AGENT Act (Sen. Warner's June 29, 2026 discussion draft) and FTC agentic-
  commerce guidance** — real and current, but this is a policy-environment update to already-logged idea 6
  (agentic AI commerce delegation), not a distinct psychological mechanism.
- **xAI's Colossus/MZX Tech Memphis-area pollution litigation (NAACP v. X.AI Corp.)** — already tracked as
  Tier 2 corpus material inside the active `DATA_CENTER_PAPER` project per the root README, not a new
  scouting idea.

### Follow-up on idea 40's open corpus-integrity question (not a new idea — a check requested by last
night's entry)

Idea 40 flagged an unresolved question for whoever next works `DATA_CENTER_PAPER`/`CCS_PAPER` directly: had
either project's own Study 1 corpus drawn on a public-comment docket later found to contain AI-astroturfed
submissions? A limited check tonight (reading `CCS_PAPER/README.md`, `CCS_PAPER/Corpus_1`'s file listing,
and `DATA_CENTER_PAPER`'s most recent Study 1 corpus-and-coding draft plus its `notes/` primary-source-pull
files) found no evidence of exposure so far, for a straightforward reason: neither project has actually
built the kind of large, individually-scraped public-comment corpus that astroturfing at SCAQMD's scale
would even show up in yet. `CCS_PAPER`'s `Corpus_1` is 18 legislative/regulatory documents (bills, digests,
fiscal notes, agency orders, one Federal Register notice, a single public comment, and a Tunica Tribe
document) — its planned Study 1 (AI-assisted netnography of public/consumer social-media discourse) hasn't
had a data platform chosen yet, per its own README. `DATA_CENTER_PAPER`'s built corpus so far leans on
litigation dockets (CourtListener), news coverage, and individually-named/quoted public comments rather
than a bulk-scraped comment dataset from an LPSC docket. This is a reassuring-but-shallow finding, not a
clearance — it means there's nothing to check for astroturfing *yet*, not that a future bulk-comment pull
(e.g., from LPSC Docket X-37921, which idea 40 itself flagged as structurally exactly the kind of record at
risk) would be safe from this problem once one is actually built. Worth a repeat check once either project
does pull a bulk public-comment dataset.

Ideas 1-41 were not individually rechecked for fresh developments tonight beyond the flags noted above —
time went to the new-idea search and its saturation/verification work, the rule-out checks above, and the
idea-40 corpus-integrity follow-up requested by last night's entry.

## 2026-09-20 — nightly scouting run (WebSearch and WebFetch this session; WebFetch worked cleanly against
legis.la.gov and americanpress.com, used to directly verify a bill status claim below). Read the README and
did a header/section scan across all 42 entries (grep of every `### N.` heading) plus a close read of ideas
6, 11, and 15 before starting, to calibrate against the file's most crowded clusters (tariffs: 8 entries;
AI-ad/disclosure trust: 5; gambling: 3; data-center/CCS siting: several). Ran a genuinely breadth-first pass
tonight across all six listed adjacencies — Flock/ALPR, Louisiana data centers, tariffs, gambling/sports
betting, meatpacking/food supply chain, CCS, SpaceX Louisiana, AI-augmented qualitative/market-research
methods, Louisiana insurance, Louisiana AI legislation, algorithmic/surveillance pricing, and PBM/drug-
pricing reform — specifically hunting for something dated and new enough to clear this file's own bar,
rather than settling for the first plausible-sounding lead.

**No new idea logged tonight.** Every candidate that surfaced turned out to be one of three things: (a)
corpus-refresh material for an already-active project, not a new stream; (b) a close duplicate of an
already-logged idea's mechanism, arriving via a new but non-differentiating fact; or (c) too weak/unverified
a hook to write up honestly. Logging none tonight rather than padding, per the standing instruction that
fewer, higher-quality entries beat forcing a marginal one. Specifics, so the next session doesn't have to
re-check the same ground:

- **Georgia/Arizona data centers caught drawing undisclosed/unpaid-for water volumes (reported May 2026)**
  — real and dated, but Georgia and Arizona are both already-designated Tier 2 states inside the active
  `DATA_CENTER_PAPER` comparative design (per the root README), so this is corpus/transferability material
  for that project's own boundary-condition testing, not a new paper — flagging for whoever next works that
  project directly rather than logging it here.
- **Brazil/Argentina beef tariff-free exemption (Sept 4, 2026) paired with a new mandatory country-of-origin-
  labeling executive order** — real, dated, and Louisiana-adjacent, but this lands squarely inside
  `MEAT_SUPPLY_CHAIN_PAPER`'s own already-stated live angle (transparency of value distribution, COO
  disclosure, price-fairness attribution, per the root README) — it sharpens that project's existing fact-
  vs-narrative gap (protectionist rhetoric vs. an actual tariff-free carve-out for beef specifically) rather
  than opening a new one. Flagging for that project's next session rather than logging as new here.
- **DraftKings' own "Predictions" product facing a South Carolina lawsuit and Connecticut's new suit against
  Kalshi for unlicensed sports betting** — real, dated (both within the past two weeks) escalations of the
  exact regulatory-classification fight idea 15 already covers in depth, down to the same CFTC NPRM and the
  same DraftKings/Fanatics/FanDuel lobbying-for-consumer-protections fact idea 15 already cites. The angle
  that looked most distinct on inspection — a licensed incumbent's own sub-brand using the loophole it
  publicly lobbies against, a hypocrisy/trust mechanism rather than an ad-framing one — turned out to be a
  reinterpretation of facts idea 15 already has in hand, not new external information, and gambling is
  already this file's third-most-crowded cluster (ideas 15/34/41, the last two carrying their own explicit
  crowding caveats). Didn't force a fourth entry on a synthesis rather than a fresh hook.
- **Louisiana HB 425 (Rep. Mandie Landry) — would have required clear disclosure when a consumer is
  transacting with a chatbot/AI agent rather than a human, an unfair-trade-practices hook with real teeth.**
  Checked directly because it looked like a strong, Louisiana-specific AI-disclosure angle distinct from
  this file's already-crowded AI-ad-trust cluster (a *transactional* disclosure, not an *advertising*
  disclosure). Verified via direct WebFetch of the bill's own legis.la.gov status page: **the bill did not
  pass** — status reads "Pending House Commerce" as of its last action (March 9, 2026), and a separate
  WebFetch of American Press's own July 21, 2026 roundup of Louisiana AI laws taking effect Aug. 1, 2026
  (HB 119 deepfake-imagery penalties, HB 459 AI-political-ad disclosure, plus 2025's AI-evidence court
  procedures) does not include HB 425 at all — a WebSearch AI-generated summary had incorrectly listed it
  as enacted, caught only by fetching the primary source directly. Worth remembering if HB 425 or a
  successor bill resurfaces in a future session; not tractable as a "live/enacted law" hook right now since
  it's dead this session, and the caveat above is the actual finding worth keeping.
- **Electronic shelf labels / digital price tags (Kroger, Walmart) and the "surge pricing" fear they've
  triggered** — real, dated, high political salience (Sen. Warren et al., UFCW's ban campaign, a federal
  Stop Price Gouging in Grocery Stores Act, Maryland's food-specific surveillance-pricing law) and a
  genuinely interesting empirical wrinkle (a study of hundreds of millions of transactions found virtually
  no actual surge pricing before or after ESL adoption — a real perception-vs-reality gap in Britton's usual
  register). But on inspection this is the same disclosure/algorithmic-pricing-fairness mechanism idea 11
  already covers in detail (same mediators — perceived fairness, perceived autonomy — same outcome set, same
  JPP&M/Journal of Consumer Marketing venue fit), just instantiated through retail hardware instead of a
  disclosure label. Not logged as a new number; flagging the "fear outpaces measured reality" finding as a
  sharper antecedent-framing option for whoever picks up idea 11 (manipulate *technology presence* rather
  than *disclosure label content* as the antecedent, since the gap between the two literatures may itself be
  the more novel framing).
- **PBM/pharmacy-benefit-manager drug-pricing reform (Louisiana AG Murrill's Sept. 2, 2026 suit against
  Express Scripts/Ascent)** — real, dated, and structurally similar to `MEAT_SUPPLY_CHAIN_PAPER`'s
  concentrated-middleman-squeeze narrative, but it's healthcare/pharmacy rather than any of Britton's six
  listed adjacencies, sits inside a much larger and already federally-litigated reform fight (FTC's Feb 2026
  Express Scripts settlement, a three-way FTC suit against the largest PBMs), and reads as a stretch rather
  than a genuine adjacency — set aside rather than forced.
- Also breadth-checked and found nothing new enough to write up: Louisiana insurance news (positive-direction
  rate/market news this month, not a fresh opposition or disclosure angle); AI-qualitative-research-methods
  industry news (a Conveo funding round, a Quirk's-conference "don't let AI replace human qual" theme — real
  but not a marketing-controversy hook); "agent-to-agent" AI commerce coverage (infrastructure/protocol
  story — Google's Agent Payments Protocol, etc. — not a distinct psychological mechanism from idea 6's
  existing delegation-dial framing); AI-generated fake reviews/FTC enforcement (an active area but no fresh
  2026 development beyond what's already several years into enforcement); and junk-fees/hidden-fee
  disclosure (FTC's rule and enforcement predate 2026, no new September development found).

Ideas 1-42 were not individually rechecked for fresh developments tonight beyond the flags noted above.

## 2026-09-21 — nightly scouting run (WebSearch and WebFetch this session; WebFetch worked cleanly
against ftc.gov, used to directly verify the settlement details below). Read the README and did a
header/section scan across all 42 prior entries before starting, plus a close read of last night's
(09-20) entry, which named six areas already run to ground (data-center water disclosure, tariff-exempt
beef, gambling-platform litigation, Louisiana AI legislation, electronic shelf labels, PBM litigation) —
deliberately searched away from all six tonight. Checked several leads against the file's existing
crowded clusters (tariffs: 9 entries; AI-ad/disclosure trust: 6; gambling: 3) before writing anything up.

### 43. StubHub's concealed-conflict-of-interest and "false scarcity" ticket-market suits — a live,
Louisiana-filed platform-neutrality-betrayal mechanism (moderate-high confidence — dated, Louisiana-
specific, and undupicated at the concealed-bias/regulatory-disclosure level, though it sits adjacent to
an existing scarcity-framing literature that needs an explicit differentiation, noted below)

- **Gap/question:** does disclosure that a resale platform which markets itself as a neutral "fan-to-fan"
  marketplace actually (a) has an undisclosed financial stake in the professional reseller operations
  that supply its own inventory, and/or (b) advertises manufactured scarcity that is false relative to
  the primary seller's own real-time, concurrently-available inventory, erode trust and shift purchase
  behavior toward the primary/direct seller? Three real, independent legal actions converged on StubHub
  in 2026: (1) the FTC's April 9, 2026 $10M settlement, confirmed by direct WebFetch of the FTC's own
  press release, for violating its new Fees Rule by not disclosing total price on ticket listings, tied
  specifically to purchases made May 12-14, 2025 (the Fees Rule's first two days in effect); (2) a July
  13, 2026 federal class action (Sanquini v. StubHub Holdings Inc. and CEO Eric Baker) alleging StubHub
  marketed itself as a neutral marketplace for individual fans while concealing Baker's ownership/
  management role in Andro Capital, a professional ticket-reseller that itself supplies StubHub inventory,
  plus financial/referral ties to an affiliate, Colloquy Capital; and (3) a September 10, 2026 lawsuit
  filed in the U.S. District Court for the Eastern District of Louisiana by New Orleans venue The Howlin'
  Wolf, alleging Lanham Act false advertising and violations of the Louisiana Unfair Trade Practices and
  Consumer Protection Law over StubHub's facilitation of "spec" (speculative) selling — brokers listing
  and selling non-existent "ghost tickets" before acquiring them from the primary seller. The complaint's
  concrete example: for a September 7, 2026 Hot 8 Brass Band show in the venue's small "Den" room, all 100
  general-admission tickets were available on Howlin' Wolf's own site for $20, while StubHub's listing
  simultaneously claimed "Only 1% of tickets left" and advertised $76 tickets. That third suit is the
  Louisiana-specific hook this file's standing preference favors, and it is genuinely fresh (11 days old
  at the time of this search) and filed under Louisiana's own consumer-protection statute.
- **Why tractable soon:** all three legal threads are live and unresolved as of tonight (the FTC
  settlement's consumer-relief process is ongoing; Sanquini and Howlin' Wolf are both open federal
  litigation with no resolution date), meaning a survey or vignette experiment fielded now captures
  reaction to a genuinely current, still-unfolding controversy rather than a settled or recalled one.
  Multiple independent trade-press sources (Music Business Worldwide, Pollstar, CelebrityAccess, Hypebot)
  independently corroborate the Howlin' Wolf complaint's specific facts, and the FTC's own press release
  (WebFetch-verified directly, not just WebSearch-summarized) confirms the settlement amount, date, and
  underlying Fees Rule violation. A companion WebSearch for existing PLS-SEM or marketing-journal
  treatment of platform-neutrality *betrayal* (as distinct from plain scarcity-framing perception) came
  back empty.
- **Important differentiation from existing literature (flagging honestly, not smoothing over):** a 2023
  academic study ("10,000 Available or 10% Remaining: The Impact of Scarcity Framing on Ticket
  Availability Perceptions in the Secondary Ticket Market," on NFL tickets) already treats numeracy-framed
  scarcity messaging and its effect on perceived availability — so a study built purely around "scarcity
  framing changes perception" would not be novel. The angle that *is* undupicated is narrower and sits one
  level up: not scarcity-message framing itself, but the *discovery that a platform holding itself out as
  a neutral intermediary has a concealed financial stake in the very supply it claims to broker fairly,
  combined with scarcity claims that are demonstrably false against the primary seller's own concurrent,
  publicly-visible inventory*. That is a platform-legitimacy/betrayal mechanism (closer to corporate-
  hypocrisy and moral-outrage literatures than to scarcity-perception literature), and no PLS-SEM
  treatment of it was found.
- **Rough method sketch:** fits the antecedent → psychological mediator → outcome template. Antecedent:
  exposure to disclosure of the platform's concealed financial stake in reseller supply and/or a
  demonstrated scarcity-claim discrepancy against the primary seller's own listed inventory (vignette-
  manipulated: disclosed-conflict-and-discrepancy vs. neither, using the real Howlin' Wolf/StubHub facts
  as stimulus material). Mediator: perceived platform-neutrality betrayal / moral outrage (adaptable from
  existing corporate-hypocrisy and consumer betrayal scales). Outcome: purchase intention on the resale
  platform, intention to buy direct from the venue/primary seller instead, negative WOM, boycott
  intention. Plausible moderator: parasocial attachment to the artist/venue (fans of small, independent
  venues like Howlin' Wolf may react more strongly than arena/stadium-show buyers), or general skepticism
  toward secondary ticket markets.
- **Target venue:** Journal of Consumer Marketing or Journal of Public Policy & Marketing — the FTC Fees
  Rule enforcement angle and the state (Louisiana) consumer-protection-statute angle give this a genuine
  public-policy hook alongside the platform-trust marketing mechanism, similar in spirit to how idea 7
  (tariff-surcharge non-reversal) pairs a marketing mechanism with an active regulatory/legal event.
- Leads (WebFetch-verified: FTC press release; WebSearch-sourced, not independently fetched, for the
  rest): [FTC — StubHub refunding $10 million after deceptive ticket pricing](https://www.ftc.gov/news-events/news/press-releases/2026/04/stubhub-refunding-10-million-fees-consumers-after-deceptive-ticket-pricing), [Music Business Worldwide — Howlin' Wolf sues StubHub over "false scarcity" ticket ads](https://www.musicbusinessworldwide.com/new-orleans-venue-the-howlin-wolf-sues-stubhub-over-false-scarcity-ticket-ads-citing-a-24-94-ticket-listed-at-76/), [Pollstar — New Orleans' Howlin' Wolf latest venue to sue StubHub citing "false scarcity" tactics](https://news.pollstar.com/2026/09/18/new-orleans-howlin-wolf-latest-venue-to-sue-stubhub-citing-false-scarcity-tactics/), [CelebrityAccess — NOLA's Howlin' Wolf sues StubHub over spec ticket sales](https://celebrityaccess.com/2026/09/15/nolas-howlin-wolf-sues-stubhub-over-spec-ticket-sales), [ClaimDepot — StubHub hid CEO's ticket reseller ties, new class action alleges](https://www.claimdepot.com/cases/stubhub-class-action-alleges-ceo-hid-ties-to-professional-ticket-resellers), [ResearchGate — "10,000 Available" or "10% Remaining" scarcity-framing study (2023, the adjacent-literature paper to differentiate from)](https://www.researchgate.net/publication/370136187_10000_Available_or_10_Remaining_The_Impact_of_Scarcity_Framing_on_Ticket_Availability_Perceptions_in_the_Secondary_Ticket_Market)

Proposal only, per standing rule — nothing built, nothing committed to.

### Checked tonight, no fresh anchor found (or already covered) — set aside without a full write-up:
- **Cocoa/chocolate tariff price-surge consumer backlash** (retail chocolate prices staying elevated even
  as raw cocoa futures fell ~60-70% off their 2024 peak in early 2026) — real and current, but on
  inspection this is the same "rockets and feathers" asymmetric-price-stickiness mechanism as idea 7
  (tariff-surcharge non-reversal), just instantiated through cocoa/chocolate instead of general retail
  pricing; this file's 2026-08-29 entry already explicitly considered and set aside a near-identical
  coffee/cocoa non-pass-through angle for the same reason.
- **GLP-1/weight-loss-drug telehealth marketing (FDA's September 16, 2026 wave of 55+ warning letters to
  compounded-GLP-1 sellers) and buy-now-pay-later regulation** — both real and current, but both were
  already explicitly checked and ruled out earlier in this file (GLP-1 telehealth marketing: 2026-08-27,
  a heavily-trodden decades-deep DTC-pharma-advertising literature; BNPL: 2026-08-25, weak Louisiana/
  tariff/AI tie-in and an already-saturated fintech-disclosure literature) and re-confirmed as still
  applicable tonight, not re-logged.
- **Retail facial recognition for anti-theft (Macy's and Target BIPA/privacy class actions, Connecticut
  and New York bill proposals, Wegmans' January 2026 disclosure)** — a real, live 2026 story with fresh
  named defendants, but this file's 2026-08-30 entry already found a fairly active existing marketing-
  academic literature on facial-recognition-payment adoption and a 2026 facial-recognition-plus-
  neuromarketing systematic review, plus overlap with idea 11 (surveillance pricing); tonight's fresher
  lawsuits (Macy's, Target) don't change that underlying saturation finding.
- **AI-augmented qualitative research methods / thematic-analysis tooling** — searched specifically since
  it's one of Britton's own named adjacencies, but found only tool-vendor roundups (Dovetail, Conveo,
  CleverX, Notably, MAXQDA) and a couple of new academic method papers (GAATA, GATOS workflows) refining
  AI-assisted coding technique — useful as literature for `TARIFF_PAPER`'s or `CCS_PAPER`'s own methods
  sections, but no live controversy or regulatory hook of the kind this file's scouting brief is looking
  for. Nothing to log as a new stream.
- **Louisiana coastal/Mississippi River infrastructure (Mid-Barataria sediment diversion funding fight,
  CPRA coastal master plan)** — real and Louisiana-specific, but on inspection this reads as environmental/
  fiscal policy without a clear company-to-consumer marketing mechanism of the kind Britton's chain
  template needs (no brand, no messaging antecedent, no consumer-facing claim) — closer to a stretch than
  a genuine adjacency, similar to how PBM litigation was set aside on 2026-09-20 for the same reason.
- **Venture Global CP2 LNG seafood-industry lawsuit (Louisiana fishers/processors, filed July 30, 2026)** —
  real and dated, but this is Cameron Parish LNG-terminal opposition, which is already idea 3/3a's subject;
  reads as corpus-refresh material for that already-logged idea, not a new stream.

## 2026-09-22 — nightly scouting run (WebSearch and WebFetch this session; WebFetch worked cleanly against
reason.com and a Yahoo News/AP-syndicated piece, both fetched directly and cross-checked against each
other; a WebFetch attempt against ij.org returned a 403, so that source is cited via WebSearch snippet
only, not independently read in full). Read the README and did a header/section scan across all 43 prior
entries (all `### N.` headings) plus a close read of idea 43's full write-up as the most recent style
reference before starting. Searched ALPR/Flock-adjacent news, AI-augmented market-research developments,
Louisiana-specific consumer/marketing news, and meat-supply-chain/COO-labeling news as a breadth-first pass
before committing verification time to the one candidate below.

### 44. Flock Safety's selectively-presented "11% crime drop" study — a live vendor-efficacy-claim-spin
exposure feeding directly into an active wave of city-council contract-renewal votes (moderate-high
confidence — dated, well-corroborated across independent outlets, and mechanistically distinct from
`FLOCK_CAMERAS_PAPER`'s own public-policy-framed opposition angle, though it needs an explicit
differentiation from that project's scope since it's the same company)

- **Gap/question:** on August 24, 2026, Flock Safety published a blog post ("Independent Study: Vehicle
  Thefts Fell 11% After Flock Cameras Went Live," found via WebSearch, not independently fetched tonight)
  promoting a working paper by criminologists Scott Mourtgos and Ian Adams (posted to CrimRxiv August 14,
  2026; 216 agencies with Flock fixed cameras vs. 3,000+ comparison agencies, 2017-2023 data), headlining
  an 11.0% decline in reported motor vehicle theft and a 15.9% rise in theft arrests. Confirmed via direct
  WebFetch of a Reason.com analysis (Sept 18, 2026) and a Yahoo News/AP-syndicated piece, both citing the
  underlying paper directly: the 11% figure only holds when the data are weighted toward higher-crime
  agencies (unweighted/population-weighted results are not statistically significant), the paper's own
  confidence interval was a wide -17.3% to -4.2%, clearance-rate increases began three months *before*
  recorded camera-deployment dates (suggesting a confound, not a caused effect), there was no statistically
  detectable improvement in actual vehicle-recovery speed, and the paper's entire section on "documented
  histories of misuse" of camera databases was absent from Flock's own summary. This is a distinct object
  from `FLOCK_CAMERAS_PAPER`'s current scope (public opposition to the *existence* of ALPR networks — ICE
  data-access fights, racial-disparity findings, wrongful-stop harms, municipal rejection votes, explicitly
  scoped to public-policy venues per the root README because "the central actors are government bodies, not
  a company marketing to consumers"): the open question here is squarely about Flock *as a company making an
  efficacy claim to a B2G buyer and the public* — does exposure of a vendor's selective, favorable-weighting
  presentation of its own safety/efficacy data erode trust not just in the vendor's claims generally, but
  specifically in the *local government body* that relied on those claims to justify a purchase or renewal,
  and does that erosion predict opposition to contract renewal beyond whatever baseline surveillance/privacy
  concern already exists?
- **Why tractable soon:** this isn't a one-off story — it lands inside a live, actively-resolving national
  wave of city-council ALPR contract decisions happening this month, independent of this specific study.
  WebSearch tonight surfaced concrete, dated 2026 examples of councils voting to end or reconsider Flock
  contracts explicitly over efficacy/trust concerns: Lynchburg, VA (voted to end its contract, Sept 3, 2026,
  per WSLS); Pflugerville, TX (declined to renew, Aug 2026, per Community Impact); Shelton-Mason County, WA
  (contract reconsideration, Aug 20, 2026); and a dedicated public contract-tracking site
  ("Who Approved This," whoapprovedthis.org) and a "Finding Flock" contract-cancellation tracker exist
  specifically because this fight is playing out council-by-council right now. A vendor's own efficacy
  claim being publicly shown (via a named, credentialed set of criminologists' own working paper) to have
  been selectively presented is exactly the kind of concrete, dated, stimulus-ready material a vignette
  study needs, and it is actively feeding real votes rather than being a settled or historical dispute.
- **Saturation check, done directly:** searched for existing empirical marketing/consumer-trust literature
  on cherry-picked or selectively-weighted corporate statistics and found real adjacent work that doesn't
  cover this mechanism directly. A Management Science paper ("Persuasion Through Selective Disclosure:
  Implications for Marketing, Campaigning, and Privacy Regulation") models selective disclosure
  game-theoretically (how much information a sender strategically reveals) but is not an empirical
  trust-erosion study with human respondents. Trade-press commentary (UserEvidence) describes a broad B2B
  "credibility crisis" from cherry-picked ROI statistics as a live industry problem, confirming the
  practical phenomenon is real and recognized, but no PLS-SEM or experimental marketing study was found
  testing whether *exposure of a specific vendor's statistical spin* erodes trust in a *third-party adopting
  institution* (as opposed to just the vendor itself) — this reads as the genuinely open part of the
  mechanism, distinct from general corporate-transparency and native-advertising-disclosure literatures
  already covered elsewhere in this file (ideas 14/25/38/42's AI-ad-trust cluster, none of which are about
  statistical-evidence spin specifically).
- **Honest caveat:** this is the same company (Flock Safety) already at the center of an active project in
  this repo, so Britton should treat this explicitly as a *distinct paper*, not a de facto extension of
  `FLOCK_CAMERAS_PAPER` — the mechanism, audience, and venue are all different (a marketing-claims-integrity
  study aimed at JPP&M/marketing readers vs. that project's public-policy opposition-typology study), but
  reviewers may still ask why it isn't folded in, so the differentiation paragraph above should travel with
  this idea if pursued. No Louisiana-specific instance of a Flock contract fight was found tonight
  (unlike several of this file's other Louisiana-anchored entries) — a genuine gap in the sourcing, flagged
  rather than papered over; this idea stands on its national currency and direct company-claim mechanism
  instead.
- **Rough method sketch:** fits the antecedent → psychological mediator → outcome template. Antecedent:
  exposure to a vendor's efficacy claim as originally presented (headline stat, no caveats — modeled on
  Flock's real blog post) vs. the same claim presented with its actual uncertainty/caveats disclosed
  (modeled on the Reason/Mourtgos-Adams critique) vs. a spin-*exposure* condition (the claim plus a
  journalistic finding that the vendor omitted known caveats). Mediator: perceived vendor statistical-
  spin/deceptive-evidence-use (a construct distinct from general privacy concern or institutional distrust,
  adaptable from corporate-hypocrisy and deceptive-advertising scales), tested against general institutional
  trust as a comparison mediator. Outcome: support for the local government's continued contract/renewal
  decision, perceived credibility of the vendor's *future* claims, and willingness to publicly comment/
  oppose at a council meeting. Plausible moderator: prior attitude toward surveillance technology generally
  (does spin-exposure move already-skeptical residents differently than previously-neutral or -supportive
  ones) or general numeracy/statistical literacy.
- **Human-subjects flag:** Study 1 as scoped (the CrimRxiv working paper, Flock's own blog post, independent
  journalistic analyses, public council-meeting records/votes) is public-record content analysis, no IRB
  concern. Any Study 2 vignette-survey work measuring real residents' trust/support judgments is primary
  human-subjects data and would need IRB approval before proceeding — flagging per standing repo rule, not
  proceeding past the idea stage.
- **Target venue:** *Journal of Public Policy & Marketing* (matches this file's own reasoning for idea 40's
  astroturfed-comments/legitimacy entry and for `DATA_CENTER_PAPER`/`CCS_PAPER`) as lead candidate;
  *Public Administration Review* or *Journal of Business Ethics* as alternates given the institutional-
  trust and corporate-honesty angles respectively.
- Leads (WebFetch-verified: the Reason.com analysis and the Yahoo News/AP-syndicated piece; WebSearch-
  sourced, not independently fetched, for the rest): [Reason — Analysis Casts Doubt on Claim That Flock Cameras Reduce Car Thefts (direct fetch)](https://reason.com/2026/09/18/the-shaky-evidence-that-flock-cameras-reduce-crime-rates/), [Yahoo News/AP — Flock Safety Claims an 11% Drop in Car Theft. Here's What It Left Out (direct fetch)](https://www.yahoo.com/news/us/articles/flock-safety-claims-11-drop-231500064.html), [Flock Safety — Independent Study: Vehicle Thefts Fell 11% After Flock Cameras Went Live](https://www.flocksafety.com/blog/independent-study-vehicle-thefts-fell-11-after-flock-cameras-went-live), [Institute for Justice — Do Flock cameras actually reduce crime? The jury is still out. (403 on direct fetch tonight, cited via WebSearch snippet only)](https://ij.org/do-flock-cameras-actually-reduce-crime-the-jury-is-still-out/), [WSLS — Lynchburg City Council votes to end Flock Safety contract amid surveillance concerns](https://www.wsls.com/news/local/2026/09/03/lynchburg-flock-camera-resolution/), [Community Impact — Pflugerville City Council votes to end Flock Safety contract](https://communityimpact.com/pflugerville-hutto/government/pflugerville-city-council-votes-to-end-flock-safety-contract/), [Who Approved This — Flock Contract Tracker](https://whoapprovedthis.org/), [INFORMS/Management Science — Persuasion Through Selective Disclosure: Implications for Marketing, Campaigning, and Privacy Regulation](https://pubsonline.informs.org/doi/abs/10.1287/mnsc.2019.3455)

Proposal only, per standing rule — nothing built, nothing committed to. This is the one new idea logged
tonight.

### Checked tonight, no fresh anchor found (or already covered) — set aside without a full write-up:
- **Mandatory Country-of-Origin Labeling (MCOOL) advancing in the Senate Farm Bill (an amendment tied to
  the American Beef Labeling Act cleared a key hurdle Sept 18-21, 2026, per DTN/Progressive Farmer and
  KXEL)** — real, dated, and directly on-point, but this lands squarely inside `MEAT_SUPPLY_CHAIN_PAPER`'s
  own already-stated live angle (COO disclosure, price-fairness attribution, per the root README) — it's
  corpus-refresh material for that active project, not a new stream. Flagging for whoever next works that
  project directly rather than logging it here.
- **The "existential threat" of undetectable AI/bot survey respondents (Sean Westwood's autonomous
  synthetic-respondent agent passing 99.8% of attention checks across 6,000 trials and evading every
  detection method tested, per a PNAS piece found tonight, plus broader 2026 survey-fraud-crisis coverage)**
  — real and alarming, but on inspection this is the same AI-in-market-research governance/trust crisis
  idea 38 (the AI/synthetic-respondent disclosure gap) already covers in depth; the specific wrinkle that
  fraud can now be fully undetectable strengthens idea 38's evidentiary base (a reason disclosure/policy
  regimes matter more urgently) rather than describing a new antecedent-mediator-outcome mechanism of its
  own — flagging as a sharper "why now" fact for whoever next develops idea 38, not logging as a separate
  number.
- **Louisiana Motor Vehicle Commission's May 2026 advertising-bulletin aligning state dealer-ad rules with
  the FTC's CARS-rule-era guidance (fee-inclusive pricing disclosure)** — real, but dates to May 2026 (not
  fresh this week), and reads as the same junk-fee/price-disclosure mechanism idea 11 already covers in
  detail; no new September development found to justify a fresh entry, same call this file made on
  electronic shelf labels on 2026-09-20.

Ideas 1-43 were not individually rechecked for fresh developments tonight beyond the flags noted above —
time went to the one new-idea search and its saturation/verification work, plus the three rule-out checks
above.

## 2026-09-23 — scouting folded into a `SPACEX_LOUISIANA_PAPER` deep-dive session (WebSearch and WebFetch
this session; WebFetch worked cleanly against some sites, was blocked/403'd on several legal-database
domains — trellis.law, law.justia.com, codes.findlaw.com, research.txcourts.gov — worked around via direct
`curl` or the `r.jina.ai` reader proxy elsewhere)

Per tonight's task brief, most of this session's time went to `SPACEX_LOUISIANA_PAPER`'s own open items
(see `SPACEX_LOUISIANA_PAPER/notes/2026-09-23-sb1198-enrolled-text-cah-docket-and-literature-refresh.md`),
with a shorter broader-scouting pass folded in per the standing nightly-rotation convention. Checked ideas
1-44 first (most recent: #44, Flock Safety efficacy-claim spin, logged 2026-09-22) to avoid duplicating.

**No new idea is being logged tonight.** Several leads were checked and ruled out or set aside rather than
force a weak entry:

### Checked tonight, no fresh anchor found (or already covered) — set aside without a full write-up:
- **Louisiana ratepayer/gas-plant cost fight (Entergy's proposed $4.1B in new gas plants; EDF's expert
  testimony that Entergy hasn't shown these are the lowest-cost/lowest-risk option, raising the risk
  ratepayers get stuck paying for capacity built for industrial/data-center demand that may not fully
  materialize)** — real, dated (reporting from August 2026), and squarely Louisiana energy-infrastructure
  territory, but this is the same ratepayer-cost-shifting mechanism this file's own idea 1a (data-center
  grid-buildout cost allocation) already covers in depth — a corpus-refresh lead for whoever next develops
  that thread, not a new stream.
- **General 2026 "corporate claims vs. consumer trust" trend coverage** (PwC's Global CEO/consumer trust-
  perception-gap survey, Gen-Z sustainability-claim skepticism stats, insurance-industry and AI-adoption
  trust-gap trade pieces) — real background material confirming the broader phenomenon is live and
  widely tracked, but none of it names a single dated, tractable, siting- or claims-specific controversy
  with a concrete antecedent-mediator-outcome mechanism distinct from what this file's existing entries
  (14/25/38/40/42/44's cluster) already cover — too diffuse to log as its own numbered idea.
- **AI-in-qualitative-research disclosure/methods literature** (a September 2026 pilot study testing
  whether GPT-5 can reliably assess qualitative-research reporting quality, plus general 2026 commentary
  on AI-assisted qualitative workflows and journal AI-disclosure policies) — genuinely current, but this
  is background methods literature, not a live, dated news-anchored gap of the kind this file's entries
  are built around; also overlaps idea 38's AI/synthetic-respondent disclosure-gap thread already logged.
- **"Self-incorporated company town grants itself state tax incentives for its own founding employer"**
  (surfaced while working `SPACEX_LOUISIANA_PAPER` tonight — the City of Starbase, TX, whose governing
  Commission includes two SpaceX employees, both formed its own police department after a county
  law-enforcement contract fell through, and separately nominated SpaceX projects for a state Enterprise
  Zone sales-tax refund) — real, well-documented, and a sharp regulatory-capture data point, but this is
  the *same* company/case already central to an active project in this repo (`SPACEX_LOUISIANA_PAPER`),
  and it's a deepening of that paper's own already-established regulatory-capture thread (row 17 in its
  corpus table, the incorporation election) rather than a distinct paper-level mechanism, audience, or
  venue — logged directly into that project's corpus table and notes instead of here (see rows 21-22,
  `SPACEX_LOUISIANA_PAPER/Study1_Corpus_and_Coding_DRAFT_2026-08-27.md`), matching how the root README's
  nightly-rotation guidance treats project-specific corpus material versus a genuinely new stream.
- **September 2026 tariff/trade news** (US-China talks ahead of a Trump-Xi summit, Section 338 Canada
  tariffs, AGOA extension, a new CBP low-value-mail entry process) — active and real, but general trade-
  policy tracking rather than a new consumer-marketing-behavior mechanism distinct from `TARIFF_PAPER`'s
  own existing scope or this file's prior tariff-adjacent entries (28, 39, 41).

Ideas 1-44 were not individually rechecked for fresh developments tonight beyond the flags noted above —
this was a shorter pass than a dedicated scouting night, per the task brief's instruction to fold it in
around the `SPACEX_LOUISIANA_PAPER` deep-dive rather than treat it as the session's primary focus.

## 2026-09-24 — nightly scouting run, folded in after a `GAMBLING_SOCIAL_COST_PAPER` deep-dive session
(WebSearch this session; WebFetch 403'd on courtlistener.com and sbcamericas.com, worked around via direct
`curl` for the former only, tonight's gambling-project work, not this scouting pass)

Read this file's header/section scan across all 44 prior entries before starting, with close reads of
ideas 15, 18, and their "checked and set aside" notes specifically (the categories closest to tonight's
leads) to avoid duplicating either the mechanism or the venue reasoning already on record. Checked breadth
-first across all six adjacent categories named in the task brief: tariffs, data centers, AI-augmented
qualitative-research methods, Louisiana energy/infrastructure, gambling/prediction markets, and meat
supply chain/COOL.

**No new idea is being logged tonight** — one lead (below) was checked in real depth and set aside for a
specific, stated reason rather than forced in; the rest were weaker and are logged only as brief flags.

### Checked in depth, set aside — Sen. John Curtis's Sept 21, 2026 call to subpoena Donald Trump Jr. over his simultaneous paid-advisory/equity ties to *both* Kalshi and Polymarket
Real and freshly dated: in a Sept. 21, 2026 letter to the Senate Judiciary Committee (Grassley/Durbin),
Utah Sen. John Curtis asked that Trump Jr. be subpoenaed over "significant financial and advisory ties to
prediction market platforms that depend on favorable federal regulatory decisions being considered by the
[CFTC]" — Trump Jr. holds a paid advisory role and received equity at Kalshi, and is also an advisor and a
partner at 1789 Capital, which committed $300M to a recent Polymarket funding round (confirmed via
Washington Times, Axios, Daily Caller, and sportsbettingdime.com/sbcamericas coverage, all independently
reporting the same letter and the same dual-platform-stake facts; sbcamericas' own article 403'd on direct
WebFetch, so it's cited via search-snippet/other-outlets' corroboration, not independently read in full).
The mechanism this suggested — does disclosure that a politically-connected insider profits from *both*
sides of a regulated marketplace's competition (not just one favored firm) uniquely undermine consumers'
and the public's belief in market competition as an accountability check, beyond an ordinary single-sided
conflict-of-interest disclosure — is a real, distinct wrinkle from anything already in this file, and it
sits directly adjacent to `GAMBLING_SOCIAL_COST_PAPER`'s own live CFTC/Kalshi/Arizona preemption-litigation
thread (see that project's `notes/2026-09-24-arizona-docket-connecticut-primary-source-scouting.md` from
tonight) and to idea 15's prediction-market regulatory-gap angle here. **Set aside anyway, after a
saturation check**: conflict-of-interest disclosure's effects on trust is already a substantial, mature
empirical literature — Sah, Loewenstein & Cain's "insinuation anxiety"/advisor-disclosure work, a
well-known "conflict of interest disclosures inspire misplaced trust" finding (Cornell, JPSP-track), and
Crepaz (2024, *Regulation & Governance*) on transparency/asset-disclosure and perceived political
corruption all cover closely adjacent ground. Nothing found tonight isolates the specific "profits from
every competitor, not just one" structure as its own tested mechanism, but the surrounding literature is
dense enough, and the story's center of gravity (Senate Judiciary subpoena politics) is political-trust
territory more than consumer-marketing-behavior territory, that this reads as a weaker, harder-to-defend
gap than this file's bar asks for — flagging for whoever next develops `GAMBLING_SOCIAL_COST_PAPER`'s own
background material rather than logging as a standalone numbered idea.

### Checked, no fresh anchor found (or already covered) — set aside without a full write-up:
- **A live Journal of the Association for Consumer Research "AI in the Consumer Marketplace" special-issue
  author/reviewer information session held at the ACR Conference in Chicago, Sept 24-26, 2026** — real and
  current, but this is the exact same special issue (Vol. 13, Iss. 3) idea 18 already targets in full
  detail with its CFP dates and topic language already quoted; a scheduling/info-session detail, not a new
  mechanism or gap, so it belongs as a footnote for whoever drafts idea 18's manuscript, not a new entry.
- **Southern Spirit Transmission Line (Pattern Energy's 320-mile Texas-to-Southeast interconnection,
  opposed by Entergy before Mississippi regulators and in the Louisiana legislature)** — a real Louisiana
  grid-infrastructure fight, but the search results trace to 2024-era reporting with no fresh September
  2026 development found tonight; also reads as the same incumbent-utility-cost-shifting mechanism already
  covered by idea 1/1a rather than a distinct new one.
- **Dark-patterns/deceptive e-commerce enforcement news** (France's consumer watchdog naming dark patterns
  a 2025-2028 enforcement priority, general 2026 consumer-frugality trend pieces) — real but a mature,
  heavily-studied area already covered by this file's idea 11 (surveillance/algorithmic-pricing disclosure)
  lineage; no Louisiana-specific or otherwise fresh differentiator found tonight.
- **MCOOL's Senate Farm Bill advance and the beef-labeling executive order** — same live story this file's
  09-22 entry already flagged as `MEAT_SUPPLY_CHAIN_PAPER` corpus-refresh material, not a new stream;
  confirmed still moving (Meat Institute's Sept 10 statement on Trump's executive order) but no new stream
  -level angle beyond what 09-22 already logged.
- **Kalshi overtaking Polymarket in global trading volume, and the Tenth Circuit's denial of Kalshi's
  emergency injunction motion against Utah** (Pew Research, Sept 23, 2026, on doubled May-July trading
  volume driven by sports; a fresh circuit-level prediction-market ruling) — real and current, but reads as
  more litigation/market-share tracking for idea 15's and `GAMBLING_SOCIAL_COST_PAPER`'s existing threads
  rather than a distinct new consumer-marketing mechanism.

Ideas 1-44 were not individually rechecked for fresh developments tonight beyond the flags noted above —
time went to the one in-depth check above plus the breadth-first pass across all six categories named in
tonight's task brief.

## 2026-09-25 — dedicated scouting-only run (no project-folder work this session; WebSearch only, no
WebFetch attempted tonight)

Read the README (including the full "Nightly rotation" step 3 scouting brief), the header/section scan
across all 44 prior `### N.` entries, and the 09-23/09-24 "checked and set aside" lists specifically, to
avoid re-litigating recently-ruled-out leads (Louisiana ratepayer/gas-plant cost fight, general
corporate-trust-gap trend coverage, AI-qualitative-methods tooling, Southern Spirit transmission line,
dark-patterns enforcement, MCOOL's farm-bill advance, Kalshi/Tenth Circuit litigation tracking, and — per
explicit task instruction — Sen. Curtis's Sept 21 Trump Jr./Kalshi-Polymarket subpoena call, not
re-litigated). Searched breadth-first across all ten adjacency categories named in this session's task
brief (consumer/marketing behavior, tariffs, AI-augmented qualitative methods, Louisiana energy/
infrastructure, data centers, gambling/prediction markets, meat supply chain, ALPR/surveillance cameras,
carbon capture, SpaceX/aerospace siting), then went deep on the two strongest-looking candidates that
surfaced.

**No new idea is being logged tonight.** This is a reasoned negative result after real search effort, not
a skipped task — every lead checked either duplicated an already-logged mechanism, was refresh/corpus
material for an already-active project, or was directly saturated by a specific piece of existing academic
literature found on inspection. Detail on the two leads checked in real depth, plus the rest as brief flags,
below.

### Checked in real depth, set aside — McCormick/Cholula "quiet reformulation" class action (undisclosed
ingredient substitution behind an unchanged "Original" claim, post-acquisition)
Real and fresh: on August 10, 2026, New York resident LaTonya Wright filed a class action against McCormick
& Co. in the U.S. District Court for the Eastern District of New York, alleging McCormick quietly
reformulated Cholula Original Hot Sauce after its 2020 acquisition of the brand — replacing vinegar with
acetic acid and raising the xanthan-gum ratio — while continuing to sell it as "Original" at an unchanged
premium price (confirmed via classaction.org, Law360, and topclassactions.com, all independently reporting
the same filing, date, and ingredient-substitution allegations; not independently WebFetched tonight). This
looked initially like a clean antecedent → mediator → outcome candidate — disclosure of a post-acquisition,
cost-driven recipe change concealed behind unchanged heritage/"Original" branding, mediator: brand-
authenticity-betrayal or nostalgia-violation (distinct from generic shrinkflation, which this file already
checked and set aside twice — 2026-08-29 on cocoa/chocolate, 2026-09-21 on Connecticut's stalled
disclosure bill), outcome: brand trust, purchase intention, willingness to pay premium — and it sits inside
a real, larger 2026 wave (trade coverage cites ~32-45 food/beverage labeling class actions filed per month
in 2026). **Set aside anyway, after a direct saturation check**: a 2026 *Journal of Consumer Research*
advance article, "Skimpflation Penalty: Decreases in Product Quality Trigger Stronger Consumer Reactions
than Decreases in Size or Increases in Price" (academic.oup.com/jcr), tests exactly this mechanism —
consumer reactions to quality/ingredient reduction vs. size reduction vs. price increases — in a top
marketing journal already this year. A narrower angle (does disclosure that the change followed a
conglomerate *acquisition* specifically, versus an unattributed formula change, add a distinct betrayal
effect beyond generic skimpflation) might still be defensible, but it reads as a moderator-level refinement
of an already-published mechanism rather than a fresh gap, and doesn't clear this file's bar on its own.
Flagging the JCR paper itself as a useful citation for whoever eventually works a shrinkflation/skimpflation
angle, not logging Cholula as a new numbered idea.

### Checked in real depth, set aside — New York's Sept 24, 2026 suit against Polymarket ("illegal,
unlicensed gambling operation")
Real and same-day fresh: NY AG Letitia James and Gov. Hochul sued QCX LLC d/b/a Polymarket U.S. in Manhattan
state court on Sept 24, alleging unlicensed gambling, underage access, and citing Polymarket's own ad
copy ("BAD NEWS (For sportsbooks): Polymarket is coming home to the US... TRADE EVERY FOOTBALL GAME IN ALL
50 STATES") as evidence it knowingly operates as a sports-betting product; Polymarket removed the case to
federal court and countersued James and the state Gaming Commission same day (confirmed via CNBC, Al
Jazeera, and Covers.com, cross-corroborating). This is the fourth prediction-market platform NY has sued,
two months after its Kalshi suit. On inspection this is the same regulatory-classification-loophole
mechanism this file's idea 15 (logged 2026-08-27, moderate-high confidence) already covers in full —
a platform's own ad copy now being read back against it in
litigation is a sharper instance of exactly the "financial/event contract" vs. "sports betting" framing
question idea 15 already proposes to test, not a distinct mechanism. Flagging as a strong, very current
stimulus-material lead for whoever eventually builds idea 15's Study 1 corpus (the ad copy quoted directly
in the complaint is close to ready-made vignette material), not logging as a separate idea. Also surfaced
in the same search: a smaller, harder-to-verify trade item (a Substack post, not independently corroborated
tonight) claiming legacy sportsbooks were forced by state AGs to stop labeling bonus bets "free," while
prediction-market platforms haven't adopted the same restraint — the same idea-15 mechanism again, not a
new one, and not independently confirmed enough to add as a citable fact.

### Checked, no fresh anchor found (or already covered/corpus material) — set aside without a full write-up:
- **ONE Nuclear's Project Amberjack (1GW small-modular-reactor campus) and Project Cayman (2.88GW gas-plant-
  plus-BESS) near Starbase Louisiana, Vermilion Parish** — real, dated (community outreach meetings running
  Sept-Dec 2026, per Rigzone/DCD/American Press), and Louisiana-specific, but this is corpus-extension
  material for `DATA_CENTER_PAPER` (idea 5's nuclear-fuel-cycle-buildout thread) and geographically
  overlaps `SPACEX_LOUISIANA_PAPER`'s own Vermilion Parish corpus, not a distinct new mechanism — flagging
  for whoever next works either project directly.
- **Tallahassee City Commission's immediate suspension of both its Flock Safety and Motorola ALPR
  contracts (Sept 2026)** — real and dated, but the same vendor-efficacy-claim-spin/contract-renewal-wave
  mechanism idea 44 (logged 2026-09-22) already covers; a two-vendor simultaneous suspension is a sharper
  instance, not a different mechanism. Corpus material for `FLOCK_CAMERAS_PAPER` or idea 44, not a new
  stream.
- **USDA's "Product of USA" labeling rule (effective Jan 1, 2026) and the related Taylor v. JBS/Tyson/
  Cargill/National Beef antitrust-labeling suit (Eighth Circuit oral arguments held Feb 2026)** — real and
  live, but a direct-text search of `MEAT_SUPPLY_CHAIN_PAPER`'s own notes/evidence-table files confirmed
  this is already tracked in that project's COOL/transparency corpus, not an unlogged gap.
- **FTC's 2026 Consumer Review Rule (fake reviews/testimonials) enforcement ramp-up** (warning letters to
  10 companies Dec 2025, a May 2026 FTC/Illinois suit and July 2026 consent order against Premium Home
  Service) — real and current, but the rule itself is nearly two years old (finalized Aug 2024) and this
  reads as routine enforcement of an already-mature disclosure regime rather than a fresh, undupped
  consumer-marketing-behavior gap.
- **A broader University of Pennsylvania poll finding 61% of Americans now oppose new data centers in their
  community (up 12 points), cited in Sept 21, 2026 Bloomberg coverage of $68B in Q2 2026 project
  disruptions** — real and useful, but background trend data for `DATA_CENTER_LEGITIMACY_PAPER`'s existing
  benefit-burden-asymmetry construct, not a new stream.
- **Rocket-launch-site opposition litigation outside SpaceX/Louisiana** (an 80-plaintiff South Texas
  homeowner property-damage suit against SpaceX at Boca Chica, an FWS/SpaceX Laguna Atascosa land-swap
  challenge, and Australia's Whalers Way launch-site opposition) — real, but each is either more Boca Chica
  comparison-case material `SPACEX_LOUISIANA_PAPER` already draws on, or too geographically remote
  (Australia) to anchor a Louisiana-adjacent U.S. marketing study.
- **AI-research-integrity retractions for undisclosed generative-AI use** (a June 2026 *Journal of Value
  and Health* retraction, ICMJE/Nature AI-disclosure-policy tightening) — real and current, useful as
  methods-section background for this repo's own AI-assisted-thematic-analysis disclosure practice, but
  not a live company-to-consumer marketing controversy of the kind this file's entries are built around.

Ideas 1-44 were not individually rechecked for fresh developments tonight beyond the flags noted above —
time went to the two in-depth checks above plus the breadth-first pass across all ten categories named in
tonight's task brief.

## 2026-09-26 — dedicated scouting-only run (WebSearch and WebFetch this session; WebFetch worked cleanly
against ehn.org, used to directly correct a stale WebSearch-summary date error below)

Read the README (including the full "Nightly rotation" step 3 scouting brief and "Working conventions"),
the header/section scan across all 44 prior `### N.` entries, and a close read of the 09-20/09-23/09-24/
09-25 "checked and set aside" lists specifically, to avoid re-litigating recently-ruled-out leads
(data-center water disclosure, tariff-exempt beef, gambling-platform litigation tracking, Louisiana AI
legislation, electronic shelf labels, PBM litigation, the Curtis/Trump Jr. Kalshi-Polymarket subpoena
call, McCormick/Cholula shrinkflation, and NY v. Polymarket). Also briefly checked
`DATA_CENTER_LEGITIMACY_PAPER/CLAUDE.md` and `GAMBLING_SOCIAL_COST_PAPER`'s folder listing directly (not
just the root README's paragraph) to make sure both newer papers' actual scope was accounted for before
ruling candidates in or out. Searched breadth-first across a wide set of adjacency categories: tariffs/
trade litigation, Louisiana data centers (plus the national moratorium wave as potential Tier-2/
transferability material), Flock/ALPR, gambling/prediction markets, CCS, meat supply chain/COOL, SpaceX
Louisiana (including the coastal-wetlands/migratory-bird angle), Louisiana insurance, AI companion
chatbots, buy-now-pay-later, self-checkout AI loss-prevention, grocery/surveillance pricing, ticketing
dynamic pricing, deepfake celebrity-endorsement scam ads, Louisiana seafood-labeling enforcement, and
Louisiana chemical-plant/environmental-justice litigation.

**No new idea is being logged tonight.** This is a reasoned negative result after real search depth
across roughly fifteen categories, not a skipped task. Every lead checked fell into one of four buckets:
(a) corpus-refresh material for an already-active project; (b) the same mechanism as an already-logged
idea, arriving via a new but non-differentiating fact; (c) too saturated by existing academic literature
or too mature/settled a regulatory fight to read as a fresh gap; or (d) a WebSearch-summary date error
that evaporated on direct verification. Detail, so the next session doesn't have to re-check the same
ground:

- **A WebSearch summary claimed a "September 17, 2026" Baton Rouge court ruling overturning all 14 air
  permits for Formosa Plastics' St. James Parish complex.** Checked directly because if real this would
  have been a major, dated escalation of this file's idea 12 (St. James Parish "Cancer Alley" zoning
  suit, logged 2026-08-24) or a fresh Louisiana environmental-justice hook in its own right. **The date
  was wrong** — direct WebFetch of an EHN.org article the search cited found no such ruling, and a
  follow-up WebSearch traced the actual sequence: District Judge Trudy White voided Formosa's LDEQ air
  permits on September 14, **2022**; Louisiana's First Circuit Court of Appeals reversed that ruling and
  reinstated the permits on January 19, **2024**. No September 2026 permit ruling exists. Flagging this
  explicitly as a caught fabricated-date error, per the standing rule to verify rather than take a
  search summary's word for it — the same category of mistake this file's 09-20 entry caught on HB 425's
  status (an AI summary states something confidently and wrong; only a primary-source fetch catches it).
- **Nationwide data-center moratorium wave** (Buffalo, Salem OR, Galesburg IL, Americus GA, Fort Worth
  TX, San Francisco/Hayward all passed or advanced moratoria in August-September 2026) — real and
  dated, but this is background/transferability material for `DATA_CENTER_PAPER`'s existing multi-state
  comparative design (most of these are outside the four already-designated Tier 2 states, so not even
  corpus material yet, just confirmation the national trend is accelerating) rather than a new stream —
  flagging for whoever next works that project's boundary-condition testing, not logging here.
- **Sixth Circuit's September 25, 2026 ruling that states can regulate prediction markets (against
  Kalshi), plus New York's countersuit-and-countersued fight with Polymarket continuing to escalate**
  (Polymarket removed NY's suit to federal court and countersued the same day, per CNBC/Al Jazeera) — real
  and freshly dated, but this is litigation-tracking material for idea 15 (prediction-market regulatory-
  classification gap, logged 2026-08-27) and `GAMBLING_SOCIAL_COST_PAPER`'s own live docket-tracking
  notes, not a distinct new mechanism — the file's 09-25 entry already made the identical call on NY v.
  Polymarket specifically.
- **AI companion-chatbot regulation and litigation** (California's new child-safety chatbot laws signed
  this month, effective July 2027; Character.AI/Google's quiet wrongful-death settlements; 78 state
  bills and 58 lawsuits tracked nationally) — real, current, and superficially AI-disclosure-adjacent,
  but on inspection this is child-safety/mental-health-harm territory, not a company-to-consumer
  marketing-trust mechanism of the kind this file's entries are built around, and the space is already
  extremely crowded (dozens of bills, dozens of lawsuits, multiple law-firm trackers) well before any
  marketing-journal treatment would have a clean opening — set aside as a poor fit rather than forced
  into the already-crowded AI-ad-trust cluster (ideas 10/14/25/31/38/42/44).
- **Deepfake celebrity-endorsement scam ads** (fake Oprah/celebrity AI-video ads pushing a "LipoMax"
  supplement, Meta's own Feb 2026 lawsuit against scam-ad networks, 45,000+ deceptive campaigns removed
  in 2026) — real and dated, but this is outright fraud/impersonation by anonymous scam networks, not a
  named company's own marketing claim or disclosure choice — a materially different actor and mechanism
  than every antecedent this file's AI-ad-trust cluster tests (which are all about a real company's own
  disclosed practice), and the consumer-fraud-literacy literature this would sit in is a different, more
  mature field. Set aside as a weak fit, not a fresh gap.
- **Ticketmaster/Live Nation dynamic pricing and deceptive-pricing litigation** — checked because
  StubHub's idea 43 (logged 2026-09-21) made platform-ticketing a live cluster, but everything found
  (the FTC's Sept 2025 suit, DC's $9.9M settlement, the March 2026 antitrust trial verdict) predates or
  is background to idea 43 rather than a fresh, undupped Sept 2026 development.
- **Louisiana seafood-mislabeling enforcement** (genetic testing of restaurant shrimp, House committee
  bills strengthening the state's imported-seafood-disclosure law) — real and Louisiana-specific, but
  this is the same domestic-provenance-branding/consumer-fairness mechanism idea 9 (Louisiana shrimp
  tariffs, logged 2026-08-22) already covers, just via restaurant fraud enforcement rather than the
  tariff angle — corpus-refresh material for idea 9, not a new number.
- **SpaceX Louisiana coastal-wetlands/migratory-bird opposition** (three wildlife groups' formal
  opposition to federal-review waivers, concern over bird "no-life zones" near the launch site) — real,
  dated, and a genuinely new *fact* this month, but it's environmental-review corpus material for the
  already-active `SPACEX_LOUISIANA_PAPER` (its environmental-commitment/greenwashing framing thread),
  not a distinct paper-level mechanism — flagging for whoever next works that project directly.
- Also breadth-checked and found nothing new enough to write up: Louisiana insurance news (FORTIFIED
  discount rollout and Citizens depopulation, both positive-direction market news, not a fresh opposition
  or disclosure angle); buy-now-pay-later regulation (New York's new BNPL consumer-protection law is real
  but is straightforward debt/lending-disclosure regulation with no company-specific marketing-deception
  hook yet, and no PLS-SEM antecedent-mediator gap suggested itself on inspection); self-checkout AI
  loss-prevention (industry commentary on false-positive theft flags is real but reads as a solved/
  solving operational problem in 2026 coverage, not a live consumer-facing controversy); grocery/
  surveillance-pricing (Seattle's new "Fair Pricing and Transparency" ordinance is real and dated but is
  the same disclosure/algorithmic-pricing-fairness mechanism idea 11 already covers in detail, per this
  file's own 09-20 call on electronic shelf labels).

Ideas 1-44 were not individually rechecked for fresh developments tonight beyond the flags noted above —
time went to the breadth-first pass across roughly fifteen categories and the one direct-verification
check (the Formosa permit-date error) above.

## 2026-09-27 — dedicated scouting-only run (WebSearch and WebFetch this session; WebFetch worked cleanly
against cbsnews.com, used to directly verify the settlement facts below; a WebFetch attempt against
axios.com returned a 403, so that source is cited via WebSearch snippet only)

Read the README and the header/section scan across all 44 prior `### N.` entries, plus a close read of
idea 14 (the AI Booing/AI Washing cycle) and the 09-19/09-20/09-22 "checked and set aside" AI-ad-trust
notes specifically, since tonight's strongest candidate (below) sits adjacent to that cluster and needed a
careful differentiation check before writing anything up. Also read the last five nights' entries in full
(09-20, 09-23, 09-24, 09-25, 09-26 — all logged as negative results) to avoid re-litigating anything already
ruled out: Georgia/Arizona data-center water use, tariff-exempt beef, gambling-platform litigation tracking
(NY v. Polymarket, the Sixth Circuit ruling, the Curtis/Trump Jr. subpoena call), Louisiana AI legislation
(HB 425, dead), electronic shelf labels, PBM litigation, McCormick/Cholula shrinkflation, the Formosa
permit-date fabrication, the nationwide data-center moratorium wave, AI companion-chatbot regulation,
deepfake celebrity-endorsement ads, Ticketmaster dynamic pricing, and Louisiana seafood-mislabeling
enforcement. Searched breadth-first across roughly fifteen distinct query angles spanning consumer/loyalty
marketing, tariffs, Louisiana energy/infrastructure, Flock/ALPR, gambling/prediction markets, meat supply
chain, CCS, SpaceX Louisiana, AI-augmented qualitative-research methods, home-insurance AI underwriting,
and general AI-disclosure/marketing-controversy news, before going deep on the one candidate below.

### 45. Apple's $250M "Apple Intelligence" false-advertising settlement — testing whether an AI-branded
capability promise gets a harsher expectancy-disconfirmation penalty than an equivalent conventional
feature promise (moderate-high confidence — the underlying disconfirmation-distrust model is a well-
established, decades-old paradigm, so the honest gap here is narrow and specific: it's the AI-vs-
conventional moderator test, not the mediator chain itself, that's undone; flagging that distinction
plainly rather than overselling novelty)

- **Gap/question:** In *Landsheft, et al. v. Apple Inc.* (Case No. 5:25-cv-2668, N.D. Cal.), plaintiffs
  alleged Apple advertised "Apple Intelligence" Siri features — specifically personal context awareness
  and in-app controls — in commercials and at WWDC 2024 ahead of the iPhone 16 launch, knowing it could not
  yet deliver them, generating what the complaint calls "unprecedented excitement" the company couldn't
  fulfill. Apple agreed to a $250 million settlement (no admission of wrongdoing), which counsel is calling
  "the largest false-advertising settlement in history." Confirmed via direct WebFetch of CBS News (cross-
  checked against Fox Business, Yahoo Finance, AppleInsider, and MacRumors, all independently reporting the
  same case number, dollar figure, and dates): Judge Noël Wise granted preliminary approval July 17, 2026;
  the claims portal opened September 21, 2026; the claims deadline is December 21, 2026; the final-approval
  hearing is set for February 24, 2027. Eligible class members (iPhone 15 Pro/Pro Max and any iPhone 16
  model purchased June 10, 2024–March 29, 2025 in the U.S.) can claim $25 per device, floating up to $95
  depending on total claims filed. The open marketing question: the classic expectancy-disconfirmation-
  to-distrust model (misleading claim → product failure to deliver → negative disconfirmation → generalized
  consumer distrust, with documented carryover/spillover to unrelated products and companies) is already
  well-established (Darke, Ashworth & Main 2010, *Journal of the Academy of Marketing Science* 38(3),
  347–362). What hasn't been tested: does a broken promise specifically framed as an *AI capability* —
  in the current 2026 climate of documented, fast-rising AI skepticism (a Fractl tracking study found
  consumers saying heavy AI use would decrease trust in a favorite brand roughly doubled year-over-year,
  20% in 2025 to 40% in 2026) — produce a *larger* disconfirmation-distrust effect and a wider spillover
  (to the brand's other AI claims, and to other companies' AI claims generally) than a functionally
  identical broken promise about a conventional, non-AI feature? That's a moderator test grafted onto an
  established mediator chain, not a from-scratch theory, and should be described to Britton that way.
- **Why tractable soon:** the case gives an unusually clean, massive, and currently live stimulus: a
  real, litigated, settled, dollar-quantified false-advertising case with court-documented specific unmet
  claims (not a researcher-constructed hypothetical), an active claims process generating fresh news
  coverage and social commentary through at least December 21, 2026, and a final-approval hearing not
  until February 2027 — meaning a survey fielded now captures reaction to a genuinely current, still-
  unfolding event rather than a settled and forgotten one. The 2026 AI-skepticism backdrop (the Fractl
  data above, plus a 2026 industry finding that only 27% of consumers trust brand marketing that uses AI)
  supplies a testable, dated "why now" for the moderator itself, not just the stimulus case.
- **Saturation check, done directly:** the general disconfirmation-distrust-with-spillover mechanism is
  not new (Darke et al. 2010, above) and claim-specificity effects on credibility are also already studied
  (a *Journal of Business Research*-track "double-edged effects of claim specificity in green advertising"
  paper, and a Manchester "being specific, being credible" green-advertising paper). A search for existing
  empirical work on the Apple Siri case itself, or on any direct AI-vs-conventional-claim moderator test of
  the disconfirmation model, came back empty — the closest 2026 academic hit found tonight, "The State of
  AI 2026: Exaggerated Promises and the Illusion of Innovation," is a content analysis of CES 2026 corporate
  presentations (B2B/investor-facing claims), not a consumer-level trust study and not built around this
  case. This reads as a genuine, narrow, honestly-scoped gap rather than an assumed one.
- **Honest differentiation from idea 14 (AI Washing/AI Booing, Coca-Cola's AI holiday ads):** both sit in
  this file's AI-ad-trust territory, but the antecedent and mechanism differ. Idea 14 is about a company's
  defiant *repetition* of AI-generated creative content despite public backlash (an authenticity-violation/
  insincerity mechanism, content the company chose to keep making). This idea is about a company's *product-
  capability promise* going unmet by launch (a classic misleading-claim/product-failure mechanism, not a
  choice to keep offending taste) — closer in spirit to Britton's own claim-specificity framing already used
  in `TARIFF_PAPER` and `SPACEX_LOUISIANA_PAPER` than to the disclosure/authenticity cluster (ideas 10, 25,
  31, 38, 42, 44). Britton should still expect a reviewer to ask why this isn't "just" idea 14 or "just"
  Darke et al. (2010) again, so this differentiation paragraph should travel with the idea if pursued.
- **Rough method sketch:** fits the antecedent → mediator → outcome template, extending Darke et al.'s
  (2010) model with a moderator. Antecedent: a pre-purchase capability claim (vignette manipulated: AI-
  labeled feature vs. functionally identical conventional/non-AI feature) paired with claim specificity
  (specific/demoed vs. vague) and outcome (delivered on time vs. delayed/undelivered, modeled directly on
  the real Siri personal-context-awareness and in-app-controls claims). Mediators: negative expectancy
  disconfirmation and perceived deceptive intent (both already validated constructs from the 2010 paper,
  giving ready-made measures to adapt rather than build from scratch). Outcome: brand distrust, distrust
  spillover to the brand's *other* AI claims, distrust spillover to *other companies'* AI claims (a novel
  outcome measure this file's cluster hasn't tested), purchase regret, and willingness to join/support a
  future class action. Plausible moderator (beyond the AI-vs-conventional manipulation itself): general AI
  skepticism/optimism (given the documented 2025→2026 generational and overall skepticism shift) or prior
  product involvement/fandom.
- **Human-subjects flag:** Study 1 as scoped (the complaint, the settlement terms, contemporaneous ad/
  keynote coverage, and ongoing claims-process news) is public-record content analysis, no IRB concern.
  Any Study 2 vignette-survey work measuring real respondents' disconfirmation/distrust judgments is
  primary human-subjects data and would need IRB approval before proceeding — flagging per standing repo
  rule, not proceeding past the idea stage.
- **Target venue:** *Journal of the Academy of Marketing Science* (the venue that published the Darke et
  al. 2010 foundational model, and a natural home for the first moderator extension of it, though also the
  highest-scrutiny venue for exactly that reason) as lead candidate; *Journal of Consumer Marketing* (matching
  `TARIFF_PAPER`'s own target) or *Journal of Advertising* as alternates.
- Leads (WebFetch-verified: CBS News; WebSearch-sourced, not independently fetched, for the rest):
  [CBS News — Apple settlement offers eligible iPhone owners up to $95. Here is how to file a claim (direct
  fetch)](https://www.cbsnews.com/news/apple-settlement-iphone-siri-claim/), [Fox Business — Apple's $250M
  Siri class action settlement opens claims for iPhone users](https://www.foxbusiness.com/technology/apple-settlement-could-mean-payout-some-iphone-owners),
  [AppleInsider — Claim your $25 in Apple's $250 million settlement over delayed Siri features](https://appleinsider.com/articles/26/09/21/claim-your-25-in-apples-250-million-settlement-over-delayed-siri-features),
  [MacRumors — Siri AI Settlement Website Now Live: Apple to Pay Some iPhone Owners](https://www.macrumors.com/2026/09/20/siri-ai-settlement-website-now-live/),
  [classaction.org — $250M iPhone Settlement Proposed in Apple Lawsuit Over Allegedly Misrepresented AI
  Features](https://www.classaction.org/news/250m-iphone-16-settlement-resolves-apple-lawsuit-over-allegedly-misrepresented-ai-features),
  [phonearena.com — Furious iPhone users sue Apple for false advertising of AI capabilities](https://www.phonearena.com/news/furious-iphone-users-sue-apple-for-false-advertising-of-ai-capabilities_id168753),
  [Springer/JAMS — Darke, Ashworth & Main (2010), "Great expectations and broken promises: misleading
  claims, product failure, expectancy disconfirmation and consumer distrust"](https://link.springer.com/article/10.1007/s11747-009-0168-7),
  [ResearchGate — "The State of AI 2026: Exaggerated Promises and the Illusion of Innovation" (CES 2026
  content analysis, the closest 2026 academic hit, not a match)](https://www.researchgate.net/publication/399961402_The_State_of_AI_2026_Exaggerated_Promises_and_the_Illusion_of_Innovation)

Proposal only, per standing rule — nothing built, nothing committed to. This is the one new idea logged
tonight.

### Checked in real depth, set aside — DOT's airline frequent-flyer-program "deceptive practices" investigation
Checked because a 2026 wave of loyalty-program devaluations (dynamic award pricing replacing published
charts, American Airlines' Basic Economy fares no longer earning miles, Marriott Bonvoy's point value
dropping) looked like a fresh, live regulatory hook. On direct verification this fell apart as a "live in
2026" story: the DOT investigation was actually launched by Secretary Pete Buttigieg in **September 2024**
(confirmed via direct WebFetch of a Regulatory Review article), not 2026, and search results plus a May
2025 Senate Appropriations exchange between Sen. Durbin and current Secretary Sean Duffy indicate the
inquiry has stalled/been deprioritized under the current administration rather than producing any 2026
action. The underlying devaluation-wave facts are real and current, and the psychological mechanism
(psychological-contract-breach/betrayal from a company unilaterally devaluing something consumers treat as
quasi-currency) is a live area — but a direct saturation check found it's already a fairly mature one:
Montgomery (2018, *Journal of Consumer Psychology*) on psychological contract breach in committed brand
relationships, a 2025 ScienceDirect paper distinguishing functional vs. ethical brand-transgression
mechanisms, and 2024's "Betrayed by the favorite brand" brand-shame paper (*European Journal of Marketing*)
all cover closely adjacent ground, and none of tonight's search turned up a specific loyalty-program-
devaluation wrinkle sharp enough to clear that existing literature. Set aside rather than forced; flagging
the stalled-DOT-investigation correction so a future session doesn't repeat the "assume 2024 Biden-era news
is live 2026 news" error this file's 09-20 (HB 425) and 09-26 (Formosa permit date) entries already caught
in other forms.

### Checked, no fresh anchor found (or already covered/corpus material) — set aside without a full write-up:
- **Schumer's "Family Grocery and Farmer Relief Act"** (proposed legislation requiring large meatpackers to
  focus on a single protein sector rather than operate across beef/pork/poultry) — real and current, but
  this is a structural-remedy escalation of the same meatpacking-concentration narrative
  `MEAT_SUPPLY_CHAIN_PAPER` already tracks, corpus material for that active project rather than a new stream.
- **Florida's new restaurant "operations charge" disclosure law (SB 606, effective July 1, 2026)** — real
  and dated, but no Louisiana-specific instance found tonight, and this is the same junk-fee/price-
  disclosure mechanism idea 11 already covers in detail (per this file's own 09-20/09-26 calls on
  electronic shelf labels and grocery surveillance pricing) — not a distinct new mechanism.
- **AI-driven home-insurance claims-denial algorithms** ("algorithmic bad faith" litigation, a 12-state AI
  Systems Evaluation Tool pilot expected nationwide by November 2026) — real and current, and Louisiana's
  own insurance crisis is an active adjacency, but on inspection this reads as healthcare-AI-claims-denial
  litigation (UnitedHealth-style) migrating into home insurance generally, with no Louisiana-specific
  instance found tonight and no clear company-to-consumer marketing-claim antecedent (it's an internal
  claims-processing practice, not an advertised claim) — a weaker fit than idea 24's existing premium-
  transparency angle, set aside rather than forced.
- **Mississippi River saltwater intrusion, third consecutive low-flow year** — checked as a possible fresh
  Louisiana infrastructure angle, but as of tonight New Orleans water intakes remain unaffected (the 2023
  Corps of Engineers underwater sill is holding), so there's no active consumer-facing event to anchor a
  study on right now, just a background risk — not tractable tonight.
- **EV federal tax-credit expiration and dealership urgency marketing** — real, but the credit itself
  expired September 30, 2025, and 2026 coverage is entirely about the sales-decline aftermath, not a fresh
  regulatory or disclosure event; also a well-trodden scarcity/urgency-marketing literature.
- Also breadth-checked and found nothing new enough to write up: Flock/ALPR news (an active but familiar
  wave of contract terminations — Chandler and Surprise, AZ; a Senate hearing on Indianapolis-officer
  misuse — all corpus material for `FLOCK_CAMERAS_PAPER`/idea 44, not a new mechanism); Kalshi/Polymarket
  (NY's suit and countersuit continuing to escalate, already covered by idea 15's and 09-25/09-26's notes);
  Louisiana CCS (a healthy, growing sector per 2026-session coverage, no fresh controversy beyond what
  `CCS_PAPER` already tracks); SpaceX Louisiana (no fresh September development beyond what
  `SPACEX_LOUISIANA_PAPER`'s own notes already have); and AI-augmented qualitative-research-methods tooling
  (a new GAATA-framework paper, more vendor-tool roundups — literature-refresh material, not a live
  controversy).

Ideas 1-44 were not individually rechecked for fresh developments tonight beyond the flags noted above —
time went to the one new-idea search and its saturation/verification work, the DOT/loyalty-program check,
and the breadth-first pass across the remaining categories above.

## 2026-09-28 — dedicated scouting-only run (WebSearch this session; one WebFetch, against gizmodo.com, used
to directly date-check the Salesforce Agentforce lead below; no other project-folder work this session)

Read the README (including the full "Nightly rotation" step 3 scouting brief and "Who Britton is" section)
and the header/section scan across all 45 prior `### N.` entries, plus a close read of the last three nights
in full (09-26, 09-27, and 09-25's "checked and set aside" lists) to avoid re-litigating anything already
ruled out: data-center water/moratorium coverage, tariff-exempt beef, MCOOL's farm-bill advance, gambling-
platform litigation tracking (NY v. Polymarket, the Sixth Circuit ruling, the Curtis/Trump Jr. subpoena
call), Louisiana AI legislation (HB 425, dead), electronic shelf labels, PBM litigation, McCormick/Cholula
shrinkflation (saturated by a 2026 JCR "skimpflation" paper), the Formosa permit-date fabrication, AI
companion-chatbot regulation, deepfake celebrity-endorsement ads, Ticketmaster dynamic pricing, Louisiana
seafood-mislabeling enforcement, and the DOT airline-loyalty investigation (stalled since 2024). Searched
breadth-first across roughly twenty distinct query angles: FTC/state-AG consumer-protection actions,
tariff/trade policy (the new US-China reciprocal tariff-cut deal announced today), greenwashing settlements,
AI-capability-promise controversies (following up on idea 45's Apple Siri settlement), algorithmic-pricing/
collusion enforcement, Louisiana data centers/insurance/CCS/SpaceX news, Flock/ALPR, meat supply chain/beef
prices, livestream-shopping disclosure enforcement, and consumer boycott/backlash coverage.

**No new idea is being logged tonight.** This is a reasoned negative result after real search depth across
roughly twenty categories, not a skipped task. Every lead checked fell into one of three buckets: (a)
corpus-refresh material for an already-active project; (b) the same mechanism as an already-logged idea,
arriving via a new but non-differentiating fact; or (c) real but stale (weeks-to-months old, not a fresh
this-month hook) on direct verification. Detail, so the next session doesn't have to re-check the same
ground:

- **Salesforce Agentforce's "AI vaporware" controversy** (Bloomberg's investigation finding three marquee
  reference customers — Williams-Sonoma, Finnair, University of Chicago Medicine — had AI features shown
  live on a Salesforce conference stage that were, months later, still unconnected/"future planning only";
  CEO Marc Benioff defended it as ordinary forward-looking tech-industry marketing) looked like a strong
  companion case to idea 45 (Apple's Siri settlement) — a second, currently-circulating instance of an
  AI-capability-promise gap, this time B2B/enterprise rather than consumer. Checked in real depth and set
  aside for two reasons: (1) direct WebFetch of the Gizmodo piece repeating it confirmed the underlying
  Bloomberg investigation dates to **May 2026**, not this month — no September 2026 follow-up development
  (lawsuit, regulatory inquiry, new disclosure) was found, so it doesn't clear this file's "tractable soon,
  currently unfolding" bar the way idea 45's live claims-process does; and (2) the mechanism it would test —
  does exposure of a vendor's selectively-presented/aspirational efficacy claims erode a *third-party
  institutional buyer's* credibility and trust in that vendor's future claims — is structurally the same
  question idea 44 (Flock Safety's "11% crime drop" selective-study spin, logged 2026-09-22) already covers
  in depth, just with a SaaS/enterprise-software vendor and B2B buyers standing in for a surveillance-camera
  vendor and B2G buyers. Not a distinct gap on top of idea 44, and not fresh enough on its own; flagged here
  rather than logged as a new number.
- **FTC's $100M FleetCor/Corpay hidden-fuel-card-fee settlement** (Federal Register notice published Sept
  22, 2026, opening a comment period through Oct 22) — real and dated as a settlement, but the underlying
  case was filed in December 2019 and litigated for six years before this month's finalization; the
  allegations (unauthorized fees, unfulfilled savings claims) are the same junk-fee/deceptive-savings-claim
  mechanism idea 11 already covers, just aimed at small-business B2B customers rather than individual
  consumers. Not a fresh event or a distinct mechanism — set aside.
- **The Trump-Xi summit's US-China reciprocal tariff-cut deal** (detailed today, Sept 28 — roughly 77-1,619
  product lines getting tariffs cut toward MFN rates) — real, dated, and directly on-point for `TARIFF_PAPER`,
  but it's a live-news feed for that project's own existing scope (and a mirror-image instance of the same
  asymmetric-price-adjustment/"rockets and feathers" mechanism ideas 7 and 22 already cover — will retailers
  pass a tariff *cut* through to consumers as readily as they passed the increase through?) rather than a
  new stream. Flagging for whoever next works `TARIFF_PAPER` directly rather than logging here.
- **Tyson Foods' greenwashing settlement** (agreeing to stop "net-zero" and "climate-smart beef" claims for
  five years) — real, but the settlement itself dates to November 2025, not 2026, and it's `MEAT_SUPPLY_
  CHAIN_PAPER`-adjacent corpus material (Tyson is one of the two companies, with JBS, that produce ~50% of
  U.S. beef) rather than a new stream; also a mature, well-litigated greenwashing-claims-substantiation
  mechanism with no fresh wrinkle found tonight.
- **RealPage-style algorithmic-pricing/collusion enforcement in a genuinely new industry** — checked
  specifically since idea 29 (software/data-intermediary-mediated collusion) already flags this as worth
  watching for a fresh instantiation, but found only continued litigation-tracking on RealPage itself (DOJ
  settlement finalized November 2025) and general 2026-outlook commentary, no new industry's algorithmic-
  pricing case broke this month.
- Also breadth-checked and found nothing new enough to write up: TikTok Shop livestream-disclosure
  enforcement (search results tonight were dominated by low-quality SEO/content-farm sites, not primary
  sources or major outlets — no verifiable fresh FTC action found); Louisiana insurance (continued
  rate-stabilization news, same positive-direction, non-opposition story this file's 09-26 entry already
  found); consumer boycott/backlash coverage (People's Union USA's September Amazon/PepsiCo boycott,
  Neutrogena backlash) — real but diffuse political-consumer-activism territory with no dated regulatory/
  legal hook or clear antecedent-mediator-outcome mechanism distinct from existing literature; Louisiana
  CCS (continued ExxonMobil buildout and NGO-oversight friction, no fresh controversy beyond what `CCS_PAPER`
  tracks); SpaceX Louisiana (a community meeting this week on road/environmental/vibration concerns — real
  but corpus-refresh material for `SPACEX_LOUISIANA_PAPER`, not a new mechanism); and the FTC's junk-fees
  rule status (the auto-dealer CARS Rule was formally withdrawn in February 2026 after the Fifth Circuit
  struck it down — old news, and this file's idea 11/43 already track the surviving ticketing/lodging rule).

Ideas 1-45 were not individually rechecked for fresh developments tonight beyond the flags noted above —
time went to the breadth-first pass across roughly twenty categories and the one in-depth check (Salesforce
Agentforce) above.

## 2026-09-30 scouting note
No new idea logged. Only one light check run (consumer/retailer tariff-messaging surveys); results were
industry surveys (KPMG, Simon-Kucher, Numerator) that belong to TARIFF_PAPER's introduction motivation,
not a new stream. Ideas 1-45 not rechecked.

## 2026-10-01 scouting note
No new idea logged. One lead worth a look for DATA_CENTER_PAPER rather than a new stream: municipal-run
opposition measurement (Charlotte's city/WRI study and 78% resident-opposition survey, Sept 2026; unverified
snippet level) — see `DATA_CENTER_PAPER/notes/2026-10-01-search-level-recheck-charlotte-study-xai.md`.
Ideas 1-45 not rechecked.

## 2026-10-02 scouting note
No new idea logged. The only fresh signal found was a continuing municipal Flock rejection wave (Newburgh NY, Liberty Hill TX, Monroe OH, plus a Marin County CA data-sharing violation) — corpus material for `FLOCK_CAMERAS_PAPER` (rows #59-62), not a new stream. One framing worth noting for that paper: several councils cite *other places'* incidents (e.g., Newburgh citing a Texas abortion search) rather than a local audit, which fits the policy-diffusion literature already being added there. Ideas 1-45 not rechecked.

## 2026-10-03 scouting note
No new idea logged. Time went to the Tariff JCM deadline question. Ideas 1-45 not rechecked.

## 2026-10-04 scouting note
No new idea logged. Only Flock-related follow-up searches ran (Lansing, Denver, Monroe); all are corpus material for `FLOCK_CAMERAS_PAPER`. One framing worth noting: Lansing shows a council that can only *ask* the executive to cancel a vendor contract (non-binding resolution) — a council-vs-executive governance variant for the Flock paper. Ideas 1-45 not rechecked.

## 2026-10-05 scouting note
No new standalone idea. One addition to idea 7 (tariff-surcharge non-reversal): there is live state/federal legislation
that would *mandate* tariff-cost labels — Massachusetts H.5036 (read from the legislature's PDF: vehicle "tariff cost
estimate" labels, AG enforcement, up to $1,000/vehicle, plus a retail chapter whose operative text I did not read; a
filed bill, not law) and, at snippet level only, NJ and the federal Truth in Tariffs Act (H.R. 3306). Gap: no experiment
compares mandated itemized tariff labels against voluntary surcharge lines on blame and purchase intent. Method: 2x2
(label mandated/voluntary × amount shown/not) vignette PLS-SEM; venue: Journal of Public Policy & Marketing. Leads in
`TARIFF_PAPER/04_DATA/candidate_leads.csv`. SpaceX Louisiana search returned only the Aug 2026 announcement coverage,
nothing new. Ideas 1-45 not rechecked.

## 2026-10-06 scouting note
No new standalone idea. One search on consumer valuation of "Product of USA" beef labels returned the USDA/FSIS 2022 consumer-comprehension and willingness-to-pay report (search snippet only: ~16% understood the claim correctly; $1.15/lb WTP premium for born-raised-slaughtered-processed ground beef). That is background for MEAT_SUPPLY_CHAIN_PAPER's COO-disclosure angle; I did not check whether `LITERATURE/Consumer_Marketing_Literature_Scan_2026-09-15.md` already covers it. Ideas 1-45 not rechecked.

## 2026-10-07 scouting note
No new standalone idea. Two searches. (1) A tariff-surcharge/blame-attribution query returned only the Columbia Business School (Bernstein Center) study already logged on 2026-09-26 (search-summary level; live pages 403 again) plus the older surcharge-blame paper in *Journal of Service Research* (Maastricht/Penn State listings, 2018). Nothing newer. (2) A search for Campbell (2007) scale wording returned only bibliographic hits, no item text, so that reference gap stays open. Ideas 1-45 not rechecked.

## 2026-10-08 scouting note
No new standalone idea. Related to the SpaceX line: the "claim specificity" literature is now attracting low-quality review papers (a 2026 "systematic review" of green-claim specificity is indexed in a dentistry journal), which supports the earlier finding that a clean peer-reviewed synthesis for infrastructure/economic-benefit claims does not exist yet. Gap restated: no study tests whether specific vs. vague economic-benefit claims (jobs, PILOT payments) change local opposition to siting. Method: Study 1 AI-thematic analysis of the SpaceX/Boca Chica corpus, then a vignette PLS-SEM study. Venue: Journal of Public Policy & Marketing. Tariff JCM CFP re-searched: only the aggregator source again (Aug 15 open / Oct 15 deadline).

## 2026-10-09 scouting note
No new standalone idea. One CO2-pipeline litigation search (Summit Carbon, Iowa/ND/SD) surfaced only 2025-26 items already adjacent to CCS_PAPER; logged as leads in `CCS_PAPER/04_DATA/`. Ideas 1-45 not rechecked.

## 2026-10-10 scouting note
One addition to the Flock line (not a new standalone idea): the municipal rejection wave now has enough variation in *removal mode* and *outcome* to support a small comparative piece. Gap: no study compares councils that terminate, merely stop using ("cover the cameras", South Lyon MI), or refuse to terminate and send it to voters (Kyle TX, 2027 ballot; snippet-level, fetch 403). Method: Study 1 AI-thematic comparison across those three outcomes using the existing corpus (65 artifacts). Venue: Government Information Quarterly or Public Administration Review. Also noted: the Institute for Justice cancellation database and the Houston Chronicle Texas vote map are ready-made bulk sources for completing the corpus. JCM tariff CFP re-searched once more: nothing found. Ideas 1-45 not rechecked.

## 2026-10-12 scouting note
One addition to the Meat line (not a new standalone idea): Proclamation 11059 builds a 25%-discount pass-through condition into trade policy itself (USDA/USTR must monitor it; the President may end the action if ground beef prices do not fall). That makes a ready-made, dated test of whether import-cost relief reaches shoppers, and a "who gets credit/blame for beef prices" question for Study 2 framing. Gap: no consumer study of attribution when government announces import relief vs. when prices do not move. Method: vignette with announced relief ± observed price, PLS-SEM; venue: Journal of Public Policy & Marketing. Primary text noted in `MEAT_SUPPLY_CHAIN_PAPER/NOTES/2026-10-12-...`. Ideas 1-45 not rechecked.

## 2026-10-13 scouting note
One addition to the Flock line (not a new standalone idea). The Houston Chronicle Texas map plus search results show a mechanism the municipal-wave framing misses: Gov. Abbott's 2026-08-27 pause on state-agency Flock spending (search-summary level) sits on top of a state-grant program that funded at least 3,200 cameras since 2023 (corpus #26). Several Texas "pauses" (Dallas's 321 state-funded readers, El Paso, Elgin) follow the funding signal rather than resident opposition. Gap: nobody has separated bottom-up rejection (council votes after public comment) from top-down fiscal withdrawal in the same state. Method sketch: code the 18 new Texas leads (F010-F027) by trigger (public comment, sheriff request, state funding, misuse scandal) and compare timing against the 08-27 order; fits the existing Flock paper as a boundary-condition section, not a separate paper. Venue unchanged (Government Information Quarterly). Ideas 1-45 not rechecked.

## 2026-10-14 — "Pause" vs "moratorium" framing in data-center governance
- **Gap:** Loudoun's county attorney reportedly said a moratorium is not legal, so the Board calls its action a "pause." Press uses both words. Does the label shift public/media legitimacy framing?
- **Why tractable:** public-record corpus already exists (DATA_CENTER_PAPER corpus has many LOCAL_POLICY cases).
- **Method sketch:** code corpus entries for label used by officials vs press; compare with outcome (extended, lapsed, litigated).
- **Venue:** Public Administration Review or Journal of Public Policy & Marketing. Scouting only; needs Britton's greenlight. (Search-level only; Loudoun legal-opinion claim from one search summary.)

## 2026-10-15 — Pre-emptive moratorium rejection (Louisiana parishes)
- **Gap:** Most data-center pause literature/cases involve a live project. St. Charles Parish (LA) rejected a moratorium 5-3 with no project pending, on a "closed for business" argument vs. a "no regulations in place" argument. Does the absence of a concrete project change which legitimacy frames win?
- **Why tractable:** public council records and local news; Louisiana is the Tier 1 case already in the Data Center paper.
- **Method sketch:** collect Louisiana parish/municipal votes on pauses (passed and rejected), code arguments as economic-signal vs. protective-regulation; compare pre-emptive vs. project-triggered.
- **Venue:** Public Administration Review or Journal of Public Policy & Marketing. Scouting only; needs Britton's greenlight. Based on one fetched article.

## 2026-10-16 scouting note
No new standalone idea. Tariff line: the JCM special issue's theme list pairs tariffs with inflation, climate and wars as "external shocks," so a tariff paper there is competing with other shock framings; if the Oct 15 window was missed, other 2026-27 outlets for tariff-messaging work are worth scouting. Ideas 1-45 not rechecked.

## 2026-10-17 scouting note
No new standalone idea. Data Center line: Charlotte's extension vote is now reported for Oct 26 with an 11-month proposal (search level). If it passes, Charlotte gives a clean "pause renewed after study" case to pair with Loudoun's Oct 20 vote for the pause-vs-moratorium framing idea (2026-10-14). Ideas 1-46 not rechecked.

## 2026-10-18 scouting note
No new standalone idea. Flock line: this week's wave splits by who gave the reason. Midland TX ended on cost (a $225k year-two bill), Milford MI's police chief on vendor responsiveness, South Windsor and Cumberland on privacy and data control, and Kyle TX flipped to a suspension plus referendum after earlier voting to continue. That supports coding "stated trigger" by speaker (council, police, residents) and not only by outcome. Tariff line: Gladstone and Bellezza's itemized-tariff experiments (Columbia, unverified, see TARIFF_PAPER note) overlap with Study 2 framing; worth checking before Study 2 is designed. Ideas 1-46 not rechecked.

## 2026-10-19 scouting note
No new standalone idea. Observation for the Flock line: Denver (Feb 2026) is a vendor-switch case (Flock to Axon), distinct from removal or suspension. It suggests an outcome category in Study 1: "ALPR continues under a different vendor." Not yet verified beyond a search summary.

## 2026-10-20 — Price-transmission natural experiment: tariff-free beef quota (Proclamation 11059) and retail prices
- **Gap/question:** When import policy cuts input costs (in-quota expansion), do retail prices follow, and do consumers attribute price fairness to retailers, packers, or government?
- **Why tractable soon:** BLS average-price series are public monthly (Sep 2026 retail ground beef fell only ~1.9% vs a much larger import-trimmings price drop); a few more months give a usable before/after.
- **Method sketch:** Public price series (BLS/USDA ERS) plus thematic analysis of news/commentary attributing blame; later a PLS-SEM attribution study.
- **Venue:** Journal of Public Policy & Marketing or Journal of Consumer Affairs. Scouting only; folds into MEAT_SUPPLY_CHAIN_PAPER if Britton prefers.

## 2026-10-21 scouting note
No new standalone idea. Flock line: Newburgh (failed cancellation, no termination clause, state grant funding, ~$400k exit cost) and Liberty Hill (7-0 removal) bracket the outcome space. Contract lock-in and grant funding look like a testable barrier variable for "why some councils can't exit," worth an explicit code in Study 1. Search/one-fetch level only.

## 2026-10-22 scouting note
No new standalone idea. Data Center line: Loudoun's deferral from Oct 20 to Nov 17 (county release) adds a "pause delayed pending legal review" state; County Attorney's view that a moratorium is not allowed in Virginia but a pause on applications is makes Loudoun a clean case for the pause-vs-moratorium framing idea (2026-10-14). The xAI case shows a federal party seeking to end a citizen Clean Air Act suit and losing at the district level; possible legitimacy-contest angle, but legal-process heavy and outside marketing venues. Ideas 1-47 not rechecked.

## 2026-10-23 scouting note
No new standalone idea. CCS line: Couser v. Shelby County (8th Cir. 2025, cert denied 2026-01-12) shows county pipeline ordinances are preempted by federal and Iowa law, so "local control" claims in CO2-pipeline discourse are legally weak; a possible Study 1 code ("local-control claim vs. preemption reality"). Tariff line: industry surveys (Morning Consult, CivicScience) suggest upfront messaging beats receipt line items; background only, unverified. Ideas 1-47 not rechecked.

## 2026-10-24 scouting note
No new standalone idea. Meat line: the Hormel pork CIIPP settlement is about $2.4M (secondary-fetched), so settlement dollars are tiny against pork-concentration rhetoric; a possible Study 1 code contrasts "scale of alleged harm in discourse" with "scale of settlements." Ideas 1-48 not rechecked.

## 2026-10-25 scouting note
No new standalone idea. Flock line: Santa Barbara ended Flock with no replacement running (Verkada delayed, possibly a year), a "gap" outcome distinct from removal or a vendor switch (Denver). Worth one Study 1 outcome code. Search-level only. Ideas 1-48 not rechecked.

## 2026-10-26 scouting note
No new standalone idea. Tariff line: Morwitz & Fitzsimons (Columbia, abstract only) show itemized tariffs raise government blame and lower fairness; that is partitioned pricing applied to tariffs. A gap that remains for us: *corporate statement framing* (not bill itemization) as the manipulation, and attribution to corporations vs government, which our Study 1 corpus can ground. Ideas 1-48 not rechecked.

## 2026-10-27 scouting note
No new standalone idea. Tariff line: industry tests (DKC via eMarketer, snippet only) suggest the message's blame target (foreign retaliation vs. worker protection) moves buyer confidence; supports coding corporate tariff statements by blame target in Study 1 and gives Study 2 a manipulation to differentiate from Morwitz & Fitzsimons' bill-itemization design. Ideas 1-48 not rechecked.

## 2026-10-28 scouting note
No new standalone idea. SpaceX line: the claim that the FAA streamlining proposal would exempt launch operators from many environmental laws circulates mostly via aggregator rewrites; if the primary Federal Register text is pulled, "regulatory-waiver claim vs. text" could be a Study 1 code. Unverified. Ideas 1-48 not rechecked.

## 2026-10-29 scouting note
No new standalone idea. Cross-line pattern: Flock outcomes (Denver vendor switch 7-6, Santa Barbara gap, Monroe removal) and Data Center outcomes (St. Charles Parish: moratorium rejected 5-3, then unanimous weak-but-real zoning rules) share a "pause vs. regulate vs. replace" structure. A possible shared Study 1 outcome code across lines: "full stop / conditional allow / substitute." Search/article level only; ideas 1-48 not rechecked.

## 2026-10-30 scouting note
No new standalone idea. Data Center line: Charlotte's unanimous 11-month extension (Oct 26) was justified by state-law limits (no downzoning) and waiting on the legislature, not by evidence of harm. That gives a Study 1 code for pause rationale: "authority gap / waiting on state" vs. "study needed" vs. "community harm." Pairs with Loudoun (Nov 17) and St. Charles. Search/fetch-summary level. Ideas 1-48 not rechecked.

## 2026-10-31 scouting note
No new standalone idea. Tariff line: the Section 301 forced-labor tariffs (argued at the CIT 9/30, 25 state AGs plus small-business importers) shift the corporate justification from "reciprocal/emergency" to "forced labor"; a possible Study 1 code is whether firms cite the legal basis when explaining price changes. Search-level only. Ideas 1-48 not rechecked.

## 2026-11-01 scouting note
No new standalone idea. Flock line: the cancellation wave now includes many small cities with near-unanimous votes (Edmonds, Flagstaff, Sheboygan) alongside split ones (Asheville 5-2, Renton 4-3). A possible Study 1 split is "unanimous exit" vs. "contested exit," plus a code for procedural triggers (Edmonds' procedural error). Tariff line: Massachusetts' disclosure bill appears parked in study, which is itself evidence for a "disclosure mandates stall" framing; unverified.

## 2026-11-02 scouting note
No new standalone idea. Tariff + CCS cross-line: both H.R. 3306 (tariff-price display) and MA H.5036 are stalled in committee, so disclosure mandates are not coming soon; "voluntary disclosure by firms" (the corporate-statement framing in Study 1) is the live variable. CCS: Summit's Iowa permit was amended in July (Dakota-approval condition dropped, construction ban kept), a clean example of regulator-set conditions shifting; a possible Study 1 code is "condition on permit" claims vs. what the order says. Search-level only. Ideas 1-48 not rechecked.

## 2026-11-03 scouting note
No new standalone idea. Tariff line: surcharge-blame work (Bambauer-Sachse & Morwitz; a blame->fairness mediation paper) suggests Study 2 can be framed as "who the firm names as responsible" (government vs. supplier vs. firm) with perceived fairness as mediator, extending partitioned-pricing research from itemized bills to narrative corporate statements. Venue unchanged (marketing regular submission, e.g., JCP/JPP&M-type outlets); method: PLS-SEM, consistent with Study 2 design. Needs Britton's read of the source papers first.

## 2026-11-04 scouting note
No new standalone idea. Tariff line: Pallas, Bolton & Lobschat (2018, J Service Research) show external-locus surcharges can make surcharge pricing beneficial while internal ones hurt, so a firm blaming government for a tariff surcharge could plausibly help it, which sits in tension with the reported Morwitz & Fitzsimons finding (blame shifts, reactions stay negative). That tension is itself a publishable question for Study 2: does narrative blame-naming differ from bill itemization? Crossref-level only. Ideas 1-48 not rechecked.

## 2026-11-05 scouting note
No new standalone idea. Flock line: Manvel (mayor reversed after his own resident poll, 66% to discontinue) and Kendall (sheriff asked for "one more year to prove effectiveness," commissioners refused) show two distinct exit triggers: public-poll reversal and failed effectiveness defense. A possible Study 1 code split is "legitimacy-withdrawal by poll" vs. "performance-claim rejected." Target venue stays Government Information Quarterly.

## 2026-11-06 scouting note
No new standalone idea. Data-center line: the Oct 30 NAACP v. xAI ruling (citizen-suit standing upheld, mobile-source permit exemption rejected) plus the parallel MDEQ permit hearing (Nov 9) is a clean case of the same facility fought in two venues at once (federal court vs state regulator). Possible Tier 2 Mississippi comparison for the Data Center paper's venue/forum-shopping angle; flag for Britton, no corpus started.

## 2026-11-07 scouting note
No new standalone idea. Tariff line: a reported CIT ruling against a Section 122 global tariff (unverified, T013) would be another "legal status of the tariff changes mid-study" risk for Study 2 vignettes: stimuli naming a specific tariff authority could go stale. Consider keeping vignette wording generic about legal basis. Search-level only. Ideas 1-48 not rechecked.

## 2026-11-08 scouting note
No new standalone idea. Flock line methodological lesson: a search-summary "5-2 vote" (Santa Barbara) turned out to be a no-vote direction to staff when the primary articles were read. For any "exit" coding, separate "formal vote," "council direction," and "staff recommendation" as distinct decision types, since secondary summaries blur them.

## 2026-11-09 scouting note
**Idea: fairness of "cost-response" tactics when blame is attributable (tariffs/imports/shrinkflation).** Gap: shrinkflation-aversion work (Evangelidis, "Shrinkflation Aversion," fairness of size cuts vs equivalent price hikes) does not test whether an *externally attributable cause* (tariff, import quota) changes fairness judgments or blame, which links Britton's Tariff paper to the Meat paper's price-fairness attribution thread. Tractable: short vignette experiment (2x2 tactic x attribution) with PLS-SEM mediation via perceived fairness and trust. Method: online panel, Study 1 can reuse tariff-messaging corpus. Venue: Journal of Consumer Affairs, Journal of Public Policy & Marketing. Unverified: a blog cites Janssen & Kasinger (Marketing Science 2026) on shrinkflation; I could not confirm it from a primary source. Morning Consult/Omnisend items are vendor surveys only, not citable evidence.

## 2026-11-10 scouting note
No new standalone idea. SpaceX line: search summaries disagree on basic project figures (site acreage 125k vs ~136k vs 50.5k ha), which is itself a Study 1 point: if corpus texts restate the same claim with different numbers, "claim specificity" should be coded from the source's own wording, not normalized. Treat acreage/jobs as per-source variables.

## 2026-11-11 scouting note
No new standalone idea. Tariff line: if attribution moves blame but not fairness (the Morwitz & Fitzsimons pattern as described), a methods-oriented paper could separate "blame shift" from "reaction shift" across disclosure formats (itemized line vs. narrative vs. silent). Same Study 2 design with blame as a measured mediator; target JCM/Journal of Business Research-type outlet. Unverified; depends on reading their working paper if it surfaces.

## 2026-11-12 scouting note
No new standalone idea tonight. Method spin-off candidate from the Tariff instrument audit: a measurement-focused short paper on a validated "price-increase blame allocation" scale (firm vs. government vs. market) — the pricing literature uses ad hoc locus items while attribution psychology has CDSII (McAuley, Duncan & Russell 1992) designed for achievement outcomes. Gap: no consumer-pricing adaptation located (not searched systematically). Tractable: Study 2 data would supply a first validation sample. Method: adapt CDSII locus/controllability items, test with PLS-SEM measurement checks per the shared checklist. Venue: Journal of Business Research or Marketing Letters (plausible, unchecked). Flag only; not greenlit.

## 2026-11-13 scouting note
No new standalone idea. Data-center line: the xAI case has three parallel venues (MDEQ appeal, district-court PI, Fifth Circuit), each producing different "who is responsible" framings; for Louisiana-as-anchor comparison, a regulatory-venue-by-venue frame analysis is a possible Tier 2 chapter, not a separate paper.

## 2026-11-14 scouting note
**Idea: "announced relief that doesn't reach the shelf" — consumer attribution when a government price-relief policy (beef TRQ expansion) is followed by flat retail prices.** Gap: price-fairness/attribution work covers firm-initiated increases and tariff pass-through; I found no study (search, 2026-11-14) on how consumers assign blame/credit when a *government* announces relief and prices don't move. Context: AFBF reported ground beef unchanged at 30 of 41 tracked stores after the Sept 2026 quota change (industry source; treat with caution). Tractable soon: Study 1 text corpus (news, White House fact sheets, packer/retailer statements, public comments) fits the existing AI-thematic-analysis template; Study 2 would be a vignette experiment (relief announced vs not × who is blamed for non-pass-through: packers/retailers/government). Venue candidates: Journal of Public Policy & Marketing, Journal of Consumer Affairs. Ties to the Meat paper's fact-vs-narrative gap and the Tariff blame-allocation scale idea (2026-11-12). Scouting only; Britton to greenlight.

## 2026-11-15 scouting note
**Idea: "Contested-legality tariffs": do consumers discount a firm's tariff-blame when the tariff has been ruled unlawful but is still being collected?** Gap: tariff-attribution work (and Study 2 here) treats "tariffs" as a stable external cause. Since the Feb 2026 IEEPA ruling and the May 2026 CIT Section 122 ruling (refunds only to three importers), the cause is legally contested, and refunds go to firms, not shoppers. Tractable soon: it is a small add-on to the existing Study 2 vignette platform (a legal-status manipulation: valid / ruled unlawful, under appeal / refunds to the firm), with the Block 4b locus/blame items from 11-12 as the mediator. Method: 3-cell online experiment, then a PLS-SEM check of blame to fairness to repurchase. Venue: Journal of Consumer Affairs or Journal of Public Policy & Marketing. Caveat: I did not run a literature search for prior work on legal-status cues tonight; treat novelty as unverified. Flag for Britton to greenlight, not started.

## 2026-11-16 scouting note
No new standalone idea. Observation for the beef line: the Senate "beef labeling" provision is a 180-day WTO-feasibility study mandate, not COOL reinstatement. Public discourse likely conflates the two, which fits the Meat paper's fact-vs-narrative gap (a possible Study 1 theme: "labeling promised vs labeling delivered"). Unchecked; flag only.

## 2026-11-17 scouting note
No new standalone idea. Methods note for the Tariff line: the vignettes avoid naming any tariff authority, which makes the design robust to the Section 122/IEEPA litigation. That robustness is worth stating in the paper's limitations/stimulus-design section (generic "tariffs" chosen on purpose), and it separates this study from any design that would name a specific tariff program.

## 2026-11-18 scouting note
No new standalone idea. Flock line: Coralville (Iowa AG threatened state funding unless the city dropped its no-ICE-sharing rule) shows a state actor forcing the exit, while Sierra Vista and Renton exited via staff/department action without a council vote. A Study 1 code split could separate "legislative exit," "administrative non-renewal," and "state-pressure exit." Search-level only.

## 2026-11-19 scouting note
No new standalone idea. Data Center observation: Loudoun's County Attorney said a true moratorium is not legal, so the board voted a narrower "pause on considering legislative applications" with a grid-reliability exception, while Charlotte and Boise use formal moratoria. The *form* of the pause (legally hedged vs. formal) is a codable dimension for Tier 2 cross-case comparison, and shows officials adapting their framing to legal constraints.

## 2026-11-20 scouting note
No new standalone idea. Louisiana-angle observation for the Data Center line: the Aug 2026 LPSC 3-1 vote (Lewis dissenting) to let Meta keep job-projection and load-calculation records private is a clean "information-asymmetry/legitimacy" episode. Possible short policy-marketing piece on transparency conflict in utility regulation of large-load customers, using LPSC orders, Illuminator/E&E coverage and Alliance for Affordable Energy filings as a public-record corpus (method: AI-assisted thematic analysis, same template). Venue candidates: Journal of Public Policy & Marketing, Energy Policy. Source level is search-only; not greenlit.

## 2026-11-21 scouting note
No new standalone idea. CCS observation: the pipeline fight splits into two codable legitimacy disputes: property rights (ND amalgamation / just compensation) vs. public-purpose/route viability (Iowa permit amendment, SD eminent-domain ban). A Study 1 code split on these would help the CCS theory chain, and Summit's response (re-routing to new storage states) is a "strategic repositioning" theme. Search-level only.

## 2026-11-22 scouting note
No new standalone idea. Meat/tariff observation: Brazilian beef is carved out of the July 2026 Section 301 duty while USTR rejected comments to remove it, so the beef-price-vs-tariff narrative is policy-asymmetric (beef protected from price effects, other Brazil goods not). For the Meat paper's fact-vs-narrative gap and the Tariff line, a short stimulus on "which tariffs actually reach the grocery shelf" could test whether consumers attribute beef prices to tariffs that legally exempt it. Target: Journal of Consumer Affairs / JPP&M. Flag only.

## 2026-11-23 scouting note — Tariff surcharge refund accountability
Gap: after courts ordered tariff refunds, firms that itemized tariff surcharges (e.g., Fabletics, reportedly sued) face a visible accountability test; no academic work found on consumer response to refund/non-refund of itemized surcharges. Tractable: public-record corpus (retailer statements, class-action complaints, news) + Study 2-style vignette on refund vs. keep. Method: AI-assisted thematic analysis of refund statements, then 2x2 (refund/no refund x itemized/embedded). Venue: Journal of Consumer Affairs, JPP&M, JCM. Greenlight needed from Britton; evidence so far is secondary-only.

## 2026-11-24 scouting note
No strong new idea. Observation for Flock: several exits (Englewood, Denver, Sierra Vista) are vendor switches to Axon, not ALPR exits. A "vendor-switch vs. true exit" coding distinction could separate legitimacy-driven rejection from procurement churn. Method: add one variable to the existing corpus. Venue: same as Flock paper (GIQ).

## 2026-11-25 scouting note
No new standalone idea. Data Center observation: Loudoun (executive-light, legally narrowed "pause on considering applications", 7-1-1) vs. Minneapolis (council vote-per-project requirement, vetoed by mayor as "de facto ban") show two distinct governance designs for the same demand. Possible Study 1 code: "who holds the approval gate" (legislature case-by-case vs. administrative standards). Fits the form-of-pause variable noted 11-19; Britton's call.

## 2026-11-26 scouting note
No new standalone idea. SpaceX observation: the FAA's Starbase PEIS (up to 456 launches/yr vs. 25 authorized now, ~18x) gives a rare documented scale-up at an existing site, with a dated comment window (closes 11-30). Comparing Boca Chica comment themes before/after scale-up against Louisiana's pre-approval discourse would test whether concerns shift from economic-benefit claims to lived-harm claims. Method: public-comment corpus coding; venue candidates as in SpaceX project CLAUDE.md.

## 2026-11-27 scouting note
**Idea: Does the stricter "Product of USA" definition (in force Jan 1 2026) change consumer perceived fairness and WTP, and does it matter whether the claim is voluntary vs. mandated?** Gap: the FSIS consumer valuation studies (snippet-level: WTP for the claim often not significant) pre-date the 2026 rule, and the live policy debate pits an industry-sponsored cost study (~$835M/yr beef mCOOL) against untraced advocacy polling (70-89% support). Tractable soon: the rule is new, the policy fight is live (farm bill), and the stimulus set is public. Method sketch: between-subjects vignette experiment (claim: none / voluntary strict PUSA / mandatory COOL / industry cost-framing) with PLS-SEM mediation (perceived transparency -> price fairness -> WTP), plus a small AI-assisted thematic coding of the cost-vs-support public claims. Venue: Journal of Public Policy & Marketing or Journal of Consumer Affairs. Folds naturally into MEAT_SUPPLY_CHAIN Study 2; flagged for Britton, not started. Caveat: all literature claims here are snippet-level until the FSIS PDFs are read.

## 2026-11-28 scouting note
**Idea: Blame target as a boundary condition for tariff-messaging effects.** Gap: early polls (RetailWire Aug 2026 snippet) suggest consumers blame government far more than brands (45% vs 12%), while the Columbia itemization work finds disclosure still lowers fairness/WTP. Question: when blame is already government-directed, does corporate tariff messaging (absorb vs pass-through) still move trust and intent? Tractable: extends Tariff Study 2 with the Block 4b locus items; cheap add-on, no new corpus. Method: moderated mediation (messaging -> perceived fairness -> intent; moderator blame locus), PLS-SEM. Venue: JCM special issue as part of Study 2, or Journal of Public Policy & Marketing. Source quality is snippet-level; verify before relying on it.

## 2026-11-29 scouting note
No new standalone idea. Meat observation: BLS ground beef fell Aug 6.923 to Oct 6.755 $/lb right after the Proclamation 11059 quota expansion, while the headline politics said "beef prices are soaring." A small Study 1/2 stimulus could contrast the actual monthly price path with the claimed one (fact-vs-narrative gap). Two months of data only; flag, not started.

## 2026-11-30 scouting note
No new standalone idea. CCS observation: the IUC's own docket page shows Summit's response to South Dakota's eminent-domain ban was a legal re-route (8 counties dropped, new condition tying construction to an approved sequestration site and route). That is a documented "regulatory re-framing after a rival state's ban" episode, a codable theme for the CCS legitimacy chain alongside the property-rights vs. public-purpose split (11-21). Source: primary agency page, page-level read.

## 2026-12-01 scouting note
**Idea: Disclosure format vs. partisan identity in tariff price messaging.** Gap: Morning Consult (June 2025, industry poll) found a receipt line item read as least transparent and a plain explanation most positive, while the Columbia itemization experiments report blame shifting toward government yet lower fairness/WTP. Nobody appears to have crossed disclosure format (line item / narrative / silence) with partisanship and blame target in one preregistered design. Tractable: online experiment, 3x1 plus partisanship moderator, outcomes already in Tariff Study 2 (fairness, trust, WTP). Method: PLS-SEM/ANOVA on Prolific sample; could be a Study 3 extension of TARIFF_PAPER rather than a new paper. Venue: Journal of Consumer Marketing, Journal of Public Policy & Marketing. Evidence level: industry-poll page read directly; Columbia work abstract-level only.

## 2026-12-02 scouting note
**Idea: Retention vs. termination of ALPR contracts as a test of "rejection wave" framing.** Gap: coverage and our Flock corpus lean toward cancellations, but Cleveland (9-6 extend), Oklahoma City (5-3 renew), Dunwoody (expand) and Denver (7-6 Axon switch) show councils keeping or swapping vendors, while League City's Nov 3 advisory ballot went against Flock. Tractable now: all are public votes with recorded tallies. Method sketch: code council record and press framing for ~30 retain/terminate decisions; compare arguments (crime-control vs. privacy/immigration) and what safeguards were attached. Venue: Government Information Quarterly or Public Administration Review. Scouting only; flag for Britton.

## 2026-12-03 scouting note
**Idea: Who do consumers blame for beef prices? Fact-vs-narrative gap test.** Gap: the administration and DOJ frame packer concentration as the cause, industry/economists point to herd size, and 2026 consumer surveys (Blue Yonder, Relex; search-snippet level) attribute concern to fuel, freight and screwworm, with no study measuring packer blame directly. The newest US country-of-origin willingness-to-pay estimates found are roughly a decade old. Tractable now: a short online experiment manipulating price-cause information (herd size vs packer margins vs import share) and a COOL label, measuring blame attribution and trust. Method: between-subjects vignette, PLS-SEM mediation (blame -> trust -> intent); would need IRB, human-subjects data stays out of this repo. Venue: Journal of Consumer Affairs or Journal of Public Policy & Marketing. Greenlight is Britton's call; it overlaps the Meat paper's Study 2 options.

## 2026-12-04 scouting note
**Idea: Procedural-legitimacy contestation of utility regulators in data-center fights (Louisiana PSC).** Gap: data-center opposition research mostly codes local zoning fights. In Louisiana the live conflict has shifted to the regulator: a Nov 9 suit says the PSC's "Lightning Speed" fast-track skipped required public notice, the PSC overruled a disclosure order on Meta (Aug 12), and landowners tie PSC approvals to eminent-domain "public necessity." Tractable soon because the PSC votes on Entergy's 7-plant application Dec 8 and all of it is public record (dockets, orders, petitions, press). Method sketch: AI-assisted thematic analysis of PSC dockets, petitions and coverage, coding which legitimacy basis (notice, transparency, cost, land) each challenger invokes; compare with the zoning-moratorium corpus. Venue: Journal of Public Policy & Marketing or Business & Society as a Louisiana-specific companion to the Data Center paper; Energy Research & Social Science as an alternative. Flag for Britton to greenlight; no corpus built.

## 2026-12-05 scouting note
**Idea: Closed legal channels and the shift to process comment (Boca Chica as a natural experiment).** Gap: Boca Chica opponents lost the beach-access suit on immunity grounds (Tex. Sup. Ct., June 19, 2026) while a federal NWR land-swap suit and the FAA's Starbase PEIS scoping (now closing Dec 7) stay open. Whether public rhetoric moves from rights/access claims to procedural/environmental-review claims after a legal loss is untested and tractable with public comments (docket FAA-2026-12808) plus news. Method: dictionary/AI-assisted thematic coding of pre- vs post-June 2026 comments and coverage, human Phase 3. Venue: Review of Policy Research or Society & Natural Resources. Scouting only; fits as a SPACEX_LOUISIANA comparison chapter, not a standalone paper unless Britton says so.

## 2026-12-06 scouting note
No new standalone idea. Meat observation: the trimmings out-of-quota duty suspension (Sept-Nov 2026) and Brazil's TRQ filling in six days create a documented case of quota policy being reframed as "relief for consumer beef prices." Same fact-vs-narrative thread as 2026-11-29 and 12-03; stimulus candidate for MEAT Study 1. Snippet level only.

## 2026-12-07 scouting note
**Idea: Voice exclusion and regulator-appointee conflict claims as a legitimacy driver in CCS pipeline fights (Iowa IUC).** Gap: CCS opposition work centers on eminent domain and property rights; the Iowa record shows a second channel, procedural exclusion (landowners near the route denied intervention for lacking property in affected counties) and objections to a former legislator joining the commission. Tractable soon: IUC dockets, hearing notices (Ida Feb 23 2027, Floyd Mar 23 2027) and Iowa Capital Dispatch coverage are public. Method: AI-assisted thematic coding of docket filings and coverage for procedural-legitimacy claims, human Phase 3; compare with the Louisiana PSC idea (2026-12-04) as a cross-industry procedural-legitimacy pair. Venue: Energy Research & Social Science or Business & Society. Evidence level: one outlet, article-level read. Scouting only.

## 2026-12-09 — Regulatory fast-tracking and public-comment foreclosure (Louisiana PSC)
- **Gap/question:** When a utility commission fast-tracks a mega-load application (LPSC "Lightning Directive," April 2026, 4-1) without public notice, how do opponents reframe the fight (procedural legitimacy vs. substantive harm), and does that shift the framing in coverage?
- **Why tractable:** Live case with dated primary documents (docket, injunction motion Dec 2026); vote outcome pending, so a before/after design is possible. Builds on the Data Center corpus (Hyperion).
- **Method sketch:** Small AI-assisted thematic analysis of docket filings, intervenor comments and local coverage; code procedural-justice vs. cost vs. environmental frames; compare pre/post injunction.
- **Venue:** Public Administration Review or Utilities Policy; possibly a section of the Data Center paper instead. Scouting only; flagged for Britton to decide. (Facts above are search-level, not verified.)

## 2026-12-10 — Blame attribution when tariff refunds are litigated (tariff paper spin-off)
- **Gap/question:** Section 122 and IEEPA rulings plus retailer surcharge-refund suits create a situation where consumers who paid itemized tariff surcharges may learn the tariffs were unlawful. Who do consumers blame, and do they expect refunds from the retailer or the government? Pass-through studies (NY Fed ~26%, Cavallo ~20%, snippet-level) measure prices, not blame.
- **Why tractable:** Builds on the Tariff Study 2 instrument (blame/locus items, optional Block 4b); refund-suit coverage is dated and public.
- **Method sketch:** Add a ruling-awareness condition to a vignette experiment (PLS-SEM chain: itemization -> attributed responsibility -> fairness -> trust/purchase intent); optional AI-assisted thematic analysis of retailer refund statements.
- **Venue:** Journal of Public Policy & Marketing or Journal of Consumer Affairs. Scouting only; Britton to greenlight.

## 2026-12-11 — "Affordability" proclamations as price-relief framing vs. what the text does (beef TRQ)
- **Gap/question:** Proclamation 11059 is titled "Further Ensuring Affordable Beef for the American Consumer," yet the primary text only adds 300,000 mt of in-quota trimmings for "other countries" with rates unchanged, and trade press called it a "duty suspension." How do consumers and media read the gap between affordability framing and a narrow technical quota change, and does it shift blame toward packers or importers?
- **Why tractable:** Primary text read tonight (FR Doc 2026-17842), dated tranches, plus the earlier Feb 2026 proclamation form a small public-record corpus; links to Meat Study 1 (fact-vs-narrative) and Tariff Study 2 (blame attribution).
- **Method sketch:** Small AI-assisted thematic comparison of White House fact sheets vs. proclamation text vs. trade-press descriptions (code mischaracterizations), human Phase 3; optional vignette experiment later.
- **Venue:** Journal of Public Policy & Marketing or Journal of Consumer Affairs. Scouting only; Britton to greenlight. Louisiana scouting search tonight (AI-disclosure bills; Entergy/Meta) found only search-level material overlapping existing Data Center ideas, so no separate entry.

## 2026-12-12 — Regulatory limbo as a legitimacy condition (Summit Iowa pipeline)
- **Gap/question:** Most CCS opposition work codes eminent-domain and property-rights frames at the moment of a permit. Summit's Iowa permit has been approved (2024), remanded (Dec 2025), narrowed after South Dakota banned eminent domain for CO2 pipelines, amended with a no-construction-until-route-approval clause (June 2026), and still faces phase 2 hearings in Feb-Mar 2027. Do opponents' and supporters' frames change during prolonged limbo (e.g., from "stop the taking" to "regulator can't be trusted / tired of waiting")?
- **Why tractable:** Dated, public primary documents now read (IUC litigation updates, minutes); a long timeline with discrete events allows a before/after-event design inside the existing CCS corpus.
- **Method sketch:** AI-assisted thematic analysis of local coverage and filings segmented by event window (2024 order, remand, June 2026 order, 2027 hearings); human Phase 3.
- **Venue:** Energy Policy or Review of Policy Research; or fold into the CCS paper as a temporal moderator. Scouting only; Britton to decide. (Scouting based on documents opened tonight; no new web search run.)

## 2026-12-13 — Practitioner blame polls vs. experimental blame attribution for tariffs
- **Gap:** Public polls (Harvard CAPS/Harris 2025; Omnisend) report who consumers blame for price rises, but with single items, no price-presentation manipulation, and no tariff-specific wording. Experimental evidence on whether itemized tariff surcharges shift blame is thin (Columbia grant study still unlocated).
- **Why tractable:** Fits the Tariff Study 2 instrument; needs only a short review plus a poll-vs-experiment comparison.
- **Method sketch:** Systematic scan of poll items on blame, coded by target (government/company/foreign), then a short SEM-compatible scale mapped to Study 2's locus items.
- **Venue:** Journal of Public Policy & Marketing or Journal of Consumer Affairs (research note). Scouting only; web-search-level evidence.

## 2026-12-14 — Advisory referenda as a legitimacy-test for surveillance tech (follow-through gap)
- **Gap:** Non-binding local ballot measures on surveillance tech (League City TX Prop A, Nov 2026, ~54% against Flock ALPRs) are treated as outcomes, but whether governments actually follow through (removal, contract exit, data purge) is undocumented. Vendor contracts with remaining terms create an exit-cost wedge between vote and action.
- **Why tractable soon:** Public-record corpus (resolutions, canvass, minutes); a small set of cases already in the Flock corpus; follow-through can be tracked prospectively.
- **Method sketch:** Case-survey of 8-15 advisory votes/pre-commitment resolutions; code commitment type, exit mechanism, time-to-removal, cost; light thematic analysis of council rationale.
- **Venue:** Government Information Quarterly or Public Administration Review (research note). Scouting only; article-level evidence.

## 2026-12-15 — Procedural legitimacy in megaproject siting: secrecy, code names and PILOT deals (Starbase Louisiana)
- **Gap:** Siting-opposition work focuses on benefit and harm claims; less on how secrecy (NDAs, code name "Project Osprey," unlisted agenda items, a sub-30-minute approval of a ~$23.8B tax exemption) shapes legitimacy judgments. Louisiana now has a live open-meetings suit, a coastal permit info request, and an access-closure injunction.
- **Why tractable soon:** Public filings and local news are dated and growing; overlaps Data Center NDAs and PILOT deals, so a cross-industry comparison (aerospace vs data centers) is possible.
- **Method sketch:** AI-assisted thematic analysis of news and filings coded for procedural-justice frames; later vignette on disclosure timing (PLS-SEM: procedural fairness -> trust -> support).
- **Venue:** Journal of Public Policy & Marketing, Business & Society, or Energy Research & Social Science. Scouting only; Britton to decide whether this becomes a third frame in the SpaceX paper.

## 2026-12-16 — Cost-shifting statutes and data-center ratepayer protection claims
- **Gap:** Utility commissions approve gas build-outs for data centers on contract-based "Meta pays" claims; a new federal law (reported signed Dec 3, 2026) is being cited to limit cost shifting. Little work compares how ratepayer-protection claims are framed by utilities, hyperscalers and advocates, and how the framing sells or fails with the public.
- **Why tractable soon:** Dockets (Louisiana U-37882 and similar), press releases and news are public and dated; the Louisiana vote is happening now.
- **Method sketch:** AI-assisted thematic analysis of utility/advocate filings and coverage for cost-allocation claims, then a vignette on claim specificity (e.g., "$100/customer" vs. "contract covers costs") with trust as mediator.
- **Venue:** Journal of Public Policy & Marketing or Energy Research & Social Science. Scouting only; article-level evidence, statute not yet read.

## 2026-12-17 — Retailers' own tariff-attribution statements as evidence in refund litigation
- **Gap:** Consumer refund class actions (>80 suits per a June 2026 law-firm alert) rest heavily on retailers' public statements that prices were raised because of tariffs. No one appears to have coded how specific and how blame-directed those statements were, or whether specificity predicts being sued or consumer distrust.
- **Why tractable soon:** Earnings-call and press statements are public and dated; complaints quote them. Extends the existing Tariff Study 1 corpus logic.
- **Method sketch:** Collect statements quoted in complaints (public dockets), AI-assisted thematic coding for specificity and blame target; human Phase 3. Link to Study 2 specificity manipulation.
- **Venue:** Journal of Public Policy & Marketing or Journal of Consumer Affairs. Scouting only; Britton to greenlight. Evidence is law-firm summaries only; complaints not yet read.

## 2026-12-18 — Beef COOL reinstatement as a pre/post disclosure natural experiment
- **Gap:** If the farm-bill compromise (House-passed 376-43, Dec 11) is enacted, USDA has ~1 year to write retail origin-label rules for imported beef. Little current evidence exists on how consumers use origin labels on beef once a mandate returns (the 2009-2015 MCOOL era predates today's import and price environment), or how packers/retailers frame the labels publicly.
- **Why tractable soon:** The rulemaking will generate a dated public record (proposed rule, comments, trade-group statements) from day one; baseline pre-rule framing is collectable now.
- **Method sketch:** AI-assisted thematic analysis of rulemaking comments and press framing (cost vs transparency); a vignette on label specificity (single country vs all-countries ground beef) with perceived fairness/trust as mediators (PLS-SEM).
- **Venue:** Journal of Public Policy & Marketing or Journal of Consumer Affairs. Scouting only; overlaps the Meat paper's COO-disclosure angle, so Britton decides whether it is a Study 2 manipulation there or a separate paper. Bill mechanism rests on trade press, enrolled text unread.

## 2026-12-19 — "Hold" vs "information request": how regulators' wording of permit delays shapes legitimacy perceptions
- **Gap:** In late Nov 2026 coverage said Louisiana "halted" SpaceX's coastal permit review; the state replied it only asked for more information. Little work tests how a regulator's procedural-status wording (halted / paused / under review) changes public trust in both the regulator and the applicant.
- **Why tractable soon:** Both framings are public, dated, and attributable (news, agency statements); the permit decision is still pending, so framing can be tracked forward.
- **Method sketch:** Thematic coding of coverage and agency/company statements for status framing; a vignette study varying the status wording with perceived regulator competence, procedural fairness and trust as mediators (PLS-SEM).
- **Venue:** Journal of Public Policy & Marketing or Public Administration Review. Scouting only; could fold into SpaceX Study 2 as a manipulation, which is Britton's call. Evidence so far is two news accounts.

## 2026-12-20 — "Covered, not removed": symbolic compliance in surveillance-camera terminations
- **Gap:** Cancellation votes are counted as outcomes, but several cities (Excelsior Springs MO, League City TX) covered cameras with bags while vendor-owned hardware stayed up, and later reporting says infrared still records. Little work separates vote, funding exit, and physical/data cessation.
- **Why tractable soon:** Dated council actions, vendor-ownership terms and follow-up coverage are public; Scottsdale's June 30 2027 exit gives a forward-trackable case.
- **Method sketch:** Build a vote→funding→removal→data-purge timeline per city from the Flock corpus; code officials' and press framing of "ended"; a vignette varying whether termination is announced as a vote or as verified removal (trust in government).
- **Venue:** Government Information Quarterly or Public Administration Review. Scouting only; evidence is local news, partly search level.

## 2026-12-21 — "No refund yet": ripeness arguments and consumer perceptions of tariff pass-through fairness
- **Gap:** Retailers publicly attributed price rises to tariffs; consumer suits (e.g. Stockov v. Costco, N.D. Ill.) now argue retailers should pass refunds on, and Costco's defense turned on whether it had received refunds. Little work asks whether consumers judge a retailer's "we raised prices for tariffs" statement differently once refunds exist.
- **Why tractable soon:** Dated public filings and retailer statements; rulings on the first motions to dismiss should arrive soon.
- **Method sketch:** Thematic coding of retailer tariff-attribution statements and complaint language; vignette varying whether the retailer discloses refund receipt and plans (perceived fairness, trust as mediators; PLS-SEM).
- **Venue:** Journal of Consumer Affairs or Journal of Public Policy & Marketing. Scouting only; could fold into Tariff Study 2, Britton's call. Case details are search-level only.

## 2026-12-22 — Partial origin labels and the "implied domestic" inference
- **Gap:** The beef COOL text passed by Congress (H.R. 11270 Sec. 12625, not yet signed) labels only some imported-linked beef; beef from imported cattle slaughtered in the US gets no foreign label. Do shoppers infer that unlabeled beef is US beef? The "implied truth effect" (Pennycook et al., 2020, Management Science) shows a parallel pattern for news warnings; one search found no origin-labeling test (not a literature review).
- **Why tractable soon:** The statute text is public, rules are due within a year of signing, and the experiment needs no corpus.
- **Method sketch:** Between-subjects shelf vignette: no labels vs. some packs labeled foreign vs. partial labels plus a coverage disclosure. Measures: inferred US origin, willingness to pay, perceived transparency, trust (PLS-SEM, with prior COOL knowledge as moderator).
- **Venue:** Journal of Public Policy & Marketing or Journal of Consumer Research (stretch). Could be Meat Study 2; that is Britton's call.

## 2026-12-23 — "Right quote, wrong year": context errors in AI-assisted qualitative corpora
- **Gap/question:** Quote verification checks that words match a source. Does it miss wrong dates, wrong direction of meaning, and wrong speaker context? Tonight's Tariff audit found several date errors and one reversed claim after repeated verification passes. One search found general provenance and verification work, nothing specific to misdating (not a literature review).
- **Why tractable soon:** The project's notes and git history already record each verification pass and what it missed. No human-subjects data.
- **Method sketch:** Error taxonomy (quote, speaker, date, meaning, source type); code the errors in one or more AI-assisted corpora; test a field-level checklist against quote-only checking with a second human auditor.
- **Venue:** International Journal of Qualitative Methods or The Qualitative Report. A methods note, not a flagship paper. Would mean disclosing errors from your own project: your call.

## 2026-12-24 — Giving tariff refunds back as price cuts: does the form of restitution matter?
- **Gap:** Walmart said it would use its tariff refunds (up to $2.9B) to lower prices, not to repay past buyers (Fortune, 2026-08-20). Do shoppers judge general price cuts as fair restitution compared with direct refunds or no action? One general web search found news and lawsuits, no study (not a literature review). Differs from the 12-21 idea (whether refunds exist): this is what form giving them back takes.
- **Why tractable soon:** Retailer statements are public and dated; the experiment needs no new corpus and reuses Tariff Study 2's fairness and trust scales.
- **Method sketch:** Vignette, 3 cells (direct refund, price cuts, keep it) x whether the firm had blamed tariffs earlier; perceived fairness and trust as mediators (PLS-SEM). Ties to the word-vs-deed question in H3.
- **Venue:** Journal of Public Policy & Marketing or Journal of Business Research. Scouting only; Britton's call.
- **Source:** https://fortune.com/2026/08/20/walmart-tariff-refunds-prices/

## 2026-12-25 — "In line with past communications": how firms' cause-silent price notices read to customers
- **Gap/question:** BMW used the same sentence, naming no cause, in its mid-2025 and Jan 2026 price
  bulletins while other firms named tariffs. Does appealing to routine ("as before") soften fairness
  judgments compared with silence or a named cause, and does it backfire if a cause is revealed
  later? I did not search the literature; partitioned-pricing and price-explanation work may
  already cover part of it.
- **Why tractable soon:** Dated public bulletins and notices (auto, building hardware) and reuse of
  Tariff Study 2's fairness, opportunism and trust measures.
- **Method sketch:** 3 (no explanation / routine appeal / tariff attribution) x 2 (later disclosure:
  yes/no) vignette; inferred motive and fairness as mediators (PLS-SEM).
- **Venue:** Journal of Product & Brand Management or Journal of Business Research. Could instead be
  an added cell in Tariff Study 2; that is your call.

## 2026-12-26 — "Who can say yes for you?": majority-consent rules and fairness of CO2 storage
- **Gap/question:** North Dakota lets storage proceed once 60% of pore-space owners consent, with payment set by
  regulators (now before its Supreme Court). Do people judge that differently by consent threshold and by who sets
  payment (agency vs. jury vs. negotiation)? I did not search the literature; compulsory pooling and procedural
  justice work may cover part of it.
- **Why tractable soon:** Public statute and a pending ruling; experiment needs no corpus. Louisiana has a parallel
  eminent-domain suit over carbon capture.
- **Method sketch:** 3 (threshold: unanimous / 60% / agency decides) x 2 (payment set by jury / regulator) vignette;
  procedural fairness and trust as mediators, land ownership as moderator (PLS-SEM).
- **Venue:** Energy Research & Social Science or Journal of Public Policy & Marketing. Could instead be a CCS Study 2
  factor; that is your call.
- **Source:** https://northdakotamonitor.com/2026/11/30/co2-storage-will-be-decided-by-north-dakota-supreme-court/ (search summary only)

## 2026-12-27 — "No project here, but no thanks": rules passed before any data center is proposed
- **Gap/question:** New Orleans, St. Charles Parish and Ascension Parish each acted on data centers while
  reports said no project was proposed. What drives pre-emptive restriction compared with opposition to a
  named project (contagion from nearby cases, state preemption timing)? I did not search the literature;
  policy diffusion and anticipatory land-use work likely covers part of it.
- **Why tractable soon:** The Data Center corpus already logs dates and places; add one "project pending
  at time of action" field.
- **Method sketch:** Code local actions as anticipatory or reactive; compare stated reasons thematically;
  later, event-history analysis of adoption by neighboring localities.
- **Venue:** Journal of Public Policy & Marketing or State and Local Government Review. Could be a
  moderator inside the Data Center paper instead; your call. Sources are in DATA_CENTER leads L181, L211-L213.

## 2026-12-28 — "Same camera, new vendor": does switching suppliers settle public objections?
- **Gap/question:** Cleveland voted to replace Flock with Axon, and Marin is seeking new bids. Do residents treat a vendor
  switch as answering privacy concerns, or as cosmetic? One general web search found license-plate-reader trust surveys
  but no test of vendor switching (not a literature review).
- **Why tractable soon:** Dated local decisions already logged in the Flock corpus; the experiment needs no new corpus.
- **Method sketch:** Vignette: keep vendor / switch vendor / switch vendor plus binding data rules / end program.
  Perceived responsiveness and legitimacy as mediators, prior police trust as moderator (PLS-SEM).
- **Venue:** Government Information Quarterly. Could be a Flock Study 2 extension; your call.
- **Source:** https://fox8.com/news/can-cleveland-use-new-axon-cameras-replacing-flock-in-2027/amp

## 2026-12-29: Does "we value you" wording soften a price increase, or backfire?
- **Gap/question:** Price-increase emails often add appreciation language. One search found work on explanations,
  regret and motive, but no test isolating polite wording (not a literature review). Came out of a confound in the
  tariff vignettes.
- **Why tractable soon:** Small online experiment; can reuse the Meridian Home stimuli.
- **Method sketch:** Appreciation wording (yes/no) x stated cause (yes/no). Perceived sincerity and fairness as
  mediators; relationship strength as moderator (PLS-SEM).
- **Venue:** Journal of Service Research or Journal of Product & Brand Management. Scouting only.
- **Nearest source seen:** https://www.emerald.com/insight/content/doi/10.1108/EJM-05-2022-0345/full/html

## 2026-12-30: A named data-center line on the power bill: reassurance or lightning rod?
- **Gap/question:** Arkansas reportedly added a bill line item funding plants under construction. Does itemizing a
  data-center-related charge raise or lower perceived fairness compared with folding it into base rates? One general
  web search found concern surveys and no direct test (not a literature review). Parallels the tariff word-vs-deed design.
- **Why tractable soon:** Online experiment; Louisiana has a live case (Entergy and Meta).
- **Method sketch:** Itemized vs. bundled x data center pays vs. costs shared. Perceived fairness and inferred motive
  as mediators, utility trust as moderator (PLS-SEM).
- **Venue:** Journal of Public Policy & Marketing or Energy Research & Social Science. Scouting only.
- **Nearest sources seen (search summaries, not read):** https://policylab.rutgers.edu/?p=11393 ;
  https://stateline.org/2026/02/05/with-electricity-bills-rising-some-states-consider-new-data-center-laws/

## 2026-12-31: "You got a refund, and now you're raising prices?"
- **Gap/question:** A Fed/Duke CFO survey reportedly finds few firms using tariff refunds to cut prices, while
  expecting further increases in 2027. Does knowing a firm received a refund make its next price increase seem
  less fair, even when the new cause is unrelated? Extends idea 22 (who keeps the refund) to the next pricing
  decision. One search found polls and news, no experiment (not a literature review).
- **Why tractable soon:** Online experiment; can reuse the Meridian Home stimuli.
- **Method sketch:** Refund status (none mentioned / refund kept / refund shared) x new cause (stated / none).
  Perceived fairness and opportunism as mediators, price-history memory or tariff attitude as moderator (PLS-SEM).
- **Venue:** Journal of Public Policy & Marketing or Journal of Consumer Marketing. Scouting only.
- **Source (search summary, not read):** https://fortune.com/2026/12/27/tariff-refunds-fed-survey-companies-customers-prices-2027/

## 2027-01-01: When the tariff goes away but the surcharge-era price stays
- **Gap/question:** After a tariff is struck down, some prices are expected to stay where they are. Do consumers
  judge a price that stays high as less fair when the firm had earlier named the tariff as the cause than when
  it gave no cause? This would be a possible later cost of the explicit attribution that H1a predicts helps.
  One search found economic commentary on sticky prices and no experiment (not a literature review).
- **Why tractable soon:** Two-stage online experiment; reuses the Study 2 explicit and silent vignettes.
- **Method sketch:** Earlier message (tariff named / no cause) x later price after removal (stays / partly
  falls). Fairness and opportunism as mediators, trust and word of mouth as outcomes (PLS-SEM).
- **Venue:** Journal of Consumer Marketing or Journal of Product & Brand Management. Scouting only.
- **Source (search summary, not read):** https://www.npr.org/2026/02/25/nx-s1-5724002/trump-tariffs-consumer-prices

## 2027-01-02: Do holiday-season comment windows make a permit process seem unfair?
- **Gap/question:** Does the length or timing of a public comment window (e.g., over holidays) change how fair and
  legitimate residents judge a permit decision, apart from the outcome? One search found process-vs-outcome siting work
  and no test of window timing (not a literature review).
- **Why tractable soon:** Online vignette experiment; live Louisiana examples (SpaceX permit comment periods).
- **Method sketch:** Window (short/long) x timing (holiday/ordinary) x outcome (approve/deny). Perceived voice and
  procedural fairness as mediators, project support as moderator (PLS-SEM).
- **Venue:** Journal of Public Policy & Marketing or Energy Research & Social Science. Scouting only.
- **Nearest source seen (search summary, not read):** https://ideas.repec.org/p/osf/socarx/8xf3m_v1.html
