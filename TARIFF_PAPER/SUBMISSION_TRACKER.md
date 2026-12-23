# Submission Tracker — Tariff Messaging & Consumer Behavior (JCM Special Issue)

**⚠ Reconciliation note (2026-09-09, early morning): this file was
overwritten back to a stale (~2026-09-04/09-03) state on disk overnight**
— almost certainly the nightly research pipeline pulling down the GitHub
mirror copy, which had never received the 2026-09-08 evening session's
edits (they were made locally and not yet pushed/synced). That pipeline
run also did real, valuable new work of its own (the CITI policy-page
finding below, dated 2026-09-09) — kept and integrated, not discarded.
Everything else in this note restores what the stale overwrite erased,
confirmed directly by Britton in the 2026-09-08 evening session, not
re-derived or guessed:
- **IRB was submitted to McNeese HSIRB on 2026-09-08.** Submitted
  intentionally covering all three studies (Study 1/2/3), even though
  Study 3 has since been cut from the paper's actual scope — Britton's
  explicit call, in case the cut gets reversed later. No amendment needed.
- **Study 3 is cut from this paper's scope** (cost/word-budget reasons) —
  Study 1 + Study 2 only going forward. Sequencing simplifies to IRB
  approval → Pretest → Study 2.
- **Validation-pilot coders are Holden (grad assistant) + Jason (another
  professor)**, not Britton doing his own coding pass. As of 2026-09-08:
  Holden is done, waiting on Jason. Co-authorship for Jason is still an
  open, undecided question.
- **CITI — see the flagged conflict below, not yet resolved.** Britton
  said tonight "I got the basic and I think that's all we need," but the
  nightly pipeline independently found McNeese's own published policy
  page requiring the Comprehensive module. This is a live discrepancy,
  not settled either way — see Open Question 1.

**Last updated: 2026-09-04** (writing-prep pass ahead of Britton's weekend session — see
note at bottom of Status table and the new consolidated Methods file). This is the
living, single-source-of-truth
status doc for getting this paper submitted. Everything else in this
project (38+ dated files in `notes/`) is the detailed record of *how* each
piece got built; this file is *where things stand* and *what's left*. Update
it whenever real status changes — don't let it go stale the way the
scattered notes did.

## Deadline

- **Hard deadline: October 15, 2026 — full-manuscript deadline for the AMS
  conference track** (locked venue: JCM special issue *"Crafting Shape in a
  Fluid World,"* AMS 2026, per `notes/2026-08-04-design-locked-jcm-fit.md`).
  Full paper only, no abstract-only option.
- **Britton's self-imposed target (as of 2026-08-04): submit by late
  September.** That date is effectively already gone or nearly gone as of
  today — treat Oct 15 as the real constraint from here on, but recognize
  the schedule has already slipped past the original plan once.
- **Today is 2026-09-03. That leaves 42 days (6 weeks) to the hard
  deadline.**
- **Britton's stated target (2026-09-03): IRB package completed and
  submitted this weekend (~2026-09-05/06)** — he's got other work in
  between now and then, so no further action needed on this thread until
  then unless something changes.
- ~~Flagged 2026-09-09: weekend target passed with nothing indicating
  submission~~ — **resolved: Britton confirmed directly, IRB was submitted
  2026-09-08.** The nightly pipeline's flag was accurate as of the stale
  mirror it read from, just superseded by real-time information the
  pipeline had no visibility into.
- **2026-09-10: the "Section 301 government response is overdue" litigation
  thread (unrelated to IRB, background docket-tracking only) is resolved —
  it was filed on time (Sep 4); CourtListener's own docket mirror just hadn't
  synced it in until after Sep 8, which is why five straight nightly checks
  missed it. See `notes/2026-09-10-litigation-recheck-section301-government-
  response-was-filed-on-time-not-actually-overdue.md`. No action needed.
- **2026-09-10: CITI Comprehensive-vs-Basic finding independently
  re-confirmed** (second direct fetch of McNeese's HSIRB policy page, same
  exact text as 09-09), and one more attempt made to find a stated HSIRB
  turnaround time / submission portal — still not publicly findable, this
  genuinely needs a direct ask to the IRB office. Clean 5-minute summary of
  everything currently blocking this project:
  `notes/2026-09-10-blocker-briefing-for-britton.md`.
- **Working backward-planned schedule, unchanged otherwise (pending
  confirmation of actual HSIRB turnaround — see open question #2):** IRB
  submitted this weekend → if approved in ~1-2 weeks, data collection
  (Pretest → Study 2, Study 3 in parallel) complete by ~2026-09-27 →
  analysis + write-up ~2026-09-28 to 2026-10-08 → final polish + submission
  by 2026-10-15. This schedule has almost no slack — see
  `notes/2026-08-04-IRB-draft-content.md` Questions 3-4 for the full
  reasoning, including the Pretest→Study 2 sequencing dependency.
- A separate JCM ScholarOne direct-submission window (June 15–Aug 15, 2026)
  already closed before this project's design was even locked — the AMS
  conference-track route is the only path left for this special issue.
- **2026-09-13: litigation docket recheck — all four dockets stable, no new
  entries since 2026-09-12** (entry counts unchanged: Section 301 at 45,
  Section 122 at 96, V.O.S. Selections at 25, Axle of Dearborn at 79; none of
  the three pending extension motions have been ruled on). Also caught this
  tracker out of sync with two already-decided/already-built items and
  updated it: H3 (resolved by Britton 2026-09-10, tracker still said "open")
  and the Study 2 Qualtrics build (spec-to-import-file done 2026-09-11,
  tracker still said "not yet built"). See
  `notes/2026-09-13-litigation-recheck.md`.
- **2026-09-15: litigation docket recheck — real movement on two of the three
  pending motions, both now resolved.** Section 301 (45→51 entries): a Sep 14
  order (entry #48) **granted all 11 pending amicus-curiae motions** (Cato
  Institute, Burlap and Barrel/Collective Horology, the 20-state coalition,
  an economists' group, and others) and deemed their briefs filed — the Sep
  4 government response's **Sep 18 reply deadline is unaffected and is now 3
  days out**. Section 122 (96→99 entries): a Sep 14 order (entry #99)
  **granted the government's motion to extend its brief deadline to
  11/12/2026** — that's the one that had been pending since Sep 9/10.
  V.O.S. Selections (still 25 entries) and Axle of Dearborn (still 79
  entries) unchanged; V.O.S. Selections' Oct 5 extension motion is still
  unruled. No "Date Terminated" field on any of the four — all still open.
  See `notes/2026-09-15-litigation-recheck.md`.
- **2026-09-17: litigation docket recheck — V.O.S. Selections' extension
  motion (the one item flagged above as "still unruled") has in fact been
  granted.** New entry #26 on the V.O.S. Selections docket, a text-only
  order entered 09/15/2026 4:05 PM, grants the Oct 5 extension exactly as
  requested — response brief now due **10/05/2026**. This ruling predates
  the 09-16 recheck's fetch window but wasn't yet reflected in
  CourtListener's docket mirror at that time (same sync-lag pattern
  previously documented for Section 301 on 09-10); it only showed up in
  tonight's fetch. Separately, **Section 301's Sep 18 government reply
  deadline is still unmet as of tonight (still 51 entries, no extension
  motion filed)** — that deadline is tomorrow. See
  `notes/2026-09-17-litigation-recheck.md`.
- **2026-09-18 (same-day check on the flagged deadline): Section 301's
  government reply, due today, had not yet been filed as of ~1:08 AM Eastern
  this morning** (fetch confirmed fresh via `x-cache: Miss from cloudfront`
  and a matching `date:` header of `Fri, 18 Sep 2026 05:08:00 GMT`) — still
  51 entries, entry #22's text unchanged verbatim. This is expected, not a
  red flag: the check ran in the very early hours of the 18th itself, well
  before a same-day filing would typically post. All four dockets otherwise
  fully unchanged from 09-17 (Section 122 at 102 entries, V.O.S. Selections
  at 26, Axle of Dearborn at 79; no "Date Terminated" on any). **This one
  genuinely needs a later-in-the-day-or-next-day recheck (evening of 9/18 or
  morning of 9/19) to confirm the reply actually landed** — tonight's check
  can only confirm it hadn't slipped as of first thing in the morning. See
  `notes/2026-09-18-litigation-recheck.md`.
- **2026-09-19: RESOLVED — Section 301's Sep 18 reply deadline was met,
  filed on time.** New docket entry #52 (51→52 entries), filed and entered
  09/18/2026: a "Reply in Support of Motion for Judgment on the Agency
  Record" by Pratik A. Shah (Akin Gump) on behalf of All Plaintiffs. **One
  correction to the 09-15 through 09-18 entries above: this was always the
  plaintiffs' reply, not "the government's reply."** Rereading entries #16
  and #22 directly: entry #16 (Aug 24) is the plaintiffs' own Motion for
  Judgment on the Agency Record (same filer, Pratik Shah); entry #22 (Sep
  4) is the government's *response* to that motion, with "Replies due by
  9/18/2026" — under standard motion practice the reply is filed by the
  movant (plaintiffs) responding to the opponent's response, which is
  exactly what entry #52 is (explicitly captioned as replying to "related
  document(s) 22"). The deadline outcome (met, on time) is unaffected by
  this correction — only the party label in prior nights' notes/tracker
  entries was wrong. Also: Section 122 picked up two new, non-substantive
  entries (102→104) closing out the already-known Economists' amicus
  "out of time" motion (order granting it, then the corrected brief filed)
  — government's own brief deadline remains untouched at 11/12/2026. V.O.S.
  Selections (26 entries) and Axle of Dearborn (79 entries) fully
  unchanged. No "Date Terminated" on any of the four. This closes out the
  multi-night Section 301 deadline watch — no further recheck needed on
  this specific question. See `notes/2026-09-19-litigation-recheck.md`.

- **2026-09-27: litigation docket recheck — all four dockets fully stable,
  no change since 09-26** (entry counts unchanged: Section 301 at 54, Section
  122 at 106, V.O.S. Selections at 26, Axle of Dearborn at 79; latest-entry
  text verbatim-identical to 09-26 on all four). V.O.S. Selections' response
  brief is now 8 days out (10/05/2026); no filing or oral-argument date yet.
  See `notes/2026-09-27-litigation-stable-davidson-schaefer-deep-read-jcm-
  deadline-partial-lead.md`.
- **2026-09-28: litigation docket recheck — all four dockets fully stable,
  no change since 09-27** (entry counts unchanged: Section 301 at 54, Section
  122 at 106, V.O.S. Selections at 26, Axle of Dearborn at 79; latest-entry
  text verbatim-identical to 09-27 on all four). V.O.S. Selections' response
  brief is now 7 days out (10/05/2026); no filing or oral-argument date yet.
  Also: a strong new literature find this pass — Campbell, Pomerance &
  Percival Carter (2025/2026, *Journal of Consumer Research*), "Painful
  Prices: The Moral Harm Model of Price Fairness" (DOI: 10.1093/jcr/ucaf045)
  — same Margaret C. Campbell as this project's own 1999 fairness scale,
  extending it into a "moral harm" model with inferred firm motives and
  political orientation as moderators. Abstract verified, full text
  paywalled — worth Britton's own JCR pull. See `notes/2026-09-28-
  litigation-recheck-stable-campbell-2025-jcr-lit-find-jcm-deadline-not-
  reattempted.md`.

## ⚠ Possible critical discrepancy found 2026-09-26 — the "Oct 15, 2026" deadline itself needs Britton to verify directly

**This needs Britton's own eyes, not another automated recheck — flagging
prominently rather than touching the "Hard deadline" line above.** Tonight's
scheduled scouting pass for JCM/AMS CFP news (see `notes/2026-09-26-
litigation-recheck-and-lit-scan.md` §4) turned up something that doesn't
square with this file's "Hard deadline: October 15, 2026" line above.

**What was directly fetched and read tonight (primary source, not a search
summary):** the actual CFP PDF for this special issue
(`static1.squarespace.com/.../JCM+SI+CFP+for+AMS+website.pdf`, the same
file this project's own `notes/2026-08-04-design-locked-jcm-fit.md` cites
as having been "fetched and read 2026-08-04"). Read in full tonight,
verbatim, under "Key Dates":
> Submission Deadline for Initial Full Manuscripts: **October 15, 2025**
> AMS 2026 Annual Conference: May 12–14, 2026
> Revised Manuscript Submission to JCM: Post-conference, **June 15-August
> 15, 2026**

That is **2025**, not 2026, for the AMS-conference-track manuscript
deadline — and the JCM ScholarOne window is exactly the June 15–Aug 15,
2026 one this file already separately notes (line ~81 above) "already
closed." Nowhere in this document does the string "October 15, 2026"
appear. A second, independently-uploaded copy of what looks like the same
CFP (ResearchGate, publication ID 396046122) is even titled *"...Submission
Deadline: August 15, 2026"* — external corroboration for Aug 15, 2026 as
the terminal date, not Oct 15, 2026.

**Against that:** a WebSearch AI-generated summary tonight (not a primary
source, not independently confirmed) claimed the Emerald-hosted version of
this CFP shows "Special Issue submission deadline: 15 October 2026."
Attempts tonight to verify that directly failed both ways — the Emerald/
JCM page itself returned a Cloudflare 403 challenge on every attempt, and
the AMS.org news-page URL the same search surfaced is a genuine, confirmed
404 (real "Page Not Found" content, not a block page). So tonight's session
could not confirm the "2026" date from any primary source, and could not
rule it out either — Emerald's page may say something different from the
squarespace/ResearchGate copies, or the squarespace copy may be a stale
draft from before a one-year slip, or the WebSearch summary may simply be
wrong (possibly even echoing this project's own already-public "Oct 15,
2026" framing back at itself — these files are on GitHub and searchable).
**Genuinely unresolved as of tonight, not spun either direction.**

**Why this matters enough to flag loudly rather than quietly fix:** if the
squarespace/ResearchGate reading is the accurate one, both stated entry
points into this special issue (Oct 15, 2025 AMS-track manuscript deadline;
June 15–Aug 15, 2026 direct JCM ScholarOne window) have **already closed**
— months ago in the first case, about six weeks ago in the second — which
would mean there may be no live submission path left for this venue at all,
completely independent of this paper's own Study 2/3 timeline. That is a
different and more urgent problem than "can we hit Oct 15" and changes what
the actual critical path even is. Given the stakes, this session is not
overwriting the "Hard deadline" line above or `CLAUDE.md`'s framing on its
own judgment — **this needs Britton (or a direct, human check of
https://www.emerald.com/jcm/calls-for-submissions/1762/Crafting-Shape-in-a-
Fluid-World-The-Intersection from an ordinary browser, or a direct email to
the guest editors — Kevin James kjames@uttyler.edu, Janna Parker
parke4jm@jmu.edu, Hyunju Shin hshin13@kennesaw.edu — to ask what the actual
current deadline is) before anyone treats either date as settled.**

**2026-09-27 follow-up attempt — still inconclusive, one new partial data
point.** Tried a different route (a CFP-aggregator site, `knowledgesteez.com`,
not Emerald or AMS directly) since Emerald's own page and the AMS.org URL
both remained blocked/dead again tonight (confirmed via two more independent
attempts: a direct `curl` retry, and a third-party `r.jina.ai` reader proxy —
both got the same Cloudflare challenge Emerald has served every night). The
aggregator page (real, directly fetched, `HTTP 200`, cited Emerald as its
ScholarOne source, phrasing consistent with Emerald's standard CFP template)
reads: "Opening date for manuscripts submissions: 15/08/2026 / Closing date
for manuscript submission: 15/10/2026" — i.e., a *single* continuous window
where Aug 15, 2026 is the **opening**, not a separate closing date, and Oct
15, 2026 is the real close. If accurate, this would mean nothing has actually
closed and this project's "Oct 15, 2026" framing is correct after all, for a
different reason than assumed (one window, not two deadlines). **This is
still not a primary-source confirmation** — Emerald's own page and
ResearchGate's PDF both remained inaccessible tonight — so this doesn't
resolve the discrepancy, it just adds one more (partial, corroborating-but-
not-conclusive) data point on the "Oct 15, 2026 is real" side. See
`notes/2026-09-27-litigation-stable-davidson-schaefer-deep-read-jcm-deadline-
partial-lead.md` §3 for the full account, including one confirmed dead end
(an AMS.org URL that is real but is for an unrelated *Journal of Sustainable
Marketing* special issue, not this one — don't re-chase it). **Still needs
Britton's own direct check before either date is treated as settled.**

**2026-09-28: not re-attempted, by design.** This has now been flagged
unresolved for three consecutive nights (09-26, 09-27, 09-28) using several
different automated routes, all exhausted (direct fetch, Wayback, Google
cache, `r.jina.ai` proxy, a CFP-aggregator mirror). Per instruction, tonight's
session did not try a fourth automated method and nightly runs should stop
re-attempting this on their own from here — **this needs Britton's own eyes
(an ordinary-browser visit to the Emerald CFP page, or a direct email to the
guest editors listed above) rather than another automated pass.**

## ⚠ Urgent discrepancy found 2026-09-03 — read before touching the scales

Britton's memory system (`project_tariff_paper_pipeline.md`) states that
**all 5 Study 2/3 scales were already verified on 2026-08-13**, via his Ole
Miss library access through the claude-in-chrome extension — and with
**better answers than anything found via Consensus.app today**:
- Campbell (1999) and Maxham & Netemeyer (2002): "verified with real item
  wording, both corrected earlier wrong reconstructions" (real library
  PDFs, not AI-synthesized secondary corroboration like today's Consensus
  pass).
- Xia, Monroe & Cox (2004): confirmed no scale of its own (matches today's
  independent Consensus finding — good convergent validation on that
  specific point) — but memory says it was **replaced with Homburg, Hoyer
  & Koschate (2005)'s verified 3-item Perceived Motive Fairness scale**,
  which Britton signed off on same-day. Today's Consensus pass never found
  this paper at all.
- Dodds, Monroe & Grewal (1991): memory says verified via JSTOR as a
  **5-item "Willingness to Buy Indicators" scale**, not the 3-item guess
  this project had been carrying, and not the 4-item Fennell et al. (2025)
  proxy Consensus found today either.

**Checked just now (2026-09-03): none of this is actually in the repo.**
`grep` for "Homburg" and "Willingness to Buy Indicators" across the entire
`TARIFF_PAPER` folder returns nothing. `notes/2026-08-04-full-instrument-
assembly.md` and `notes/2026-08-04-scale-items-verification-status.md`
still show `[UNVERIFIED]` tags throughout — `git log` confirms neither file
has been touched since the initial repo mirror. **The 2026-08-13 verification
session's real findings appear to have been done in an interactive session
and never committed anywhere** — the same failure pattern already
documented once in this project's memory for the Home Depot McPhail→Bastek
citation fix (found and "fixed" four separate times before it actually
landed in a file).

**Searched claude.ai's history 2026-09-03 — the session was not found.**
Checked both the regular chat history and the "Claude Code" cloud sessions
list (`claude.ai/code`). The only cloud session from ~mid-August is titled
"APA citation style skill" and is about building an APA-citation-checking
skill, tested against `Introduction_and_Theory_DRAFT_2026-08-12.md` — not
the scale-verification work. Notably, **that session's own citation review
still flags Campbell (1999) as "not checked in this project's prior
citation-verification pass"** — a real data point suggesting the Ole Miss
scale-verification work may not have been fully completed/saved even in a
session that did happen, not just lost afterward. The three regular-chat
entries from Aug 13 (Chrome extension troubleshooting, two GitHub-access
threads) are unrelated tooling fixes. **Most likely explanation: that
verification ran in a local terminal Claude Code session on Britton's own
machine, which doesn't sync to claude.ai's cloud session list.** Britton:
worth a quick check locally if you remember running it that way, but this
is not blocking further work.

**Decision: proceeded on Consensus.app answers, and got a strong result.**
A fifth targeted query found Campbell (1999)'s actual Perceived Fairness
scale with quoted item text and a reported reliability statistic (2-item,
r=.84) — not an inference, a direct quote-level match. **Fairness and
Opportunism — the two theoretically load-bearing mediators H1a/H1b/H2a/H2b
depend on — are now both resolved with real, correctly-attributed item
wording**, folded directly into `notes/2026-08-04-full-instrument-
assembly.md` (items 6-7). Only Purchase Intention and Word-of-Mouth
(secondary/downstream DVs, not mediators) remain genuinely open — see
`notes/2026-09-03-consensus-dodds-maxham-scales-partial.md`. If the lost
2026-08-13 local session surfaces later, reconciling it is a fast
follow-up, not a blocker — the instrument no longer needs it to move
forward.

## The one thing that matters most

**Updated 2026-09-09: IRB is submitted (2026-09-08). Study 2 (and Study 3,
though Study 3 is now cut from scope) still have zero data collected**, and
no evidence exists that Prolific recruitment or Qualtrics fielding has
started. Everything else — Introduction, Theory/Hypotheses, Study 1 corpus,
Study 1 coding, vignette stimuli, instrument content, model diagrams — is
drafted or far along. The empirical work that actually produces a Results
section has not begun. **The bottleneck now is HSIRB's decision turnaround
(out of anyone's control) plus building the actual Qualtrics instrument**,
which can and should happen now in parallel with waiting.

## Status by component

| Component | Status | Blocking? |
|---|---|---|
| Venue/design lock (3×2 factorial, JCM fit) | **Done** (2026-08-04, reconfirmed 2026-08-13) | No |
| Introduction & Theory/Hypotheses draft | **Strong first draft done** (2026-08-12), H3 confirmed and rewritten 2026-09-10 (see Open Question 6) — needs Britton's read-through and the scale-citation fixes below reflected in-text | No — but should get a final pass once scales lock |
| Study 1 corpus (real corporate tariff-messaging artifacts) | **Actively maintained, high confidence** — near-daily verification/correction passes through 2026-09-03 | No |
| Study 1 coding/themes (6 themes final) | **Phase 3 done 2026-09-04, by Britton.** Reviewed Claude's proposed 7-theme resolution and overrode one item — Home Depot's `reversal-narrative` kept as a deviant case, not elevated to a 7th theme (single artifact, more conservative call) — see `Study1_Phase3_Quick_Decisions_2026-09-04.md` | No |
| Study 1 Methods section draft | **Drafted, fully consolidated**, updated same day once Phase 3 closed (`Study1_Methods_Section_DRAFT_2026-09-04_CONSOLIDATED.md`) | No |
| Study 1 Results write-up (themes → manuscript prose) | **Done 2026-09-04** (~600w), in `Tariff_Manuscript_Working_Draft_2026-09-04.md`, reflecting the final six-theme structure | No |
| Study 1 validation pilot (blind coding vs. sealed AI codes) | Coders are **Holden (grad assistant) + Jason (another professor)**, not Britton. As of 2026-09-08: **Holden is done, waiting on Jason.** Co-authorship for Jason still undecided. No Gwet's AC1 computed yet — needs Jason's pass first | **Yes — external dependency on Jason's time, not Britton's** |
| **Pretest** (vignette validation, N=150-180, Prolific) | Design specified (`notes/2026-08-04-pretest-design.md`) — **not yet run.** Must complete and be analyzed BEFORE Study 2 can launch (may trigger vignette revisions) — this is a real sequencing dependency, not something that can run in parallel with Study 2 | **Yes — gates Study 2 specifically; only Study 3 can run in parallel with Pretest+Study 2** |
| Study 2 vignette stimuli (6 cells) | **Drafted v1** (2026-08-04) | No |
| Study 2/3 instrument content & flow | **Fully specified with recommended defaults for every remaining decision** (2026-08-04, updated 2026-09-03); a build-ready Qualtrics Advanced-Format import file (`Study2_Qualtrics_IMPORT_2026-09-11.txt`) plus a step-by-step post-import checklist (`Study2_Qualtrics_POST_IMPORT_CHECKLIST_2026-09-11.md` — Survey Flow, randomizer, timers, survey options, ~20 min) were assembled 2026-09-11 — no live Qualtrics UI build was attempted (judged higher-risk to automate unsupervised than to hand over an unambiguous spec) | No longer blocking on content or spec — just needs Britton (or anyone with Qualtrics access) to run the ~20-min import+checklist, plus the two confirm/override items below |
| Study 2/3 scales (5 total) | **4 of 5 fully resolved with quote-level/verbatim wording** (Trust, Fairness, Opportunism, WOM — WOM resolved 2026-09-04, Maxham & Netemeyer 2002's verbatim 3-item Favorable WOM scale, fetched directly from the paper's own Appendix A). Purchase Intention is substantially improved: the real 1991 Dodds, Monroe & Grewal appendix is still paywalled, but Grewal et al. (1998, *Journal of Retailing*, co-authored by one of the original scale's own authors) reproduces the 3 items verbatim in its own Table 1 — item 3 matches the project's existing draft, items 1-2 don't and have been swapped for the Grewal et al.-sourced wording as the new recommended default in `notes/2026-08-04-full-instrument-assembly.md` item 9 (2026-09-04). | **Down to one confirm-or-override** — WOM is done; Purchase Intention has a strong default in place, just needs Britton's sign-off (or a 1991-appendix pull if library access is handy this weekend) |
| IRB application package | **Draft content complete.** Britton completed a CITI refresher 2026-09-03 (new Record ID 79382211, McNeese-affiliated, expires 2029-09-03) — this resolved 2 of 3 flagged concerns (institution affiliation, expiration). **One item still open: it's still "Stage 1 - Basic Course," not the "Comprehensive" module McNeese's policy text names.** | **Down to one specific confirm-with-IRB-office question** — everything else in the package is ready |
| **IRB submission to McNeese HSIRB** | **Submitted 2026-09-08.** Awaiting HSIRB decision — turnaround unknown | **Waiting on HSIRB — nothing more to do here until they respond** |
| Study 2 data collection (Prolific, N target 360–600) | **Not started** | Depends on IRB |
| Study 3 data collection (Prolific, N target 300–400) | **Cut from paper scope (2026-09-08)** — IRB still covers it in case the cut reverses | N/A — not being run |
| Study 2 analysis (MANOVA/mediation) | Not started (no data) | Depends on data collection |
| Study 3 analysis (PLS-SEM) | Not started (no data) | Depends on data collection |
| Results sections (Study 1, 2, 3) | Not started — correctly, per project rule against writing results before real data exists | Depends on above |
| Discussion/Implications, Limitations/Conclusion | Not drafted | Depends on Results |
| Word-budget (8,000-word Emerald/JCM hard cap incl. refs/tables/figures) | Planning estimate ~7,010w with ~990w buffer (2026-08-13) — **built on placeholder estimates for unwritten sections; re-check once Results/Discussion are real** | No, but watch it |
| Citation-accuracy pass | One full pass done 2026-07-08 (caught a real author-list error); today's Consensus pass caught a second real error (Xia/Monroe/Cox misattribution) | No, but do one more full pass before submission |
| Model diagrams | **Done** (ChatGPT_model.png, leaner version, Tariff_Model_Lean) | No |

## Critical path to submission (do these roughly in this order)

1. **This week:** Get your CITI certificate number/expiration (only you can
   pull this — already done, see item 1 below) and confirm-or-override which
   Purchase Intention items to use — **RESOLVED 2026-09-07: real Dodds,
   Monroe & Grewal (1991) appendix pulled via your library access
   (`Literature/Dodds_Monroe_Grewal_1991_JMR_EffectsPriceBrandStore.pdf`),
   verbatim 5-item "Willingness to Buy" scale now in hand — no more wording
   uncertainty, see `notes/2026-09-07-purchase-intention-1991-original-
   resolved-library-pull.md`.** Only remaining choice: all 5 items, or a
   3-item subset (items 1/4/5 are the safest generic fallback; items 2-3
   reference "the price shown," which fits this study's price-manipulation
   vignettes well). Fairness, Opportunism, Trust, and WOM are all done — no
   action needed on any of those four.
2. **This week/early next:** Finalize IRB application package (fold in CITI
   number, finalized scale wording, realistic dates) and **submit to
   McNeese HSIRB**. This is the single highest-leverage action available
   right now — every downstream step depends on it, and its turnaround time
   is the one project timeline element Claude Code has no visibility into.
   **Britton: what's McNeese HSIRB's typical turnaround for a minimal-risk,
   Prolific-based survey/experiment? That number should drive everything
   else on this list.**
3. **In parallel with IRB review:** Build the actual Qualtrics instruments
   for Study 2 and Study 3 — as of 2026-09-11 this is down to importing
   `Study2_Qualtrics_IMPORT_2026-09-11.txt` and following
   `Study2_Qualtrics_POST_IMPORT_CHECKLIST_2026-09-11.md` (~20 min; content was
   already fully specified in `notes/2026-08-04-full-instrument-assembly.md` —
   this is implementation, not design work). Confirm blind-coding validation-pilot agreement
   analysis is actually complete (see flag above).
4. **Once IRB approved:** Launch the **Pretest** (N=150-180) and **Study 3**
   (N=300-400) in parallel — Study 3 doesn't depend on vignette stimuli, so
   it can start immediately. **Study 2 (N=360-600) cannot launch until the
   Pretest is complete AND analyzed**, since it may trigger vignette
   revisions. Typical Prolific turnaround for these sample sizes is usually
   days, not weeks, once live — the Pretest→Study 2 sequencing, not
   Prolific speed, is the real time cost here.
5. **Once data in:** Run analyses (MANOVA/mediation for Study 2, PLS-SEM
   for Study 3), draft Results sections for Study 1/2/3, draft
   Discussion/Implications/Limitations/Conclusion.
6. **Final week(s):** Full citation-accuracy pass (same rigor as the
   2026-07-08 pass), word-budget check against the real (not estimated)
   final draft, full read-through, submit via the AMS conference track.

## Open questions only Britton can answer

0. **(Resolved 2026-09-03 — no longer blocking)** Searched claude.ai's
   history for the 2026-08-13 session; not found in the cloud session list
   (see the ⚠ section above for detail). If you happen to have it in a
   local terminal session's history, worth a quick check and reconciliation
   — but the project is moving forward on today's Consensus.app-sourced
   scale answers in the meantime.
1. **CITI: down to one specific question — strong evidence found 2026-09-09.**
   Britton refreshed his training 2026-09-03 under McNeese's own CITI
   affiliation (Record ID 79382211, score 93/100, expires 2029-09-03) —
   resolved the institution-affiliation and expiration concerns. **Still
   Stage 1 - Basic Course, not the "Comprehensive" module.** Fetched
   McNeese's own published HSIRB policy page directly 2026-09-09
   (`mcneese.edu/policy/human-subjects-institutional-review-board-hsirb-policy/`)
   — its exact text: *"All researchers involved in research with human
   subjects must complete a CITI Program training module about human
   subjects protection, either 'Biomedical Comprehensive' or
   'Social/Behavior/Educational Comprehensive'"* — no mention of Basic
   Course/Refresher anywhere. Strong evidence the Basic Course won't
   satisfy this, not a confirmed final answer (policy pages can lag
   practice) — see `notes/2026-09-09-docket-recheck-partial-waf-block-and-
   citi-comprehensive-finding.md`. **Recommend just completing the
   Social/Behavior/Educational Comprehensive CITI module now** (same-day,
   self-paced) rather than waiting on an IRB-office confirmation, given the
   Oct 15 deadline.

   **⚠ Live, unresolved conflict (2026-09-09) — flagging, not resolving:**
   Britton stated directly in the 2026-09-08 evening session "I got the
   basic and I think that's all we need," treating this as already closed.
   That's the opposite conclusion from what McNeese's own policy page says
   above. Since the IRB package has already been submitted with Basic
   Course on file, this isn't hypothetical — worth Britton either (a)
   confirming directly with the IRB office that Basic Course was accepted
   in practice, or (b) completing the Comprehensive module proactively as a
   precaution. Not assuming either answer here — this is a compliance
   question, not a judgment call for an AI session to settle.
2. McNeese HSIRB's realistic turnaround time — this determines whether the
   Oct 15 deadline is actually reachable and, if not, whether to (a) push
   IRB submission literally today, (b) request expedited review if the
   design qualifies (minimal risk, no vulnerable populations, no
   deception beyond standard hypothesis-non-disclosure), or (c) start
   thinking now about whether Oct 15 is realistic at all.
3. ~~Fairness scale~~ — **resolved 2026-09-03**, Campbell (1999) Study 2
   two-item scale (r=.84), see `notes/2026-08-04-full-instrument-
   assembly.md` item 6.
4. ~~Purchase Intention~~ — **fully resolved 2026-09-07, including the
   5-item-vs-3-item-subset choice.** Real Dodds, Monroe & Grewal (1991)
   appendix pulled via library access, verbatim 5-item "Willingness to
   Buy" scale (not the Grewal et al. 1998 proxy), see
   `notes/2026-09-07-purchase-intention-1991-original-resolved-library-
   pull.md`. **Correction (2026-09-24):** this item previously still
   listed the 5-vs-3-item choice as outstanding — it was not. Britton's
   2026-09-07 call was to use all 5 original items, already documented
   in `Study2_Qualtrics_Instrument_READY_2026-09-09.md` Block 8 ("use all
   5 original items (not the trimmed 3-item subset)") and already built
   into the live survey — confirmed 2026-09-24 by grepping all 5 items
   directly in `Study2_Qualtrics_IMPORT_2026-09-11.txt`. Nothing left to
   decide here.
5. **Has the grad assistant completed the blind-coding worksheet yet?**
   Confirmed this pass: as of 2026-08-27 it was still an unfilled
   instruction sheet, not a completed comparison — no Gwet's AC1 computed.
   This is an external dependency (someone else's time, not just yours) and
   the Study 1 Method section's validation-plan claim needs this closed —
   worth checking on today, in parallel with everything else, since it's
   not on your own critical path to unblock.
6. ~~H3 (the interaction hypothesis)~~ — **resolved 2026-09-10.** Britton reviewed and
   gave a specific reversal instruction (compensatory/cue-substitution direction:
   attribution's fairness benefit is *stronger* under full pass-through, *weaker*
   under absorption — not the original "two good things amplify" framing). Literature
   check that night found Kelley (1972)'s compensatory causal schema as a strong,
   close match with no contrary evidence; see `notes/2026-09-10-h3-reversal-
   literature-check.md`. Already rewritten into
   `Introduction_and_Theory_DRAFT_2026-08-12.md` and
   `Tariff_Manuscript_Working_Draft_2026-09-04.md` — this tracker item was just out of
   sync with those files (caught during tonight's 2026-09-13 recheck, per the local↔
   mirror reconciliation logic in `notes/2026-09-11-local-mirror-reconciliation.md`).
   No further action needed.
7. Which banked/measured-but-unreported scales (if any) to add to the
   instrument for a future companion paper, per
   `notes/2026-08-13-design-confirmed-3x2-word-budget.md` — resolve before
   instrument build so it isn't a late change.
8. **Two small Qualtrics-build decisions, flagged 2026-09-11, still open:**
   (a) whether to flip the Opportunism item 2 anchors (it's the one item
   running Agree→Disagree while everything else runs Disagree→Agree — built
   as-specified/unflipped for now) vs. reverse-score it in analysis instead,
   and (b) whether attention-check failure should flag-only (built default)
   or hard-terminate the survey. See
   `Study2_Qualtrics_POST_IMPORT_CHECKLIST_2026-09-11.md` for both. Neither
   blocks building/importing the survey — both are one Branch-If/choice-order
   tweak to make after import, whenever the call gets made.

## Research tooling note
Britton has a paid Consensus.app subscription (see memory:
`reference_consensus_app.md`) — used today for the scale-verification pass
above. Good next use: verifying Campbell (1999)'s actual fairness-item
wording directly, and any citation-accuracy spot-checks during the final
pass in step 6 above.

- **2026-10-01 (re-check of the deadline discrepancy above):** Re-read the squarespace CFP PDF text — it
  still says "Submission Deadline for Initial Full Manuscripts: October 15, 2025" and JCM portal "June
  15-August 15, 2026". A fresh WebSearch snippet again claimed the Emerald page says 15 Oct 2026 (opens 15
  Aug 2026); Emerald page still returns 403 to automated fetch. Conflict unresolved — nothing new. 14 days to
  Oct 15. Britton needs to open the Emerald CFP page himself.

- **2026-10-02 (deadline discrepancy, third recheck):** A WebSearch result again states the JCM special issue "closes October 15, 2026" (the ResearchGate title for the same CFP reads "Submission Deadline: August 15, 2026"). ams-web.org's special-issue page now returns 404. Two readings of the same CFP still conflict; nothing new that resolves it. 13 days to Oct 15. Britton should open the Emerald CFP page himself — this remains the single most consequential open item for this paper.

- **2026-10-03:** JCM deadline conflict likely explained: aggregator + search snippet say submissions OPEN Aug 15, DEADLINE Oct 15 via ScholarOne. This may contradict the 'June 15-Aug 15 window already closed' bullet above (unverified; primary CFP unreachable). See `notes/2026-10-03-jcm-deadline-discrepancy-explained-window-opens-aug15.md`.

## 2026-12-23: corrected manuscript copy and source audit

`Tariff_Manuscript_Working_Draft_2026-12-23.md` fixes factual errors found in the 09-04 draft. Several
Study 1 artifacts are from 2025, not 2026. See `notes/2026-12-23-manuscript-source-audit.md`.
Whether the Oct 15 JCM submission went in is not recorded in this repo.
