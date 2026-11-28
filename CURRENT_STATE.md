### Keyboard correction following visual inspection

Preview `dpl_87u7QZBNFkAWPXi4mhRG3SQ6c87x` at `efb2f20f8af399e5d8244da9ebc05cbf241817ee`: actual normal-motion browser screenshots confirmed readable chapter card and settled content notice above fade, Escape returned focus to Content note. Pressing Return on focused Content note incorrectly started the chapter because the global advance shortcut consumed Enter before the native button. Added #card to native-control shortcut exclusions; existing keyboard regression must now open, exit and reopen the note before skipping. Initial quality 46192255446 was still running; second-head quality 46192559681 queued. CodeRabbit explicitly reported rate-limited, so no independent review yet.

### PR #40 visual follow-up

Exact initial implementation head `76db0dda67fde090d0e45ae5674a97bdb41ed97b`, preview READY `dpl_DaTLqwTjKvWnu2MjZXZaMofrjK9J`. Live browser: activated content note, returned, entered Walt, keyboard Front door → Leave before card; epilogue on Saturday showed June planning for tomorrow and Walt “Tomorrow. See what happens.” Inspected both gameplay frames. The chapter card and content-note screen were black in the actual browser despite the controls being accessible: persistent scene fade was stacked above both. Corrected only their visible stacking and Escape return; added stacking/focus assertions and screenshots, extra late-stop and put-aside cases. General overlay races remain BF-005. Initial head quality 46192255446 and reduced-motion 46192255437 in progress at inspection. CodeRabbit announced free review rate limit; review requested but no affirmative independent exact-head receipt yet. No paid services; no merge pending latest exact-head green, review and visual check.

## Milestone 0B — Walt agency (BF-001; implementation branch, 28 November 2026)

Verified baseline: main and production both `288ffe0c0678eee6a6a27ca304a7afdad2ff1fdf`, Vercel READY `dpl_3qsjuJmPH95jPSrBcGyPgBZnqcdA`. Exact main push [quality 46190243758](https://github.com/RileyTheRiler/being-found/actions/runs/46190243758) passed 48/48; built Story artifact 15280928043. Starting handoff `9d1c4ca1abab3f527089515ca01bd856a23bcd84`, branch `fix/story-walt-agency`. Live browser reproduction on production: chapter-start card lacked a content note; after rendered dialogue and opening choice, front door click did not offer Leave and keyboard hotspots excluded door. Starting the epilogue without completing Walt, then activating Front door → Head out, June asserted “He did it, you know. Sunday.” despite the Saturday HUD. This is a direct epilogue entry test, not a performed Walt skip (the old notice/skip was absent).

Implementation: allow ordinary departure immediately after the introduction; Walt confirms whether to make, decline or postpone the card and can stop mid-preparation or put it aside; reading aloud optional, no success gate, respectful picture-card refusal, optional sanding. Store distinct completed/incomplete/declined/skipped visit outcomes and card status (postponed is incomplete). The next Saturday precedes Rosie’s birthday on Sunday; dialogue reports intentions only, unknown v1 visit outcomes use neutral dialogue, obsolete unconditional toast Notebook claims are marked unavailable. Current chapter skip via content note/Pause/Chapters with legacy restoration and completion save; focused chapter cancellation prevents outgoing card/input from advancing after skip. General overlay ownership (BF-005) remains separate. Story-only runtime, no Classroom changes.

Local clone, production build, JS parse (29 blocks), Python test compilation passed; local Playwright Chromium binary unavailable. Authored deterministic `editions/story/test/qa_walt.py` for early exit, decline, postpone, stop, card completion without rehearsal, notice/Pause/title Chapters skip, replay and legacy unknown; seven viewport sizes with real controls, witness/Notebook, Classroom keys and screenshots. Tests wired into quality and qa_all, not yet proven green. Keep draft until exact-head CI, independent adversarial review, visual sign-off, then fixed-head merge, postmerge CI and exact production verification. No human validation or paid review.

## Milestone 0A — merged and deployed; post-merge CI check outstanding (28 November 2026)

PR #39 reviewed head `f96160b2579d901401feab5a1ce2ed1546712f75` passed quality [46188523070](https://github.com/RileyTheRiler/being-found/actions/runs/46188523070) 48/48 and reduced motion [46188523073](https://github.com/RileyTheRiler/being-found/actions/runs/46188523073). Logs explicitly confirm both retention cases, all four migration modes, all seven doorstep outcomes plus legacy and alternate disclosures, replay and resume. Both CodeRabbit threads resolved; review finished, no new actionable findings. Final artifact 15280754616 inspected (eight nonblank captures at 390x844, 1180x820, 1280x800, 1440x900); two black transition frames excluded. Owner gave positive preview feedback and authorized proceeding. Visual gate accepted on exact-head compiled CI screenshots plus owner preview feedback; independent live interactive browser access unavailable. Not equivalent to physical AT, clinical or lived-experience validation.

Merged PR #39 at `288ffe0c0678eee6a6a27ca304a7afdad2ff1fdf` with expected head. GitHub main and public production alias verified at that exact SHA; Vercel READY `dpl_3qsjuJmPH95jPSrBcGyPgBZnqcdA`. Public Story and Classroom returned HTTP 200; Story 379089 UTF-16 code units, FNV-1a 581d742a, matched reviewed preview. Post-merge workflows at inspection: not yet listed for merge SHA. Verify successful exact-main quality before beginning runtime changes. PR #39 receipt is canonical release evidence.

This handoff is on `fix/story-walt-agency`, a separate branch from the merged production SHA; only documentation changed, no new gameplay. Next: 0B first focused PR for BF-001 Walt agency and truthful epilogue. Read 94-ch5-walt.js, 95-ch6-outside.js, controller checkpoint/skip logic, and audit calendar/time references across all chapters. Current source confirms door Leave requires toastDone, epilogue unconditionally claims twice-delivered toast even on skipped Walt, and Tuesday/Saturday/Sunday chronology conflict. Reproduce in browser, then add early respectful exit, explicit acceptance/decline/stop before and during card, accessible content notice/skip, accurate visit outcome flags and witness-only dialogue, conditional Rosie references and consistent chronology. Legacy unknown remains unknown; no manufactured success. Preserve all 0A regressions, edition isolation and existing completed path. Keep BF-005 overlay ownership a separate focused PR (planner stale 400ms cleanup, chapter/dialogue race, duplicate HUD/title controls, keyboard focus). Do not change speed or force communication practice. After both 0B releases, BF-011 automated accessibility before major UI redesign. See SUBSTANTIAL_REDESIGN.md for all gates and rubric. No paid services or human validation without owner authorization.

## Milestone 0A — title selector regression and portable review evidence (28 November)

Head `a97515e290d19b97df697a1aa797ecdbb33421f6` quality [46162193912](https://github.com/RileyTheRiler/being-found/actions/runs/46162193912) failed at quit_to_title after the first immediate-refresh branch had already earned Time, confirmed unchanged checkpoint, reloaded, opened the essay, and restored the older witness state. Playwright strict mode found both the visible title Notebook and the underlying HUD Notebook. Failure diagnostic shows essays ['about','time'] and screen title. Reduced motion 46162193878 succeeded; chapter smoke and four resume cases passed; subsequent new cases not reached. Scoped title/HUD controls explicitly, retaining all assertions. The duplicate control exposure is a BF-005/BF-011 accessibility issue, not a persistence failure; defer runtime UI ownership to the approved follow-up. CI now exports the exact built Story HTML and regression script as a short-lived artifact so local Chromium review need not depend on DNS or a paid browser. CodeRabbit acknowledged review finished at #issuecomment-7241820357; original thread still unresolved and no affirmative exact-head approval verified. No production promotion pending full quality, review, and interactive visual verification.

## Milestone 0A — quality failure investigation (28 November, continued)

Exact head `a2b893b284a95fa28322d1e2cfabf190f576c066` quality [46128016752](https://github.com/RileyTheRiler/being-found/actions/runs/46128016752) failed in the new mid-chapter Notebook test before reaching the persistence assertion: Close the planner locator timed out. The build, parse, all Story chapter smoke, four checkpoint resume cases and eleven doorstep/disclosure cases passed; reduced-motion [46128016763](https://github.com/RileyTheRiler/being-found/actions/runs/46128016763) succeeded. Artifact 15256512588. The specific failed interaction was not captured on this run. Local Chromium isolated reproduction of the exact planner close callback showed the 400 ms stale cleanup can erase a replacement planner while its show class remains set. This is evidence of the BF-005 defect, not proof of the particular CI failure's cause. The Notebook regression now waits for the preceding planner DOM to detach before progressing, tests first-unlock refresh unchanged, and captures screenshot and state diagnostics on failure. Rapid overlay ownership correction belongs in 0B; no runtime overlay changes in 0A. The focused Notebook cases run first within qa_doorstep.py; BF_NOTEBOOK_ONLY=1 selects them locally. Main/production reverified unchanged at 836046d853249a699f5c81d7a23972ad642d1959, production READY dpl_DJ9yAbNEEJB3Bso2GwM6BczAPDNx. Independent review requested again. No merge until new exact-head CI and review plus visual sign-off.

## Milestone 0A — Strategy B / BF-002 (draft, 28 November 2026)

Read [the substantial-redesign roadmap](editions/story/design/SUBSTANTIAL_REDESIGN.md) for the amended order and acceptance criteria. PR #39 remains draft on `fix/story-doorstep-attribution`. At start, independently checked main and production `836046d853249a699f5c81d7a23972ad642d1959`; production READY `dpl_DJ9yAbNEEJB3Bso2GwM6BczAPDNx`, public alias matched. Pre-change head `58be977e1dbca061cd3abcdd7a70d7efa47c3e27` quality [46109210382](https://github.com/RileyTheRiler/being-found/actions/runs/46109210382) passed 47/47; reduced-motion run 46109210314 succeeded. Outstanding CodeRabbit discussion r4726144073 independently read and source-confirmed. These checks do not validate subsequent commits.

Implementation commit `260eb4927067c58fad6de52b210f71f2a12c4e99`: dedicated versioned Story-only essay discovery store, immediate writes at G.note, valid IDs only, idempotent migration from current legacy save and chapter entries, independent route restore. Legacy notebook arrays remain in snapshots for compatibility. Unknown versions are not overwritten; malformed data recovers from valid historical IDs, storage failure keeps session discoveries. Follow-up fixes accessible-name matching in the new regression and adds a storage-failure explanation. Starting a new story retains discoveries; intentional deletion requires clearing Story save and discovery keys together (no in-game clear-all action identified). No Classroom changes.

Extended `qa_doorstep.py` in existing CI/manifest to exercise Time discovery before checkpoint, immediate refresh, title Notebook, Continue, Chapters Play, new story, close/reopen tab, legacy/snapshot-only migration, malformed/unknown/unavailable storage, duplicate IDs, witness and Classroom isolation. These new checks have been authored, not yet demonstrated passing. Initial implementation CI runs 46127834002 and 46127834000 were in progress; recheck exact latest head. Local GitHub DNS prevented checkout; browser service balance is exhausted; no fresh player-facing red run or exact-head visual sign-off in this session. Prior review reproduced the replay loss; the title/reload loss is source-confirmed. Keep PR draft and do not resolve review or merge until exact-head CI, independent review and visual verification. Next: verify 0A, then 0B Walt/overlay. Human validation remains pending.

## Independent review corrections · 24 November 2026

Review baseline: `bcff395487157d5057ed3246a5e836439331e67a`. Guided room checkpoints now use tab storage. On reload an existing persistent Rooms record takes precedence. Leaving Walt ends the classroom controller. Leena’s recap retains each distinct reply and separates speech from observed actions. The wide cart label is anchored above its outline. The pilot rubric accepts accurate attribution on the actual route, including leaving a note without a resident account.

Regression evidence and final release receipt belong to the implementing pull request. Verify the current main push run and production commit before using a build for review. Next milestone: compensated editorial review, physical screen-reader and switch sessions, and first-time learner observations. Keep participant records private. Classroom preview.

## 8.5.4E post-merge verification and facilitator handoff

GitHub’s repository Actions listing filtered to `event=push` and `branch=main` confirms both quality runs completed successfully. Each browser-regression job passed all 46 steps, including reduced-motion checks.

| Merge | Exact push commit | Quality run |
| --- | --- | --- |
| Gameplay PR #30 | `a622e0f749768f11c6df21f9779f16dcdd79426f` | [45465950191](https://github.com/RileyTheRiler/being-found/actions/runs/45465950191) |
| Documentation PR #31 | `89d075ae50306bc6b99a216b42bed953c802732d` | [45468207520](https://github.com/RileyTheRiler/being-found/actions/runs/45468207520) |

At verification, production deployment `dpl_CbJHaLcRYiPLkKTRFYj7cnn9n9oH` was READY at the PR #31 merge. The alias record assigned it `being-found.vercel.app`. These receipts apply to the commits above.

The facilitator sheet, pilot protocol and device checklist now follow the guided consent exits and single-activation rules. Use a private copy of the observation template. Next work requires compensated bipolar lived-experience feedback, physical TalkBack/VoiceOver/switch observations and first-time learner sessions. The feedback log and observation sheet contain zero sessions. Keep the fictional classroom preview designation.

# 8.5.4E Leena inspection-feedback technical release receipt — 2026-11-24 UTC

**Gameplay PR:** [#30](https://github.com/RileyTheRiler/being-found/pull/30) merged after code and screenshot review. Fixed-head gameplay merge `a622e0f749768f11c6df21f9779f16dcdd79426f` from reviewed branch head `043a3ed87388018940e78f67fb2fea2c67a3293b`, based on prior main `c8b2840d167fa6fd2d6f879b867033ad887be950`.

**Exact-head technical checks:** [quality Actions #45464083512](https://github.com/RileyTheRiler/being-found/actions/runs/45464083512) completed **success, 46/46 steps**; [reduced-motion Actions #45464083649](https://github.com/RileyTheRiler/being-found/actions/runs/45464083649) completed **success** at the same head. Five-viewport [QA screenshots #14955227070](https://github.com/RileyTheRiler/being-found/actions/runs/45464083512/artifacts/14955227070) were downloaded and visually inspected at 360×640, 390×844, 820×1180, 1180×820 and 1440×900; compared to 8.5.4B #14742465897 and 8.5.4D #14845979615. No new blocking overlap or hidden character face found; normal small-phone scrolling remains necessary. Vercel preview `dpl_3bvPSFHJt27272CsKWDuw2WhZrX2` READY at the exact reviewed head.

**Production verification:** GitHub `main` independently read as `a622e0f749768f11c6df21f9779f16dcdd79426f`; Vercel production deployment `dpl_Hi1QTwY6GijJoLuiZKkf1jXA4EkC` READY with `githubCommitSha` matching main. Vercel alias record verified `being-found.vercel.app` attached to the deployment. **Postmerge main GitHub Actions are not independently confirmed in this receipt**: the available commit-workflow query only returns PR-triggered runs, not push-triggered main runs. Do not infer success from the PR or Vercel statuses alone. Verify a postmerge main Actions run by ID when obtainable.

**Scope:** The progress line now counts physically examined library objects from `inspected`, not optional conversational responses recorded in `seen`; it says `Objects inspected: N of 3 (optional)`. Five-viewport Chrome QA covers initial/each/replay counts, keyboard-only inspection without response and early departure. Leena's original visual props, outlines, nonspatial controls, witness-aware debrief, consent, private-phone boundary, dated recollections, save schema, Guided Noor → Dele → Walt route, flats/visits, character animation and main renderer are unchanged.

**Limits:** This is a technical fictional classroom preview, **not compensated bipolar lived-experience validated or classroom-pilot approved**. Physical TalkBack, VoiceOver, switch access, formative participants and independent compensated bipolar review remain unperformed. `reviews/LEENA_REVIEW_PACKET.md` and `reviews/leena_feedback_log.csv` remain templates until genuine review. Documentation-only follow-up commit requires its own commit/CI/production verification.

---

# 8.5.4B Leena illustrated-library technical release receipt — 2026-11-22 UTC

**Gameplay merge:** [PR #23](https://github.com/RileyTheRiler/being-found/pull/23) merged to `main` at `50fb98c5114e7e0341a4d2bf844d33a6c03a77d3` from exact reviewed PR head `74239ff5ec6d46d38a9ed8e4d1a2f073d6793a02` (starting main `c42386eb7d632dcf3106e81e33879e29e92d679b`).

**Pre-merge technical gate:** [quality Actions #44991010450](https://github.com/RileyTheRiler/being-found/actions/runs/44991010450) **success, 46/46 steps** at the exact head; [reduced-motion #44991010382](https://github.com/RileyTheRiler/being-found/actions/runs/44991010382) **success**. Preview Vercel `dpl_4oNfPMf91QmBFoXrbBarXXGHS3xA` READY with matching `githubCommitSha`.

**Screenshot review:** [QA artifact #14742465897](https://github.com/RileyTheRiler/being-found/actions/runs/44991010450/artifacts/14742465897) captured 360×640, 390×844, 820×1180, 1180×820, and 1440×900. Compared scene/full-screen images side by side to [PR #19 screenshot artifact #14699018942](https://github.com/RileyTheRiler/being-found/actions/runs/44883737707/artifacts/14699018942). Leena's face remains visible, the calendar/cart/phone are illustrated and associated with separate controls, no blocking overlap; narrowest phone requires normal dialog scrolling to reach lower controls. Illustrations do not claim a fully navigable 3D library.

**Post-merge technical gate:** `main` quality Actions [#44991711719](https://github.com/RileyTheRiler/being-found/actions/runs/44991711719) **completed success, 46/46 job steps** at the exact merge SHA. Vercel production `dpl_9nDmzc2BVkbTBVgrRALHLqqLMPfi` READY, target production, `githubCommitSha=50fb98c5114e7e0341a4d2bf844d33a6c03a77d3`, public alias `being-found.vercel.app` verified pointing at this deployment. Post-merge quality and production release metadata are verified for this exact gameplay merge. Any later documentation-only commit must be verified separately.

**Implemented:** deterministic editable wide/mobile SVG library scene generated by `leena_library_art.js` during `postbuild.js`; clearly faced Leena, calendar/cart/phone, responsive hotspots, visited state, object-detail images, and equal nonspatial keyboard buttons. The actual browser suite covers Leena's observation vs communication vs inference debrief, voluntary disclosure, early leave/refusal, both independent dated recollections, replay, heading visibility, focus restoration, reduced motion and axe. **Unchanged:** Noor→Dele→Walt guided route, five flats, visits, global renderer, save schema, consent parity and character animations.

**Ethical and accessibility limits:** fictional classroom preview only; **not independently bipolar lived-experience validated or classroom-pilot approved**. `reviews/LEENA_REVIEW_PACKET.md` and `reviews/leena_feedback_log.csv` remain unfilled/preparatory. Paid independent bipolar lived-experience review, physical TalkBack, VoiceOver, switch access and formative participants remain pending. Older development-branch notes below are historical, not the live release record.

---

# Issue #20 implementation branch — not yet released

Focused `feat/issue-20-leena-illustrated-library` branch, based on verified `main` `c42386eb7d632dcf3106e81e33879e29e92d679b`, replaces the optional Leena CSS silhouette with editable generated SVG art in two responsive compositions. Adds a list of ordinary object controls alongside anchored visual hotspots, small prop inspection illustrations and browser assertions. This is **not** evidence of technical QA, lived-experience validation, a merge or production release. Verify PR head Actions and visual artifacts before promotion. No changes to main renderer, FLATS/VISITS, guided protections, or saves.

---

# Current verified release — 8.5.4 Leena interaction integrity (2026-11-21 UTC)

**Merged gameplay PR:** [#19](https://github.com/RileyTheRiler/being-found/pull/19), code merge `f0d0b888405faabfdf4f9f1f26f1cb339aa08496` (after PR #18 `8f0463ad9c383fb1aaf0ced7fd81e63ba7e1686a`). Source-checked `main` at exactly `f0d0b888405faabfdf4f9f1f26f1cb339aa08496` after merge.

**PR head technical evidence:** `193ca71e29f9a7ba9b03596f3d33a32e8199ee74`; [full quality Actions #44883737707](https://github.com/RileyTheRiler/being-found/actions/runs/44883737707) **success 46/46 steps**, and [reduced-motion Actions #44883737627](https://github.com/RileyTheRiler/being-found/actions/runs/44883737627) **success**. Exact-head Vercel preview `dpl_ExsNhkiX1HuUkDX34gTtNdQFJJCJ` READY (preview, not production).

**Post-merge evidence:** `main` [Actions #44884594628](https://github.com/RileyTheRiler/being-found/actions/runs/44884594628) **completed success 46/46**, exactly `f0d0b888405faabfdf4f9f1f26f1cb339aa08496`. Vercel production `dpl_3fhesYbJLJLRGqGAPuKihLXo4NYW` **READY**, `target=production`, `githubCommitSha=f0d0b888405faabfdf4f9f1f26f1cb339aa08496`; `being-found.vercel.app` alias points to that exact deployment, verified after Actions completed. These checks **do not** establish a subsequent docs-only deployment.

**What shipped:** optional early dialogue with Leena; object inspection tracked separately from Leena's words; no inferred memories/diagnosis on leave; no unconsented private message reading; heading-first scroll restoration on phones; additional 360×640, phone/tablet/desktop branch QA and screenshots. No changes to FLATS/VISITS, mandatory Noor→Dele→Walt, save schema, input parity, consent or motion renderer. QA screenshot artifact `being-found-qa` ID `14699018942` reviewed; early-leave 390×844 heading is visible after fix. 
**Open:** [issue #20](https://github.com/RileyTheRiler/being-found/issues/20) for coherent spatial library art/interaction, independent paid bipolar lived-experience editorial review, physical TalkBack/VoiceOver/switch-control and participant pilot. `reviews/LEENA_REVIEW_PACKET.md` plus `reviews/leena_feedback_log.csv` are prepared but **no human review recorded**. Release remains **fictional classroom preview, not validated nor pilot approved**.

The pre-merge issue #17 branch notes below are historical and are superseded by this release receipt. No new clinical or lived-experience representation has been approved.

---

## 8.5.4 follow-up review in progress — actual baseline is merged PR #18

`main` was confirmed at `8f0463ad9c383fb1aaf0ced7fd81e63ba7e1686a` with Vercel READY production deployment `dpl_52KPihnFb3Fnk6SUYeAtyUxnXP5A` and matching public alias. The older Issue #17 section below is historical, not a current merge status. Focused branch `fix/8.5.4-leena-evidence-debrief` corrects the debrief's unwitnessed-observation assertions, permits optional early conversation, and adds branch-matrix QA plus a *blank* independent review packet/log. Full branch Actions, preview and release verification are pending. Visual library fidelity, compensated bipolar lived-experience review, physical-device/AT testing and participant validation remain open. Classroom preview; no unreviewed narrative validation.

## Issue #17 — Leena optional story, validation pending

`feat/issue-17-leena-optional-story` branches from `main` `d0d166ce280d72b8a2326fb6e7863632731b3bee` after PR #15. Leena is a standalone Rooms entry, not a sixth flat, tenth FLATS slot or mandatory guided chapter. No save/version/consent-engine mutation. Regression includes devices, keyboard/modal focus, refusal, recollections and replay. Human lived-experience, independent accessibility and pilot validation remain outstanding. Do not describe the fictional account as validated or approved for classroom use.

# Being Found — current state

## 8.5.3 guided front-door reduced-motion fade — focused PR #15 (2026-11-21 UTC)

- Baseline for this change is **merged PR #14**, GitHub `main` `e8731d255b0446e7c9fac7748ce1772ff2c7be2e` (lying-bed renderer and its eight viewport/role screenshots). Vercel production `dpl_2DcfKEwopkKWn6yiv6y8qtZsmoeS` READY and `being-found.vercel.app` alias verified for this SHA. Main [Actions 44866602780](https://github.com/RileyTheRiler/being-found/actions/runs/44866602780) was still completing at writing; post-merge receipt must record its eventual conclusion.
- Draft [PR #15](https://github.com/RileyTheRiler/being-found/pull/15) independently reproduces a presentation-only `fade()` wait on the *real guided Noor front-door action* with browser reduced motion: initial red [Actions 44866142650](https://github.com/RileyTheRiler/being-found/actions/runs/44866142650) observed midpoint **0.755s** and completion **1.855s**.
- Focused correction to `src/index.html`: when `calm()` indicates reduced motion, skip only the transitional overlay/timers and invoke the scene-change callbacks directly; ordinary motion retains the exact 900/2300 multiplied pacing timers. The actual browser check [Actions 44866286975](https://github.com/RileyTheRiler/being-found/actions/runs/44866286975) observed reduced midpoint **0.039s**, completion **0.046s**, and ordinary midpoint **0.836s**, completion **1.936s**. No dice/capability mechanic, mood-speed penalty, consent, silence, authored choice, save, or optional Rooms behavior changed.
- `qa_reduced_motion_fade.py` checks the guided front-door path under reduced/normal motion and continued guided route; included in `qa_all.py`, `.github/workflows/quality.yml` and a dedicated audit workflow. **PR #15 is not production** pending final exact-head complete QA, Vercel preview, review, merge and post-merge production/Actions checks.
- Full classroom pilot, physical iPad, independent assistive-technology testing and lived-experience validation remain outstanding. Classroom preview only.

## 8.5.3 lying-pose review branch (2026-11-21 UTC)

- **Current verified public production:** PR #13 merged to `main` `dfe124e6e525bd325f60c7a05eb6e62d5f6404ac`; main [Actions run 44689935919](https://github.com/RileyTheRiler/being-found/actions/runs/44689935919) passed 43/43; Vercel `dpl_KfVvQYwgHudy7BJuFpEzkgBVMQxv` READY, production alias `being-found.vercel.app` and Git source SHA matched. PR #13 final release receipt overrides older pending-status notes in this document.
- **Unmerged draft [PR #14](https://github.com/RileyTheRiler/being-found/pull/14):** lying main resident and authored lying NPC shown under bed duvet with pillow-anchored existing rig head, no second upright sprite. New browser regression first failed in uncorrected build ([Actions 44864860243](https://github.com/RileyTheRiler/being-found/actions/runs/44864860243)); corrected branch is undergoing exact-head CI, multi-viewport screenshot review and preview verification. Do not claim merged or deployed from a PR preview.
- **Next independent audit:** reproduction of remaining `fade()` reduced-motion transition waits on the actual guided path; source timers alone are insufficient evidence. Then seated/rising NPC visuals and touch/keyboard/overlay/orientation accessibility. Maintain all 8.5.2/8.5.3 protections. Physical devices, assistive technology, compensated lived-experience review and human pilot remain incomplete. **Classroom preview only.**

## 8.5.3 follow-up verification (2026-11-19 / 20 UTC)

- The more recent [merged PR #12](https://github.com/RileyTheRiler/being-found/pull/12) supersedes the pre-merge status below. **Verified production main:** `728fad2c2e07f79686becf7118362aa4412508e9`. [Actions run 44681370289](https://github.com/RileyTheRiler/being-found/actions/runs/44681370289) succeeded, 42/42 quality steps. Vercel `dpl_7k6FrCMmUTyoB3hjmNKhyc4Jdn5b` READY in production, commit metadata matched exact main SHA. Tablet portrait Guide fixes are merged and automated-browser tested; physical iPad and screen-reader checks remain open.
- **Current focused review branch:** `fix/8.5.3-reduced-motion-walt-dwell`: Walt presentation-only transcript waits under `prefers-reduced-motion` removed, with phone/desktop reduced-motion and ordinary-motion browser regression `qa_reduced_motion_walt.py`. This branch is **not production** until its PR, full CI and Vercel are separately verified.
- **Classroom status:** preview only. Consent/exit, guided non-capability controls, title focus, axe, saving and Rooms must remain regression gates. Next independent tasks: seated/lying pose visual review and remaining touch/focus/orientation audit, with human-device/assistive-technology and compensated lived-experience review ahead of any classroom approval.


Updated 2026-11-19. Read `HANDOFF.md` first. Source of truth: GitHub `main`, not a previous review hash.

## Release

- Source/production version: **8.5.3 classroom preview**, not classroom-approved. [PR #11](https://github.com/RileyTheRiler/being-found/pull/11) merged as `2cedf2db031186aa04d37973ee957a893b44d314`; [post-merge Actions 44678112076](https://github.com/RileyTheRiler/being-found/actions/runs/44678112076) passed 41/41 steps and Vercel deployment `dpl_AZuqff3xLua16aH4TZCDXpNMUfib` was READY with `being-found.vercel.app` assigned at that exact SHA. A separate tablet Guide follow-up is on branch `fix/8.5.3-tablet-guide-targets`, not yet verified or deployed.
- Safety PR: [#3](https://github.com/RileyTheRiler/being-found/pull/3), merged to main as `989e2ebcc60362b7a38a646343fdff41333878ad`.
- Branch validation: [GitHub Actions run 44581670898](https://github.com/RileyTheRiler/being-found/actions/runs/44581670898), **38/38 steps successful**.
- Initial production verification: Vercel `dpl_TSRKwixNzhL8vMZ1wq9kdqzDDdnk`, target production, READY, exact merge SHA and alias `being-found.vercel.app`. This is a historical release verification, not a claim about any subsequent deployment.
- Post-merge main workflow: [run 44583201971](https://github.com/RileyTheRiler/being-found/actions/runs/44583201971); check current result.
- Browser scope: automated headless Chrome checks at phone, tablet, and desktop viewports. **No independent physical-device, screen-reader, classroom, or lived-experience validation.**
- Vercel: feature branches produce preview deployments; `main` currently auto-promotes to production. A protected release-only production branch remains **proposed, not activated** (see `RELEASE_PROCEDURE.md`).

## Review findings — current verification status

| Finding group | Status | Evidence or remaining work |
| --- | --- | --- |
| Guided/pilot dice and heavy holds | Fixed by code and automated tests | `flags.js`, `dice.js`, guided route QA and flag tests |
| Guided/pilot mood-speed penalty | Fixed by code; browser/device parity only partly verified | Native navigation deterministic ±10% regression, isolated fixture; no human speed validation |
| Dele automatic entry after ending | Fixed by automated route QA | Guided Dele → Walt, no forced authored day |
| Dele boundaries and immediate revisit controls | Fixed by automated consent QA | All four outcomes checked, ending/summary/room controls gated |
| Dele outcome histories and save compatibility | Fixed by automated regression | Append-only chronological encounter history under existing v1 storage key |
| Neutral guided sealed styling, labels, three chapters | Fixed by scripted regression | Route and CSS checks |
| Old Rooms dice assertions | Fixed by regression | Real title Rooms → Noor → Go in route; dice Try remains tested |
| Version/commit stamp and preview notice | Fixed in build/code | Visible title metadata; Vercel deployment commit checked |
| Release-only Vercel production branch | Partly fixed | Documented release procedure; account-level production branch switch not configured |
| Title keyboard modal and axe-core serious/critical audit | Implemented on 8.5.3 PR #11, release gated | Title modal focus and 18 axe-core checkpoint audits (9 stages × 2 viewports); focus/contrast/ARIA/name corrections; verify PR/main CI and Vercel exact SHA; real assistive-tech and target-size review remain |
| Tablet guide, lying/seated NPCs, reduced-motion waits | Tablet portrait Guide fix in unverified review branch; others open | Regression for 820×1180 portrait, 1180×820 landscape, 390×844 return, target dimensions and Guide focus; no real-device/AT signoff |
| Same-place educational comparison of changed possibilities | Open — design decision | Prefer testing a second authored Noor day; do not add a new branch before design approval |
| Narrative accuracy and mandatory reading load | Open | 8.5.4 reproducible count, clinical and philosophical editorial pass |
| Pilot deterministic contexts and instrument | Open | 8.5.5 controlled allocation and anonymous scoring |
| Rendering architecture and upper-body rig | Partly fixed | PR #9 preserves sofa articulation; torso/leg seam, hand-to-phone choreography remain |
| Human accessibility, participant and lived-experience validation | Not verified | Required before claiming classroom readiness |

The complete 21 original plus nine delta-review findings are **not exhaustively audited individually here** because the full November 18 delta-review source file was not available in repository or current file search. Do not infer a 30-item fixed tally from this grouped table. Reconcile the original review item IDs when its full source is attached.

## Next action

Review and fully validate `fix/8.5.3-tablet-guide-targets`: new portrait-dock routing and Guide-target CSS, browser resize/geometry/focus test, prior 8.5.2 consent and all 8.5.3 regressions. Merge only after a green exact-head CI and verified Vercel preview. The production branch still tracks `main`, so after merge verify Actions, commit metadata and production alias again. Then address reduced-motion action waits and lying/seated NPC representation in separate changes. Real-device/screen-reader, paid lived-experience review and participant pilot remain mandatory before classroom approval.
