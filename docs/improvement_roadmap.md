# Virtual FPGA Boards — Improvement Roadmap

*Drafted 2026-05-19 · Updated 2026-08-05 · Status: living document — the strategy source of truth · Companion to CHANGELOG.md / CONTRIBUTING.md*

A comprehensive, impact-weighted roadmap covering improvements from two perspectives:

1. **User-facing** — UX, performance, presentation, persistence, features.
2. **Developer-facing** — architecture, DRY, type safety, documentation, tests, tooling.

Each item lists *why* it matters, *what* to do, *which files* are touched, a rough effort estimate (XS / S / M / L / XL), and a *done-when* acceptance criterion. Tier numbers reflect impact-weighted priority, not strict execution order; see [Current focus](#current-focus) for the live queue ("Suggested merge order" at the end is the historical 2026-07 sequencing) and "Dependencies" for required ordering constraints. Completed cards are condensed to a one-line stub here, with full shipped detail in [roadmap_delivered.md](roadmap_delivered.md).

---

## Current focus

*Updated 2026-11-03 — the live execution view; the tiers below are strategy and delivered
history. This section says what is in flight, what is queued in what order, and what was just
decided. Update it when an arc starts, ships, or changes order.*

> **Standing rule (2026-08-05):** an arc does not start execution until it has a card in this
> document — a one-paragraph stub linking its plan doc suffices. (The 2026-07 arcs U39–U41 and
> U44 were planned in standalone docs with no card here, which is how this file went stale and
> why card IDs were being reserved by cross-references between plan docs. This rule and the
> ID-allocation note below close that gap.)

### Now — U56, upstream board-sync repair: released as v0.24.0

> **Released as v0.24.0, "the board-sync release", on 2026-11-03**, every phase merged by
> 2026-11-02 — the whole arc, ahead of the peripherals (Rick: "U56 should come next, and we
> need the full arc"). Its first phase was a security fix: the Amaranth and LiteX syncs read
> upstream board files by *executing* them, and now **no upstream code is ever executed** (plan
> decision D-7) — a reader that only parses replaced them. Then stable board identity, a ledger
> of every skipped file, the parser fixes, upstream's extensions, orphaned-board marking, the
> bump to today's upstream, multi-pin resources and DIP switches, aliased LEDs, and every
> upstream-listed version: 441 boards, up from 285. The early `--board <source>/<file>` fix
> shipped in [#466](https://github.com/Machai-Kydoimos/fpga-board-sim/pull/466). Plan:
> [u56_upstream_board_sync_plan.md](plans/u56_upstream_board_sync_plan.md); delivered record:
> [roadmap_delivered.md](roadmap_delivered.md#u56-upstream-board-sync-repair--faithful-parsers-stable-board-identity-orphaned-boards-).
> Next in the queue: U39–U41 → v0.25.0, then D16 → v0.26.0.

### Still owed — U48–U54 + D17, the classroom arc's open tail

> **Released as v0.23.0 on 2026-10-26, with an open tail.** Rick's doc review and the plan's two
> interactive checks — §10.2 (the frozen board) and §10.3 (the fresh-profile walkthrough) — were
> not done before the release, by his decision, and **remain owed after it**. So do the eight
> `roadmap_delivered.md` entries (U47–U53 + D17), held so the review reads the cards in place.
> When running §10.2, note that its `[Switch to NVC]` action was retired (D-9; plan §4.2): the
> advisory points at the preview's `SIM:` toggle. The text below is the arc as planned.

**The first VHDL/FPGA lab session is ≈ 2026-09-26**, and this project's role in that course is to
be the tool a student uses *outside* the lab — alone at 11 pm with the `.vhd` file and the
Quartus/Vivado project folder they wrote for their real board. Reading the course's own Lab 1–3
material on 2026-09-05 found three things that stop that today: the designs use **instructor-named
ports bound to pins by the project `.qsf`**, so U21 ✅ board-native *name* matching never fires;
GHDL **rejects their Synopsys packages** without `-fsynopsys`; and their `CNTR_LEN`-style clock
dividers render a **dead board with no message** at simulator throughput. Hence the arc's
centerpiece, **U53 — the project pin map**: read the student's own constraint file and generate the
wrapper from it, which is their declared truth rather than a name heuristic.

**This displaces the peripherals arc by one release.** U39–U41 serves the *in-lab* experience these
courses already have in hardware, nothing has a hard dependency on it
([dependency table](#dependency-table)), and it stays approved and unstarted — so peripherals now
target **v0.24.0** and D16 moves to **v0.25.0** (renumbered again on 2026-10-31, when U56 moved
ahead: **v0.25.0** and **v0.26.0**).

Plan: [u48_classroom_arc_plan_v2.md](plans/u48_classroom_arc_plan_v2.md) — approved for execution
2026-09-05, carrying 15 locked decisions, a `file:line` evidence map re-verified at `3213b39`, and
a **cut order (§9) that is part of the plan, not a contingency**, because the work is ≈16 focused
days against 9–11 available. Never-cut core: Gate A (soak + install rehearsal) · cards + the
`docs/plans/` move · direct launch · the D17 split · `-fsynopsys` · `hdl/` + picker hygiene · **the
pin map** · **the frozen-board advisory** · `first_design.md` + `troubleshooting.md` · the release,
tagged ≥ 4 days before the first lab. Milestone and issues open per PR as the arc runs.

### Next — in order

1. **U48–U54 + D17 — the classroom arc** → ✅ **v0.23.0, "the classroom release", released
   2026-10-26** — its open tail (the doc review, §10.2/§10.3, the eight delivered entries) is in
   *Now* above ([plan](plans/u48_classroom_arc_plan_v2.md)) — approved 2026-09-05. Cards: U48 ·
   U49 · U50 · U53 in Tier 1, U52 in Tier 3, **D17** in Part 2 / Tier 2. **U51** (multi-file) was
   pulled **back into** this arc on 2026-09-06 (decision D-5 reversed — a second course's projects
   are multi-file to the core); **U54** (testbench runner) stays out (D-11) and rides the next
   release. Graduates Icebox **P17** (into U48) and **P11** (into U52), and resolves **P13** /
   **P14** in its docs PR.
2. **U56 — upstream board-sync repair** → ✅ **v0.24.0, "the board-sync release", released
   2026-11-03** ([plan](plans/u56_upstream_board_sync_plan.md)) — plan **approved 2026-10-31** and
   moved ahead of the peripherals the same day as the whole arc (its decision D-5, revised). Its
   first phase stopped the syncs executing upstream code (D-7). The `--board <source>/<file>` fix
   shipped early in [#466](https://github.com/Machai-Kydoimos/fpga-board-sim/pull/466). Card: U56
   in Part 1 / Tier 2.
3. **U39–U41 board peripherals** → v0.25.0 ([plan](plans/u39_peripherals_plan.md)) — plan **approved
   2026-08-05** (its architecture decisions were locked 2026-07-27); displaced twice, by the
   classroom arc (2026-09-05) and by U56 (2026-10-31), unstarted either way. Full card: U39–U41 in
   Part 1 / Tier 4. **U54** rides this release (**U51** moved back to v0.23.0 on 2026-09-06).
4. **Docs & Assets round 2, PRs 3–6** — PRs 1–2 ✅ merged (2026-08-25 / 2026-08-31); 3–6 were
   deferred *specifically* so the asset re-capture happened once, after peripherals, so they stay
   with peripherals. The classroom arc needs none of them: round-2 PR 2 already put
   `--screenshots` on the product renderer, so true-brightness stills exist today. One asset
   refresh capturing U44 *and* the peripherals ("shine with the latest" once, not twice); then
   make the [#354](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/354) GHDL-Cosim offer
   on top of the refreshed docs. Decisions resolved 2026-08-05: **A2 · B as recommended (RGB
   mixing + scan display + PWM brightness → README; themes + debug duty bars → user-guide stills)
   · C (re-capture the same hero storyboard)**.
5. **D7 → D16 sandbox** → v0.26.0, "the trust release" — priority raised by the 2026-07-30 NVC
   wontfix (see the D16 card in Part 2 / Tier 2); the interim README/user-guide warning shipped
   2026-08-05. Moved from v0.25.0 on 2026-10-31, when U56 went ahead.

**Between-arc filler:** ~~U47 LED PWM toggle~~ ✅ done 2026-09-04 · the Tier-3 usability sweep — U14 pause key · U16 minimum
window size · U18 recent files (its retry-start-dir half moved to **U49**) · U19 metrics toggle. **Later:** U20 Verilog (the headline candidate once this
queue clears) · U8 splash · U27 user JSON themes · U46 retro display skin (unscheduled,
mood-driven) · Icebox items as their triggers fire.

### Plan documents index

The live plans, then executed history (each file carries its own detailed status header).
`u25_ghdl_perf_profile.md` is a measurement report, not a plan. **They live in
[`docs/plans/`](plans/) since 2026-09-05** (decision D-12, the classroom arc's PR 0b), leaving
`docs/` to the documents a reader of the *tool* wants; [`docs/README.md`](README.md) indexes both.

| Plan document | Status |
|---|---|
| [u48_classroom_arc_plan_v2.md](plans/u48_classroom_arc_plan_v2.md) | **LIVE — released as v0.23.0 2026-10-26**; open tail: the doc review, §10.2/§10.3, the delivered entries |
| [u39_peripherals_plan.md](plans/u39_peripherals_plan.md) | **LIVE — approved 2026-08-05**; displaced twice (the classroom arc, then U56) → v0.25.0 |
| [docs_assets_improvement_plan_v2.md](plans/docs_assets_improvement_plan_v2.md) | **LIVE — decisions resolved 2026-08-05**; split execution: PRs 1–2 ✅, PRs 3–6 with the peripherals arc |
| [u56_upstream_board_sync_plan.md](plans/u56_upstream_board_sync_plan.md) | executed → v0.24.0; no upstream code is executed (D-7) |
| [u44_multi_input_plan_v1.md](plans/u44_multi_input_plan_v1.md) | executed → v0.21.0 |
| [u22_7seg_scan_plan.md](plans/u22_7seg_scan_plan.md) | executed → v0.19.0 |
| [u9_led_complete_plan.md](plans/u9_led_complete_plan.md) | executed → v0.17.0 + v0.18.0 |
| [u35_simulator_picker_plan.md](plans/u35_simulator_picker_plan.md) | executed → v0.16.0 |
| [u34_single_window_plan.md](plans/u34_single_window_plan.md) | executed → v0.15.0 |
| [u21_board_native_vhdl_plan.md](plans/u21_board_native_vhdl_plan.md) | executed → v0.14.0 |
| [board_native_release_plan.md](plans/board_native_release_plan.md) | executed → v0.14.0 |
| [docs_assets_improvement_plan.md](plans/docs_assets_improvement_plan.md) | executed (round 1) → v0.10.0 |
| [embedded_core_improvement_plan.md](plans/embedded_core_improvement_plan.md) | executed → v0.9.0 |
| [embedded_core_system_plan.md](plans/embedded_core_system_plan.md) | executed → v0.9.0 |
| [7seg_display_plan_v2.md](plans/7seg_display_plan_v2.md) | executed (7-seg v1); the deferred physical-scan half shipped as U22 ✅ |

### ID allocation

**Next free: U57 · D18 · P42.** **U56** was claimed 2026-10-28 for the upstream board-sync repair
and carded in Tier 2 with its plan, [u56_upstream_board_sync_plan.md](plans/u56_upstream_board_sync_plan.md)
(approved 2026-10-31); its closeout filed **P38–P41** on 2026-11-03. **P36** (prek as the hook runner) and **P37** (Python 3.15) were
filed 2026-10-26, both parked on a trigger. **U55** was claimed 2026-09-10 for inspect mode — the
addressable-coordinate overlay — and carded below in the same commit that implemented it,
per the corollary. **P35** was filed 2026-09-07 at U49's closeout (the board-name *parser* fix the
load-time table deliberately deferred). The classroom arc claimed **U48–U54**, **D17** and **P34** on
2026-09-05 and filed all nine as cards in the same commit that landed its plan — the corollary
below applied deliberately for once, rather than after the fact. (Earlier: U45 and P31–P33 were
filed 2026-08-25 at U44's closeout; U46 was filed 2026-09-01 as the retro display skin; U47 was
filed 2026-09-04 as the LED PWM display toggle, [#385](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/385).)
Still reserved by a live plan, to be filed as full cards / Icebox rows at that arc's closeout
(until then the plan doc is their source of truth): **U42/U43 + P25–P30**
([u39_peripherals_plan.md](plans/u39_peripherals_plan.md) §13).

> **Corollary (2026-09-04): an ID is taken the moment it is *used* anywhere — an issue
> title counts.** U46 was allocated twice: issue
> [#385](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/385) claimed it on
> 2026-08-31, and the retro-skin card took it again on 2026-09-01, because the claim
> lived only in the issue and this note never learned of it. #385 is renumbered **U47**:
> the roadmap card is already cross-referenced from four critical-files rows and the
> new-files line, so it is the cheaper of the two to leave in place. The standing rule
> above gates *execution* on having a card; this one gates the *number* on being written
> down here — record it when you use it, not at the arc's closeout.

### Loose threads

- ~~[#353](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/353) (sim child collapses
  queued inputs — fast taps vanish)~~ — ✅ **fixed and closed 2026-08-25** by U44 Phase 2 (PR
  #373), Decision D1. Measured before the fix: a burst of 8 taps sent back-to-back had **7 of 8
  presses swallowed** on both GHDL and NVC.
- ~~[#129](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/129) (`--screenshots` on the
  benchmark path)~~ — ✅ **done 2026-08-31** as Docs & Assets round 2, PR 2. Reuses the product
  renderer the benchmark already drives, so the stills show true duty/RGB/scan brightness that
  `sim/capture_frames.py` cannot — which is also why PR 3 exists.
- ~~[#388](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/388) (screenshot manifest —
  make the PNG↔waveform correspondence explicit)~~ — ✅ **done 2026-09-08**, pulled forward out
  of Docs & Assets round 2 PR 3 and into the classroom arc so the arc's own fleet sweep could be
  read rather than squinted at. `--screenshots` writes a `manifest.json` giving, per shot, the
  duty **window**, the measured duty and the displayed level. The measured evidence that
  motivated it held up in the product: over 72 (frame, LED) samples of `blinky` on an Arty,
  brightness correlates **r = +0.02** with the instantaneous `led` bit and **r = +0.70** with the
  duty over the preceding window — and one captured frame shows an LED at **0% measured duty
  still lit at 8%**, easing down from the window before. Round 2 PR 3 keeps the capture-pipeline
  rework; only the manifest moved.

---

## Context

The simulator is mature: ~22,200 LOC across 65 Python modules (≈24,500 incl. `sim/`), 115 test files (3673 tests), multi-platform CI (Linux x64/arm64 · Windows · macOS arm64), two simulator engines surfaced as four selectable backends (GHDL mcode/LLVM/JIT + NVC, U35), 7-segment support including physical scan displays shipped, embedded CPU core systems (6502/Z80) shipped, 441 board definitions from four sources, three UI themes with exact duty-cycle brightness and RGB rendering, performance profiled and tuned (PR #31 / U25 / U34), **v0.24.0 released (2026-11-03)** — the board-sync release. *(Counts refreshed 2026-11-03.)*

It is feature-complete for experienced FPGA users, but the codebase and UX have grown organically. Four patterns motivated this roadmap; several are now partly addressed (noted inline):

1. **Board discovery at scale.** With 278 boards from 7 vendors, the original flat scrolling list with text-only filtering was inadequate — users could not filter by component type, vendor, or capability. **U0 ✅** added faceted filtering + sort, largely resolving this.
2. **Onboarding & discoverability gaps.** README is excellent (~605 lines) but historically unreachable from inside the app. **U1 ✅** added an in-app help overlay (workflow, shortcuts, design contract); the README itself is still not surfaced in-app.
3. **DRY drift.** Largely resolved. The three component classes now share a `UIComponent` base (**D3 ✅**); the 264-line main function is gone — **D6a ✅** typed its screen results and **D6b ✅** lifted the loop into a `ScreenController` (`controller.py`), leaving `main()` a thin driver. Backend/color/button drift is resolved: **D2 ✅** collapsed the two near-identical backend classes into one ABC, **D4 ✅** unified button drawing, and **D15 ✅** consolidated ~112 inline RGB literals into a `Theme` object (`ui/theme.py`). *(VHDL wrapper templates unified in D1 ✅.)*
4. **Roadmap gravity.** Features queued in memory for months (PWM LEDs, splash, settings screen, waveforms, Verilog, in-sim navigation) are now sequenced below.

This document inventories all viable improvements and ranks them by impact.

---

## Part 1 — User-facing improvements

### Tier 1 — High impact, ship first

#### U0. Board selector — faceted filtering and sort ✅

- Shipped 2026-05-27 (PR #75). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U1. Help / About overlay (clickable `(?)` button · F1 · `?`) ✅

- Shipped 2026-06-01 (PR #88). Carried-forward gotchas live on **U14** (U7 ✅ consumed the in-sim F1/`?` help stub). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U2. Inline analysis spinner during VHDL load ✅

- Shipped 2026-06-25 (PR #117). Closed Sprint 1b; established the off-main-thread `run_with_spinner()` pattern. Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U3. Component tooltips on hover (preview & sim) ✅

- Shipped 2026-07-08 (PR #184, issue #172). Hovering an LED / switch / button for ~400 ms shows a `Tooltip` (`ui/tooltip.py`) with net name / pin / direction, dismissed on leave. A unified `FPGABoard.components` `list[UIComponent]` (from **D3 ✅**) drives one dwell hit-test; `_draw_hover_tooltip()` at the end of `_draw` covers preview *and* sim (both drive the same `_draw`). Reuses the shared info-panel `THEME` roles, so no `theme.py` change. Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U4. Error messages with contextual hints ✅

- Shipped 2026-07-07 (PR #181, issue #173). Parsed board-aware contract checks (fixed widths vs board counts, port modes, generics now fatal-with-fix), `add_error_hints()` on GHDL/NVC stderr, and a [View Example] dialog button. Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U5. Settings dialog + extended session persistence ✅

- Shipped 2026-07-06 (PR #169, issue #124). Gear button (board preview header) → new `ui/settings_dialog.py`; session schema extended (`window_w`/`window_h`, `speed_factor`, `theme`, reserved `metrics_enabled`/`waveform_enabled`, `recent[]`) with **merge-on-write** so each writer owns its keys (the sim subprocess owns `speed_factor`); saves fire on board/simulator/VHDL change and at quit — not only at launch. **U6 / U10 / U18 / U19 are now unblocked.** Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U26. Visual README — interactive demo + selector GIFs (docs / marketing) ✅

- Shipped 2026-06-25 (PR #110). Headless renderer can later feed **U8** (splash). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U48. "It looks frozen" — runtime stall advisory + opt-in generic override ✅

- **Why:** a real course design renders a **dead board with no message**. `build_generics()`
  (`controller.py`) floors `COUNTER_BITS` at 17 bits (20 on NVC, `_COUNTER_BITS_FLOOR`) precisely
  because a 24-bit divider is unwatchable at simulator throughput — but that override is
  *generic-contract-only*: board-native designs (**U21 ✅**) never get it, and neither will pin-map
  designs (**U53**). The course's Lab 2a divides by 2²⁴ (`CNTR_LEN := 24`) = 16.8 M cycles per LED
  step ≈ **minutes per step** on GHDL, tens of seconds on NVC. **Neither existing lever rescues
  it:** the speed slider is a *throttle* (`_SPEED_MIN`/`_SPEED_MAX` = 0.001–10× of *real* time,
  `ui/sim_panel.py`) and the virtual-clock preset changes only how much *simulated* time an edge
  represents, not edges per wall-second. So the board sits dark and the tool says nothing — the
  worst failure a take-home student can hit, because it is indistinguishable from "this tool is
  broken".
- **What:** two halves, both opt-in, both honest about the two clocks.
  1. **Runtime stall advisory.** Detect that no boundary LED/segment bit has changed for T
     wall-seconds **while simulated time is advancing** — that second clause is what separates a
     slow divider from a hung child. `visual_signature()` (`ui/board_display.py`) already runs every
     frame for U23's redraw gate; it needs an *output-only* variant so flipping a switch does not
     reset the timer. Then say it **with arithmetic measured on this machine, in the student's own
     terms**: *"No LED or digit has changed in 10 s of wall-clock time. In that time this machine
     simulated ~1.9 M clock cycles = 38 ms of the board's 50 MHz. Your design's `CNTR_LEN = 24`
     means 16.8 M cycles per step ≈ 88 s here (≈ 11 s on NVC); on the real board it is 0.34 s."*
     Every number comes from the live throughput counter, never a constant. Offer the levers that
     exist — **[Generics…]**, **[Switch to NVC]** when NVC is installed (**U35 ✅**), **[Why?]** →
     the two-clocks help text — and let it be dismissed per run.
  2. **Opt-in generic override.** A **[Generics…]** dialog on the preview (the Settings-dialog
     pattern) listing the top level's generics with their defaults, plus `--generic NAME=VALUE`
     (repeatable). Editable kinds: `integer`/`positive`/`natural`, `boolean`, `std_logic`/`bit`
     literals; anything else is shown read-only. Wrapper pass-through on **all three** wrapper kinds
     (generic contract, native, pin map), then `-gNAME=VALUE` at GHDL's `-r` or NVC's elaboration —
     the path the contract generics already use. The existing `COUNTER_BITS` override is *listed in
     the dialog* so it stops being mystery VHDL. **Never automatic:** the tool does not quietly
     rewrite a student's design, and this lever is the course's own idiom (its testbench passes
     `generic map (4, …)`).
- **Touches:** `ui/simulation_screen.py`, `ui/sim_panel.py`, `ui/board_display.py` (output-only
  signature), `controller.py`, `__main__.py` (`--generic`), new `src/fpga_sim/generics.py`;
  `docs/user_guide.md`, `docs/troubleshooting.md`, in-app help.
- **Effort:** M (advisory 1–1.5 d, generics 1 d) — classroom-arc PRs 7 and 8.
- **Dependencies:** none hard. Sequenced after **U53** so the pass-through covers the pin-map
  wrapper in one pass, and after **D17** so both halves land in the post-split modules.
- **Graduates Icebox P17** — but not as that card described it: a static large-divider lint is easy
  to get wrong (false positives on legitimately slow signals), while runtime observation is exact
  and needs no heuristic.
- ⚠ **Carried-forward:** the advisory touches the live run loop — the "simulated time is advancing"
  clause must not fire on a hung child, and the `hdl/native/*.vhd` examples (which tap *mid* counter
  bits precisely to stay visible) must never trigger it.
- **Shipped 2026-09-07** (PRs 7 and 8), with four departures from the sketch above, each forced
  by something the sketch had not considered:
  1. **It offers rather than announces.** No banner. The detection cannot tell a stalled divider
     from a design *waiting for a button* — still inputs, still outputs, simulated time advancing
     are identical from outside — so a banner would have accused a working press-a-button-light-an-
     LED design, which is the commonest first design there is. What it earns instead is one small
     `ⓘ Why is nothing happening?` control beside [Pause]; the numbers open on a click. Phrased as
     the student's own question so it self-selects: whoever knows why the board is still ignores it.
  2. **The message carries both readings**, leading with the one the evidence favors — "try a
     switch" when nothing has been touched this run, the divider arithmetic when it has.
  3. **The override is a literal in the generated wrapper, not `-gNAME=VALUE`.** The design's
     generics are not the wrapper's; GHDL applies `-g` at `-r` while NVC bakes it at elaboration;
     and a literal makes `wrapper_is_stale` re-analyze for free *and* turns a bad value into an
     **analysis** error the user sees while still looking at what they typed.
  4. **[Generics…] shipped after all**, though not in PR 7's order: PR 7 went out as §9's
     sanctioned CLI-only reduction so the never-cut PR 8 had a lever sooner, and the dialog
     followed once the advisory's advice — "restart with a flag" — turned out to be a poor answer
     for somebody already staring at a still board. It lives on the preview, beside the gear, and
     is hidden entirely when the design has nothing editable. **[Switch to NVC] is still not
     wired**: switching engines mid-run means tearing down and relaunching the child, which is its
     own PR.
- **The measurement was the hard part, not the detection.** Six defects surfaced in review, every
  one of them an assumption about what the *rest* of the system does while this code measures it:
  cycles were counted at the board's nominal clock rather than the one being simulated (a **50x**
  overstatement for anyone who had moved the preset); the rate came from the stats panel's moving
  average, which carries throughput from *before* the board went quiet; a single LED step withdrew
  the offer, when that step is evidence *for* the slow-divider reading; an open panel closed itself
  mid-read; the F1 help modal's wall time counted as the board being still; and a "paused" run,
  which does not stop simulated time but shrinks the step to 1 ns, quietly inflated the window.
  The watch now accumulates **observed** wall time and **observed** simulated time over the same
  frames, which makes the ratio honest by construction rather than by two rules agreeing.
- **Done when:** a 2³⁰-divider fixture raises the offer within ~10 s with correct arithmetic on
  both backends and both actions work; no bundled example ever raises it; a Lab 2a-shaped design
  animates within seconds after one dialog change or one `--generic`. (Shipped as an *offer*, not
  the banner this line first said — see the departure note above.)
- **Open (decide during execution):** the threshold T (10 s? 15 s?), per-run vs per-session
  dismissal, whether a single changing segment resets the timer.

#### U49. Self-service first run — direct launch, list-screen defects, drag-and-drop, board names ✅

- **Why:** the first ten minutes are the least-polished part of the tool, and every defect in them
  fails silently. In order of harm:
  - **The file picker's first seven entries are deliberately-broken fixtures.** `hdl/` holds seven
    `bad_*.vhdl` files and `sorted()` puts all of them above `blinky.vhd`; `VHDLFilePicker._scan`
    filters only dotfiles and non-`.vhd*` suffixes, and a fresh profile has no preselection.
    README's own "Try it" walks a new user straight into them.
  - **Students will not put their files under this repository** (Rick), yet there is no `DROPFILE`
    handling anywhere in `src/`, no path entry in the picker, and `--vhdl` is benchmark-mode-only.
  - **The picker forgets the student's directory on a retry** — `ScreenController` re-opens it at
    bundled `hdl/` after *any* validation error, i.e. exactly while they iterate on a failing file.
  - **Board selector:** `_filtered()` has sort branches for vendor / leds / switches / buttons /
    7seg / total but **no `"name"` branch**, so the default "Name" sort silently returns discovery
    order; the filter text matches only `name` and `class_name`, so typing `terasic` returns
    **zero** boards; and `hovered = -1` on construction, with `K_RETURN` requiring `0 <= hovered`,
    makes **Enter inert on a fresh profile**.
  - **Sixteen board display names are mangled**, two in target families: `DE1SoCPlatform` →
    `"DE1 So C"` (the file is even named `de1_so_c.json`), `ULX3S_45F_Platform` → `"ULX3 S-45 F-"`
    (four variants).
- **What:** `--board` / `--vhdl` seed the *interactive* launcher through the existing
  `on_board_selected()` / `on_vhdl_loaded()` entry points (relative paths resolve against the
  student's cwd), reserving `--pinmap` and `--generic` in the same pass so the flag set is stable;
  `git mv hdl/bad_*.vhdl tests/fixtures/hdl/` and repoint three test modules and three doc lines;
  preselect `example_vhdl_for(board)` on a fresh profile; keep the picker in the student's directory
  across retries; handle **`pygame.DROPFILE`** on the picker and the preview, running the same
  encoding → contract → analysis chain as a pick; add `draw_help_button` to the picker and the sim
  screen; add the `"name"` sort branch, `vendor` to the filter text, and `hovered = 0` guarded
  against an empty list; and apply a curated **display-name override table** at load time in
  `board_loader.py`, with a data-level guard test (no standalone single capital as a word, no
  leading or trailing separator) that fires on any *new* mangling.
- **Touches:** `__main__.py`, `controller.py`, `ui/vhdl_picker.py`, `ui/board_selector.py`, new
  `ui/_scroll.py` (the byte-identical `_page_rows` / `_ensure_visible` / `_move_cursor` triple the
  two list screens each carry), `board_loader.py`, `hdl/` → `tests/fixtures/hdl/`; README,
  `docs/user_guide.md`, in-app help.
- **Effort:** M — classroom-arc PRs 1, 4, 5, 13.
- **Dependencies:** none. PR 1 lands first in the arc because it makes every later soak iteration
  ~10× faster and gives a lab machine a one-click desktop shortcut.
- ⚠ **Carried-forward:** (a) the *retry start-dir* papercut was scoped under **U18**; it moves here,
  leaving U18 as the "Open Recent" section alone. (b) The name-mangling **parser** fix
  (`_prettify_class_name` in `scripts/amaranth_parser.py`, and its copy in
  `scripts/litex_parser.py`) is deliberately out of scope: it forces a re-sync the CI drift job must
  agree with — high risk mid-arc — so the semester gets the load-time table and the parser fix stays
  carded for a between-arc slot — **now Icebox P35**. (c) The relocated `bad_encoding_blinky.vhdl` is a BOM fixture:
  watch `scripts/check_encoding.py` / `tests/test_encoding_guard.py` at its new home.
- **Done when:** `fpga-sim --board DE10StandardPlatform --vhdl ~/lab1/test_entity.vhd` opens on the
  preview with the file loaded and validated while the no-flag path still enters the selector
  unchanged; `ls hdl/` shows only teaching designs; a fresh-profile launch lands on `blinky.vhd`; a
  failed validation re-opens the picker in the student's own directory; a dropped `.vhd` loads; the
  default board list is alphabetical, `terasic` filters, Enter selects on a fresh profile; and
  `DE1-SoC` / `ULX3S-45F` read correctly.

#### U50. Student-error diagnostics — Synopsys packages, hint coverage, caret preservation, `--doctor` ✅

- **Why:** when a take-home student's file fails there is no TA in the room, so the message *is* the
  teaching. Today:
  - **GHDL rejects the course's dialect outright.** `_GHDLBackend`'s `analyze_cmd` /
    `elaborate_cmd` / `run_cmd` pass `--std=08` and no `-fsynopsys`, so every course file dies at
    analysis with `use of synopsys package "std_logic_arith" needs the -fsynopsys option`. NVC
    accepts the packages. They are non-standard and rightly discouraged in favor of
    `ieee.numeric_std` — but they are the *instructor's own examples*, so the tool accepts them and
    says so once, gently, rather than blocking the student over style.
  - **`add_error_hints()` recognizes four patterns.** Verified misses: missing
    `use ieee.numeric_std` / undefined `unsigned` (the repo's own `bad_semantic_blinky.vhdl` — the
    sibling `std_logic` regex is one word away), every syntax error, undeclared identifier,
    entity-not-found-in-`work`, and the course testbenches' "too many actuals for component
    instance".
  - **GHDL's caret/column marker is destroyed.** `ErrorDialog._draw` word-wraps with `split(" ")`
    and `.strip()`, collapsing leading whitespace, so the `^` lands alone at column 0 — in an
    already-monospace font. There is no copy-to-clipboard either.
  - **There is no health check.** `__main__.py` defines eight flags, none of them `--doctor` or
    `--version`; README and `docs/install.md` prescribe **`uv run pytest`** — 2,479 tests, ~68 of
    them simulator subprocesses — as the install check, and `install.md` simultaneously says
    `uv sync` installs runtime dependencies only, while pytest is dev-only (it works today just
    because uv installs the `dev` group by default).
- **What:** `-fsynopsys` on all three GHDL commands (mcode elaborates inside `-r`, so all three need
  it; harmless at `-r` on the compiled backends) plus a `uses_synopsys_packages()` detector that
  shows **one non-blocking line** on the preview, in the slot the board-native badge uses, and
  records it in the session log. Widen the `numeric_std` hint to
  `unsigned|signed|to_unsigned|to_integer`; add hints for a syntax error, an undeclared identifier,
  entity-not-found-in-`work`, and the positional-port-map "too many actuals" — purely additive, the
  raw compiler text always stays. Stop stripping leading whitespace in the error dialog and add
  copy-to-clipboard. Ship **`fpga-sim --doctor`**: Python / uv / pygame-ce / cocotb versions, every
  simulator `discover_simulators()` finds (label, backend, version, path), the board count, write
  access to `~/.fpga_simulator/`, and one real headless analyze of a bundled design against a
  bundled board — each failing check printing **a fix-it line for this OS** (the CI-proven install
  command, the PATH fix, the pygame/pygame-ce collision repair) — then replace the "run pytest"
  install check in both docs and fix the dev-dependency contradiction.
- **Touches:** `sim_bridge.py` (backends + `add_error_hints`; after **D17**, `sim_backends.py` /
  `vhdl_contract.py`), `ui/error_dialog.py`, `ui/board_display.py` (the note slot),
  `sim_session_log.py`, `__main__.py`; README, `docs/install.md`, `docs/writing_designs.md`,
  `docs/troubleshooting.md`.
- **Effort:** M — classroom-arc PRs 3, 9, 10. `--doctor` **looks** XS and is really "encode the
  install matrix across 3 OSes × 4 GHDL backends + NVC", so it is gated on the arc's Gate A install
  rehearsal.
- **Dependencies:** none. `--doctor` consumes **U35 ✅**'s discovery wholesale.
- ⚠ **Carried-forward — what CI proves, and what it does not.** CI installs GHDL on Windows from the
  GitHub **Releases zip**, on macOS from **pinned release tarballs**, and NVC via
  `brew install nvc` / `nickg/setup-nvc`, so the *toolchain* is proven on all three OSes. **Not**
  proven: the `winget install ghdl.ghdl.ucrt64.mcode` path README and `docs/install.md` lead with
  (that package's presence "is not guaranteed"), the MSYS2 fallback, `brew install ghdl`, or a
  student-shaped clean profile. `--doctor` and the install docs should prefer the CI-proven paths —
  a versioned zip or tarball is also what a doctor can verify.
- **Done when:** all three course files pass analysis on GHDL unmodified and show the one-line note;
  `bad_semantic_blinky.vhdl` produces a `numeric_std` hint on **both** backends; a caret-bearing
  diagnostic renders aligned; `uv run fpga-sim --doctor` prints a pass/fail matrix with a fix-it per
  failure on all three OSes, and both docs point at it instead of the test suite.
- **Shipped:** `-fsynopsys` + the one-line note (PR 3, #405); the hint families, the caret and
  copy-to-clipboard (PR 9, #420); `--doctor` (PR 10). The `docs/troubleshooting.md` entries that
  mirror the hint catalog are written by **PR 12**, the arc's documentation PR. Two departures found
  while building PR 9, both from soaking rather than reading: a **port-less entity** is reported as
  a testbench rather than as a design missing `clk`/`sw`/`btn`/`led` (§4.1 G4 predicted
  `ports = []`; the parser actually returns `None`, because there is no port clause to parse), and a
  **reserved word used as an identifier** gets its own hint — `units` is the one the corpus hit —
  which *suppresses* the syntax hint, because "check the previous line" is wrong advice for
  `signal units : integer` and GHDL emits a missing-`;` cascade behind it.
- **`--doctor` grew two checks the card did not list**, both for failures discovery cannot see.
  (1) The **cocotb VPI/VHPI plugin and the Python shared library** the simulator child is handed
  are checked to exist, through `sim_runner._build_sim_env` itself — that half of the pipeline an
  `analyze` never touches, and it is the Windows DLL failure in `docs/install.md`. (2) The
  end-to-end analyze runs on **every discovered install**, not only the default: answering
  `--version` and being able to compile are different facts, and a bundled design costs 0.02–0.26 s
  per backend, so there is nothing to save by asking only one. The module also imports no pygame
  and runs as `python -m fpga_sim.doctor`, because the pygame/pygame-ce collision it reports is
  exactly the state in which `fpga-sim` cannot start.

#### U53. Project pin map — run a design through its own constraint file ✅

- **Why:** **the single item that decides whether the course's files run at all.** U21 ✅ matches a
  design's ports against a board's *canonical names*; this course — and structurally any
  Quartus/Vivado course — names ports freely (`clock`, `reset`, `button(2 downto 0)`,
  `led_r(9 downto 0)`, `hex(27 downto 0)`) and binds them to pins in the project's constraint file,
  imported from a pin-assignment CSV. Verified pin-for-pin on 2026-09-05: the course `.qsf`'s
  `set_location_assignment PIN_AF14 -to CLOCK`, `PIN_AA15 -to RESET` (= the board's KEY[3]),
  `PIN_AA24 -to LED_R[0]`, `PIN_AB30 -to SW[0]` are **exactly the pins
  `boards/custom/de10_standard.json` already records**. The mapping a student needs is therefore
  data both sides already hold — and the tool refuses the file anyway, as a naming near-miss. The
  repo also already owns the constraint parsers
  (`src/fpga_sim/constraints/{qsf,xdc,pcf,cst,lpf,ucf,ccf,boardstore_xml}.py`); they are
  merely in `scripts/`, importable only through a `sys.path` insert in `tests/conftest.py`.
- **What:** the student picks their top level exactly as today; the simulator finds the constraint
  file **beside it**, maps every port **bit** to a board resource **by pin**, and generates the
  wrapper from that map — the student's own declared truth, never a name heuristic.
  - ✅ `git mv scripts/port_convention_parsers src/fpga_sim/constraints` (self-contained: eight dialect
    modules + `types.py` + `classify.py`), fixing the ~10 imports in
    `scripts/sync_port_conventions.py` and the nine parser test modules. Scripts already import
    `fpga_sim` one-way, so the dependency direction is unchanged.
  - New `fpga_sim/pinmap.py`: `discover_pinmap()` (exactly one file with a known constraint suffix
    beside the design → use it; two or more → an error naming them all, resolved by `--pinmap`;
    none → the existing name-based paths run), `board_pin_index()` (clocks, LED channels in the
    existing RGB channel layout, switches, buttons with `inverted`, plus the new 7-segment pins;
    `PIN_AF14` ≡ `AF14`), and `build_pin_map()` over `_parse_toplevel_interface()` **bit by bit**.
  - **Never coerce silently.** An unassigned input *with* a default is fine (matching the generic
    contract); without one it is an error naming it; an unassigned *output* is left `open`; and a
    pin the board does not know names the port bit, the pin, **and** whether the constraint file's
    `DEVICE` matches the board's `device` — *"`test_entity.qsf` targets 5CSXFC6D6F31C6, but
    DE10-Lite is 10M50DAF484C7G — did you select the wrong board?"*
  - `_render_pinmap_wrapper`: the native wrapper's entity, generics, top ports and clock process,
    then bit-level assignments with polarity taken from the board JSON (`uut_reset <= not btn(3)`,
    `seg(8*1 + 2) <= not uut_hex(9)` in the `{dp, g..a}` per-digit packing); scan displays reuse
    **U22 ✅**'s combinational demux at bit level. The wrapper embeds the constraint file's
    **sha256 as a comment**, so `wrapper_is_stale` re-analyzes after the student edits their `.qsf`
    — for free.
  - Integration: `check_vhdl_contract()` tries the pin map **first**, then the convention matcher,
    then the generic contract, and the result names which mechanism matched; the preview badge reads
    "Pin map: `test_entity.qsf` → DE10-Standard"; the `.gtkw` writer lists the design's own ports;
    the session log gains a `pinmap` field.
  - **New board data — the one real gap.** `seven_seg` carries `num_digits` / `has_dp` /
    `is_multiplexed` / `inverted` / `select_inverted` and **no segment pins**, yet the course's
    `hex(27 downto 0)` *is* 28 segment pins. All three sync parsers already *see* those pins
    upstream and drop them. Extend the schema and `SevenSegDef` (individual: per-digit segment
    lists plus dp; scan: shared segments, digit enables and dp), make the parsers retain them, and
    hand-author the two custom target boards from their user manuals in
    `docs/port_convention_sources/` style. A pin-less board gets a clear error, not a wrong answer.
- **Touches:** new `src/fpga_sim/pinmap.py` and `src/fpga_sim/constraints/` (relocated);
  `sim_bridge.py`'s contract and wrapper halves (after **D17**: `vhdl_contract.py`, `wrapper.py`);
  `controller.py`, `board_loader.py`, `sim_session_log.py`, `ui/board_display.py`;
  `boards/schema/board.schema.json`, the three sync parsers, the target board JSONs;
  `docs/writing_designs.md`, `docs/user_guide.md`, `docs/architecture.md`, CLAUDE.md.
- **Effort:** L within the arc (3 d) — **its centerpiece and its largest risk**, deliberately given
  the middle of the schedule with a soak gate immediately after.
- **Dependencies:** none hard; sequenced **after D17** so it is written into the new, smaller
  modules instead of growing `sim_bridge.py` further. Reuses U21 ✅'s interface parser and native
  wrapper and U22 ✅'s scan demux.
- ⚠ **Carried-forward:** (a) the 7-segment re-sync is the risky half — pre-flight
  `scripts/check_board_drift.py` unmodified and prove a byte-identical no-op re-sync (needs
  `GITHUB_TOKEN`) **before** re-syncing each source **in place at its recorded `source_commit`**; a
  fresh-dir re-sync drops canonical conventions (the U21 A1 trap). (b) A lab folder holds a
  testbench and sub-entities — and two of the three course testbenches do not compile as shipped —
  so nothing here may treat a broken neighbor as fatal to the picked design.
- **Done when:** every course-shaped fixture runs on DE10-Standard and Basys 3 under **both**
  backends with the display digits and KEY polarity correct; a `.qsf` for another board is rejected
  naming the device; `check_board_drift.py` is green after the re-sync; the badge and the session
  log both say "pin map".
- **Open:** precedence when a folder holds a constraint file *and* the design already uses the
  board's canonical names (pin map first is the plan — confirm the message makes the choice
  visible); whether to populate 7-segment pins fleet-wide or stop at the target boards.

### Tier 2 — High impact, larger initiatives

#### U6. Theme system (light / dark / high-contrast) ✅

- Shipped 2026-07-06 (PR #178, issue #174). New `set_theme()` swaps the shared `THEME` instance's contents in place (call sites bind it once at import, so no draw code changed); alternate **dark** and **high-contrast** `Theme` instances; the Settings Theme row auto-enabled and applies live; the persisted name is restored at startup and carried into the sim subprocess via `FPGA_SIM_THEME`; every import-time `THEME` capture converted to a draw-time read; default `pcb-green` proven pixel-identical (278 board PNGs byte-for-byte vs `main`). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U7. In-simulation navigation toolbar ✅

- Shipped 2026-07-07 (PR #182, issue #175). Three buttons drawn bottom-left during simulation — `[Back to Boards]` · `[Change VHDL]` · `[Reload VHDL]` — via the new `ui/sim_toolbar.py`, reusing the D4 `draw_button` helper and the existing `btn_select_board` / `btn_load_vhdl` / `btn_start_sim` theme roles (so every theme styles the toolbar for free). The subprocess signals the chosen action through a new `SimExit` enum written to an exit-intent sidecar file (`FPGA_SIM_EXIT_INTENT_FILE`), trusted only on a clean exit so a crash is never mistaken for navigation; `launch_simulation()` returns the `SimExit` and `ScreenController.on_simulate()` routes it — RELOAD re-validates + re-analyzes the file in place and relaunches without leaving the sim, BACK → selector, CHANGE → picker. The inert U1 F1/`?` help stub is now consumed in-sim (opens `HelpDialog`). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U8. Splash screen with random board preview

- **Why:** Queued in memory (#3). Adds polish + visual marketing of the board catalog.
- **What:** Replace the bare `BoardSelector` first paint with a two-panel layout: left = filter list, right = randomly-cycling board preview image from `board_images/`.
- **Touches:** `src/fpga_sim/ui/board_selector.py`.
- **Effort:** M.
- **Dependencies:** Consider after U0 (board filtering) so the left panel already has filter chips.
- **Done when:** board selector shows a preview panel with cycling board images alongside the filterable list.

#### U9. LED PWM brightness — grew into the LED-complete arc (U36 · U37 · U38) ✅

- ✅ **Shipped as a four-card arc, 2026-07-20 → 2026-07-22**, per
  [`u9_led_complete_plan.md`](plans/u9_led_complete_plan.md): **U9** exact duty-cycle
  measurement (VHDL-side integrator splice, not the sampled sub-steps this card
  originally sketched) + perceptual brightness rendering → **U36** LED banks,
  flow-packed layout, and the *cited* LED-color registry → **v0.17.0**; **U37**
  RGB LEDs as boundary channels (`NUM_RGB_LEDS`) + the color-mixing `RGBLED`
  puck → **U38** native RGB port names (Digilent `leds_rgb` bank, cited
  polarity), the debug duty-bar view (`D`), sibling-convention transplant, and
  the board-data drift CI tripwire → **v0.18.0**. Full detail →
  [roadmap_delivered.md](roadmap_delivered.md).

#### U10. Waveform capture ✅

- Shipped 2026-07-09 (PR #187, issue #186). New Settings **Waveform** row cycles **off / VCD / FST**; `launch_simulation(waveform=…)` writes a timestamped `~/.fpga_simulator/waveforms/<design>_<timestamp>.<ext>` (dir overridable via `FPGA_SIM_WAVEFORM_DIR`; GHDL `--vcd=`/`--fst=` after the toplevel, NVC `--wave=` + `--format=` before it) and prints a GTKWave hint on exit. Native dump orthogonal to cocotb, so `sim_testbench.py` untouched; the reserved `waveform_enabled` key became the tri-state `waveform`. Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U27. User-defined themes (JSON) + example scheme pack

- **Why:** Users have favorite editor/terminal color schemes (Dracula, Nord, Solarized, Gruvbox, Catppuccin, …). Shipping each as a built-in creates a permanent per-theme maintenance surface — every future `Theme` role must be designed and QA'd across all of them (the U6 bar is "renders correctly on every screen, per theme"). A JSON theme mechanism plus a copyable example pack covers the whole long tail while keeping exactly three release-gated built-ins. *(This is the "optionally loaded from JSON" idea the U6 card deliberately deferred — decided 2026-07-06 with Rick.)*

- **What:** Scan `~/.fpga_simulator/themes/*.json` at startup and merge into the theme registry, so the Settings row, `--list-themes`, and session persistence pick user themes up with no extra wiring. Files are schema-validated (the `boards/schema/board.schema.json` precedent) and express **partial overrides over a declared `base` theme** — ~15 lines gets a recognizable scheme, everything unspecified inherits:

  ```json
  { "label": "Dracula", "base": "dark",
    "overrides": { "pcb_bg": [40, 42, 54], "sel_bg": [40, 42, 54],
                   "accent_bar": [68, 71, 90], "led_on": [255, 85, 85],
                   "seg_on": [255, 184, 108], "switch_on": [139, 233, 253] } }
  ```

  Invalid files warn and are skipped (never crash the launcher); unknown role names warn-don't-fail, because **role names become a compatibility surface** — document a stable core set, treat the rest as advanced. Ship `examples/themes/` with the popular schemes as ready-to-copy files, each with a one-line attribution comment (palettes are effectively uncopyrightable and all named sources are MIT — attribution is manners, not obligation).
  - **Phase 0 (internal prerequisite):** promote the component-label / section-title / component-border neutrals (`WHITE` / `GRAY` reads in the board draw paths) into `Theme` roles — white-on-cream is illegible, so **light** schemes (Solarized Light, Gruvbox Light, Catppuccin Latte) are blocked until this lands. Must keep the default pcb-green **pixel-identical** (the established byte-diff check). Dark schemes work without it; the example pack ships dark-first.

- **Touches:** `src/fpga_sim/ui/theme.py` (registry becomes dynamic; loader + schema for the JSON form, including the nested `ButtonStyle` sub-objects — the fiddly part); `ui/components.py` / `ui/board_display.py` (phase-0 neutral promotion); new `examples/themes/`; README theming section; tests (`test_theme.py` + loader suite). `__main__.py`, `settings_dialog.py`, and `generate_board_images.py` all read the registry, so they extend automatically — verify, don't rewire (the sim child stopped reading themes in U34 — it is headless).

- **Effort:** M (phase 0: S/M; loader/schema/registry: M; example pack: S per scheme).

- **Dependencies:** ~~**U6** (Theme system)~~ ✅ — registry and `set_theme()` are in place (the pre-U34 cross-process theme handoff is gone: rendering is host-only since U34).

- ⚠ **Carried-forward (from U6 ✅):** read `THEME.<role>` at draw time only — import-time captures (`X = THEME.role` at module *or class* level) silently defeat retheming; phase 0 must re-prove pixel-identical default output; theme-switching tests take the `restore_theme` fixture. The Settings Theme row is a *cycle* button — fine for a handful of themes; consider a picker only if installed-theme counts actually grow.

- **Done when:** a user can drop a JSON file into `~/.fpga_simulator/themes/`, see it in Settings and `--list-themes`, select it, keep it across restarts and during simulation (one window/process since U34); invalid files warn and are skipped; every example-pack scheme loads and renders correctly on all four screens; pcb-green stays byte-identical after phase 0.

#### U35. Simulator picker — first-class backend variants ✅

- Shipped to main 2026-07-18 (arc: identity #270 → selection round-trip #271 → compiled-backend parity #272 → this CI/docs closeout). Every installed simulator — GHDL mcode / LLVM / LLVM-JIT + NVC — is now discovered, truthfully labeled (`SIM: GHDL` / `GHDL-LLVM` / `GHDL-JIT` / `NVC`), selectable from the `[SIM:…]` toggle / `--sim` slugs / a path, registerable for odd locations (`--add-sim`, `extra_simulators`, `FPGA_SIM_EXTRA_SIMS`), and **honored end-to-end** (analysis, run, benchmark, session log all use the chosen binary) with per-session persistence and a safe PATH-default fallback. A stage-3 runtime-elaboration probe restores load-time rejection of bad designs on the compiled backends; the slow suite is green under all three GHDL code generators locally and in a new (non-required) CI matrix job. Phase-2 GUI "Browse…" parked as Icebox **P21**. Execution plan: [u35_simulator_picker_plan.md](plans/u35_simulator_picker_plan.md). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U44. Multi-input — simultaneous holds, latched buttons, keyboard mapping ✅

- ✅ **Complete 2026-08-25** — six PRs (#371 · #373 · #375 · #376 · #378 · #380), milestone
  "U44 — Multi-input (v0.21.0)", closing [#353](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/353).
  Plan: [u44_multi_input_plan_v1.md](plans/u44_multi_input_plan_v1.md). Full detail:
  [roadmap_delivered.md](roadmap_delivered.md#u44-multi-input--simultaneous-holds-latched-buttons-keyboard-mapping-).
  Follow-ons filed: **U45** · **P31**–**P33**.

#### U45. Carry preview switch/latch state into the simulation run ✅

- ✅ **Shipped 2026-08-31**, riding along with Docs & Assets round 2 PR 2 as the card invited.
  Full detail → [roadmap_delivered.md](roadmap_delivered.md#u45-carry-preview-switchlatch-state-into-the-simulation-run-).
  **Scope grew once on evidence:** the card described preview → run, but
  `ScreenController.run()` builds a fresh `FPGABoard` on *every* preview entry, so the state was
  also lost on a trip through the file picker. The carry therefore lives on `SessionState`
  (whose docstring already claimed to be what survives re-entries) and runs in **both**
  directions, cleared when the board changes.

#### U46. Retro display skin — the TESLA ZM1040 "digitron" (Nixie) as an alternative to the 7-segment

- **Status:** unscheduled, opportunistic — filed 2026-09-01 so the idea has a home; no queue slot,
  no trigger, pick it up when the mood strikes. Be honest about what it is: **delight, not
  capability.** The skin renders strictly *less* information than the display it replaces (see the
  fallback question below), so it should never take a slot from an arc that adds ability.
- **Why:** the board renderer has exactly one display idiom — the flat amber 7-segment digit — and
  this is a teaching/demo tool where looking good is part of the job (the argument that bought
  **U6** themes and **U26**'s visual README). A stacked-cathode Nixie is the most recognizable
  retro numeric display there is, and it is the rare piece of period hardware whose defining
  behaviors we can already render *honestly*: **U9 ✅** gives the renderer continuous per-segment
  duty rather than on/off, and **U22 ✅** already puts true 1/N brightness on scan displays — which
  is precisely what a multiplexed Nixie clock looks like in life. The skin's most convincing
  property therefore comes free from work that already shipped and is already tested.
- **What:** a **view skin** over the existing display data — not a board property, not a contract
  change. `SevenSeg` keeps taking its eight `levels`; a sibling renderer draws a ZM1040-style tube
  instead of seven bars. A Settings toggle selects it, persisted like the theme, applying on every
  screen that draws digits. Deliberately **not** a board-JSON field: no real FPGA board has Nixies,
  so putting it in board data would invent a fact and drag the drift tripwire in for nothing.
  - **Glyph set: 0–F.** A real ZM1040 has ten cathodes and no A–F, so hex is a **stated liberty** —
    design the six extras as if a TESLA engineer in 1970 had been told to add them (same bent-wire
    construction, same stroke, same period letterforms), never as a font drop-in.
  - **Stack & masking — the payoff.** Render back-to-front: draw the lit cathode's glow, then every
    cathode *in front of it* as dark wire, so the frontmost unlit digits genuinely occlude the lit
    one; per-layer scale/offset/blur carries the depth. Cheap — a handful of blits.
  - **Glow.** Neon orange, brightness driven by the same `_perceptual()` ramp the LEDs and segments
    already use, plus a cheap bloom (downscale → `smoothscale` up → additive blit) and the mesh
    anode's fine screen texture laid over it.
  - **Halo size comes from `glow_radius()`** (#399) — the single source of truth for a lit
    element's halo *radius*, as `display_colors()` is for its color. Reuse it; do not restate
    `2 * r`. Its constraint transfers to the tube: with a **flat-alpha disc**, "visible outside
    the body" and "washes the neighbor" are the *same knob*, because the only usable radii lie
    between the body and the half-pitch. On the fleet's common 21px body / 60px pitch layout
    that window is 9px wide, so a disc-shaped halo is visible *and* clean only for duty
    12.5%–36%, and vanishes behind the body below 12.5%. A Nixie's bloom instead wants a
    **falloff** — alpha decaying with distance, ~`1/theta^2` per the CIE glare model — which
    decouples the two: wide and soft against the cathode, nothing at the neighbor. That is the
    same change that would let a dim *LED* keep a halo, so it is worth building once for both
    rather than twice.
  - **Cache** by `(glyph, duty bucket, size, theme)` — the `ui/icons.py` `lru_cache` pattern, and the same
    one `render_text` uses for labels (whose shared-Surface rule applies here too: blit, never mutate). That
    is what keeps a glow-heavy digit off the per-frame budget; U23's dirty-flag loop does the rest.
- **Open design questions — the ones that actually shape it:**
  1. **The fallback is the load-bearing decision.** Today's display is *segment-faithful*: a design
     asserts eight bits and we draw those eight bits, including `HELP`, `-`, `_`, chasing-segment
     spinners, and buggy decoders. A Nixie is *glyph-faithful* — one whole cathode or nothing. So
     the skin needs a pattern→glyph table (accepting the variant 6/7/9 forms) **and** a defined
     answer for the ~240 patterns with no glyph. Nearest-match *lies about what the design did*,
     which costs the thing the simulator exists for. Blanking is honest, and the hardware rescues
     it: a blanked Nixie still shows its full ghost stack of unlit cathodes, so "no glyph" reads as
     characterful rather than broken. Recommend blank — but decide it deliberately, it sets the
     mode's whole character.
  2. **Stack order is computable, not a taste call.** Occlusion cost — Σ over lit digit *d* of the
     area of *d* hidden by everything in front of it — falls straight out of the glyph geometry, so
     derive the order offline and pin it with a test asserting the worst case stays under a
     threshold (this repo's idiom: measurable gates, not vibes). It matters *more* here than on a
     real tube: **sixteen cathodes clutter far worse than ten**, and that — not the anachronism —
     is what "modified a bit" really costs.
  3. **Hold the orange.** The neon glow *is* the recognizability; retheming the hue turns a Nixie
     into a VFD. Theme what surrounds it instead — glass tint, socket, bloom spilling onto the PCB,
     reflections. Note the default theme's `seg_on` is already amber `(255, 140, 0)`, so the skin is
     not a color departure from today's look. If a themable retro *family* is ever wanted, VFD is
     the honest second member: flat, segmented, cyan-green, no masking.
  4. **Cathodes are bent wire, not a font.** Constant stroke width, round caps, slight overshoot at
     the terminals, visible support tabs. Get that and it reads instantly; miss it and sixteen
     beautifully drawn glyphs still look like a typeface behind glass. Sixteen hand-authored vector
     paths are the real bulk of this card — not the glow.
  5. **`dp`.** If the tube carries no decimal-point cathode (verify), render bit 7 as a discrete
     neon bulb between tubes — what real clocks actually do — or drop it and say so in the docs.
  6. **Geometry.** Tall cylinders with generous spacing do not fit the rect a flat 7-seg occupies,
     and the display sits among LEDs and switches in the flow-packed layout. Fit-in-place (safe,
     may read cramped) vs. claim more space (looks right, perturbs layout) is unresolved.
- **What we would need to confirm** (verify-or-omit, the `docs/led_color_sources/` habit): digit
  height (~18 mm?) and envelope diameter · side-view vs. top-view · whether the tube has a decimal
  point · the **true front-to-back cathode order** (tube-specific, and never plain 0–9) · lead/base
  style · the glow color as a wavelength or a measured photo sample, and whether the purple cathode
  fringe is pronounced enough to be worth drawing. Cited notes in a plan doc suffice — a TOML
  registry like the LED colors would be overkill for a cosmetic skin.
- **Research hints:**
  - **"Digitron" is simply the Czech word for a Nixie tube**, and TESLA is the Czechoslovak
    electronics conglomerate (not the car company) — searching the Czech term reaches the vendor
    material, while "TESLA ZM1040" in English reaches modern clock-kit sellers, who reliably
    document pinout and dimensions.
  - Primary sources are Czech-language TESLA datasheets. Per CONTRIBUTING's **English (US)** rule
    (the language, not just the spelling): translate them; never paste the original into the repo.
  - **A good high-resolution photo of a powered tube is worth more than the datasheet here.** It
    gives glyph shapes, wire gauge, glow falloff *and* the cathode stack order at once — the order
    is directly readable off a front-lit shot, no document needed. Macro video shows how the glow
    spreads with current.
  - Construction references worth reading before drawing anything: Ronald Dekker's tube pages
    (dos4ever.com), Andrew Wylie's tube site, and the Wikipedia "Nixie tube" construction section.
  - Free flavor if wanted: the getter flash at the envelope top, mica spacers, and cathode
    poisoning / the anti-poisoning cathode-cycling routine.
- **Touches:** `ui/components.py` (`SevenSeg` at ~:829 gains a sibling renderer, or a strategy
  behind it — keep the `levels` interface); new `ui/nixie.py` + glyph path data; `ui/assets/` only
  if a raster is used (respect the `ui/assets/README.md` provenance rule); `ui/theme.py` (glass /
  socket / glow roles); `ui/settings_dialog.py` + `session_config.py` (the persisted toggle);
  `ui/board_display.py` (digit geometry); `docs/user_guide.md`; tests.
- **Effort:** M/L — and **guard the scope**, it has no natural floor (glow, bloom, glass
  reflections, getter flash, anode mesh, parallax, poisoning). Name a small "authentic enough" core
  — wire glyphs, orange glow, stack occlusion, mesh screen — and exile the rest to a nice-to-have
  list *before* starting.
- **Dependencies:** none hard. **U9 ✅ / U22 ✅** supply the duty data that makes it convincing;
  **U6 ✅** supplies the theme machinery. If screenshots of it are wanted, sequence after **Docs &
  Assets round 2 PR 3**, which is what puts the product's continuous rendering into the capture
  path.
- ⚠ **Carried-forward (from U6 ✅ / U23 ✅):** read `THEME.<role>` at **draw time** only —
  import-time captures (module *or* class level) silently defeat retheming, and theme-switching
  tests take the `restore_theme` fixture. `visual_signature()` fingerprints *levels*, not pixels,
  so a skin swap is invisible to both the U23 redraw gate and the `--screenshots` gate — correct
  (the skin changes no signal), but it means a *programmatic* swap must force one redraw; a swap
  driven by a keypress or a closing modal already gets one via `_events_this_frame`. This is a
  render change: capture PNGs (`--benchmark --screenshots DIR`) and get a visual review before
  merging.
- **Done when:** a Settings toggle switches every 7-segment digit on every screen between the flat
  display and the digitron skin, and survives a restart; the tube renders 0–F as occluded stacked
  cathodes with duty-driven glow, and a scan design shows honest per-digit dimming; an unmapped
  segment pattern resolves to the agreed fallback, pinned by a test; the stack order is derived,
  documented, and guarded by a worst-case-occlusion test; the default 7-segment output stays
  **pixel-identical** (the established byte-diff check); `--benchmark` shows no regression with the
  skin active.

#### U47. LED PWM display toggle — plain on/off LEDs, and a throughput lever ✅

- **Status:** ✅ **done 2026-09-04** (measured 4.7x–5.5x on the DE10-Lite case, reproduced from the
  Settings preference alone). Filed 2026-09-04 from
  [#385](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/385) (renumbered from U46,
  which the retro-skin card took). Effort **S–M**. Unblocked by
  [#386](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/386) ✅.

- **Why:** two reasons, and the second is the stronger one. Some users simply want plain on/off
  LEDs rather than PWM brightness emulation. But duty measurement is also the single largest
  throughput lever the user can pull — measured, reproducible:

  | Design / board | `full` | `off` | |
  |---|---|---|---|
  | `counter_7seg` / DE10-Lite (6 digits, 48 seg channels) | 0.00142x | 0.00714x | **~4.8x faster** (card estimate; shipped runs measured 4.7x–5.5x) |
  | `rgb_rainbow` / Arty A7 (16 LED channels) | 0.000529x | 0.000580x | ~1.1x |

  The cost scales with channel count, so a many-digit 7-segment board pays roughly 80% of its
  throughput for the integrator — and today there is no way to decline that from the GUI.

- **What:** a **two-state** Settings row (`LED PWM: On / Off`), not three. `sim_bridge` already has
  `DutyMode = "off" | "color" | "full"` with a `FPGA_SIM_DUTY` override, and `_apply_state`
  already falls back to binary bits when `led_duty` is absent, so **no new render path is needed**.
  - **`"off"` and `"color"` are behaviorally identical** — both take the `mode != "full"` branch in
    `_duty_channels` and the `else "led"` branch for `led_sig`, and nothing else in the tree reads
    the mode. Three names, two behaviors: keep `"color"` as an env-only synonym and say so in the
    `DutyMode` comment rather than offering a third radio button that does nothing.
  - **Read the flag at the source.** In `_apply_state`, when PWM display is off take the binary
    bits and return them *unsmoothed*. Thresholding the POV EMA instead would latch an LED on
    forever, since an exponential never reaches zero — cutting at the source means that subtlety
    cannot arise.
  - Follows the U38 `set_debug_view` pattern: module global, session key, Settings row, startup
    restore.

- **Files:** `ui/settings_dialog.py` · `ui/simulation_screen.py` (`_apply_state`) · `sim_bridge.py`
  (`DutyMode` comment) · `session_config.py` (persisted key) · `controller.py` (startup restore).

- ⚠ **Carried-forward:** without
  [#386](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/386) ✅ this row would be
  **silently inert** — preview → Settings → change PWM → Start reused a work dir whose wrapper
  carried the old duty mode. That is exactly the case #386's artifact comparison now catches, and
  it is why this card could not ship first.

- **Done when:** the row toggles PWM brightness live, the choice persists and is restored at
  startup, changing it re-analyzes, and the 7-segment speedup is reproducible from the GUI.

#### U51. Multi-file designs — sibling analysis with non-fatal neighbors ✅

- **Why:** `analyze_vhdl()` runs exactly one `analyze_cmd(vhdl_path, …)`, so a design is one file.
  Multiple design *units within one file* already work (the contract checks the picked stem against
  every entity found), which is why the generated embedded-core designs are single-file. Real lab
  folders are not: the course's Lab 3 ships `counter.vhd` as a separate sub-entity, and **every**
  lab folder holds a `testbench.vhd`. Deferred out of the classroom arc by decision D-5 — traded to
  keep the **D17** split — in favor of a documented one-file rule ("paste sub-entities above your
  top level"), which is honest but is that arc's weakest answer, so it was named that arc's
  **first pull-back candidate**. **Pulled back in on 2026-09-06** (D-5 reversed) → **v0.23.0**: a
  second course's student projects (BI-PNO — Basys 3, Vivado) are multi-file to the core, nine
  sources plus five testbenches in one of them, and are organized around testbenches rather than
  board I/O. It is also the other half of the folder contract (plan D-16): *one folder = one
  project* is the same sentence read from the other side.
- **What:** analyze the picked design's siblings to a **fixpoint** (dependency order discovered by
  retrying, not parsed), treat a **failing sibling as irrelevant to the picked design** rather than
  fatal — two of the three course testbenches do not compile as shipped and sit right beside the
  design they test — `analyze_cmd` in a loop, and [Reload] re-analyzing the whole set.
- **Touches:** `sim_bridge.py` → `vhdl_contract.py` / `sim_runner.py` after **D17**;
  `controller.py`; `ui/vhdl_picker.py` (what a folder pick reports); tests.
- **Effort:** M.
- **Dependencies:** none hard; **U54** needs it.
- **Acceptance test, deliberately harder than anything a student will bring** (Rick's suggestion):
  split `hdl/t80_walking_counter_7seg.vhd` at its ten design-unit boundaries — package `T80_Pack`
  plus nine entities, matching the six vendored files under `scripts/embedded_core/cores/t80/` plus
  `cpu_rom` / `cpu_ram` / `cpu_io` / top — and run the walking-counter suite by picking the top.
- **Done when:** that split system runs from a pick of its top level; a broken sibling in the folder
  changes nothing about the picked design; and the one-file rule stops being load-bearing in the
  docs.

#### U54. Testbench runner — run the student's own testbench and open the waveform

- **Why:** the course sets "for all tasks design also a testbench", and a testbench is how a student
  checks their work with no board in front of them. The tool can already do every step — analyze,
  elaborate, capture FST, open a viewer (**U10 ✅** / **U28 ✅** / **U29 ✅**) — but only for the
  design it simulates interactively; nothing runs a plain VHDL testbench. Carded and deferred by
  decision D-11: the classroom arc documents the manual two-line GHDL and NVC recipe in
  `docs/first_design.md` instead, so students can do it by hand today.
- **What:** pick (or auto-detect) the testbench beside the design, analyze the folder, elaborate the
  testbench as toplevel, run it with FST capture, and open it in the configured viewer — reporting a
  closing `severity failure` as the *expected* stop it is, since the course's own testbenches end
  that way on purpose.
- **Touches:** `sim_bridge.py` → `sim_runner.py` / `waveform.py` after **D17**; `controller.py`;
  `ui/vhdl_picker.py`; `platform_open.py` (already the viewer opener).
- **Effort:** M.
- **Dependencies:** **U51** — a testbench plus its design is by definition more than one file.
- **Done when:** picking a course-shaped testbench runs it to completion and opens the dump, and a
  `severity failure` end is reported as a finished assertion rather than a crash.

#### U56. Upstream board-sync repair — faithful parsers, stable board identity, orphaned boards ✅

- ✅ **Complete 2026-11-02, released as v0.24.0 on 2026-11-03** — PR 0
  ([#465](https://github.com/Machai-Kydoimos/fpga-board-sim/pull/465)) and the early `--board` item
  ([#466](https://github.com/Machai-Kydoimos/fpga-board-sim/pull/466)), then one PR per phase:
  phase 0 (the parse-only reader) #469 · 1a #470 · 1b #471 · 1c #472 · 2 #474 · 3 #475 · 4 #476 ·
  5 #477 · 6 #478 and #479 · 7 #482. Plan:
  [u56_upstream_board_sync_plan.md](plans/u56_upstream_board_sync_plan.md). Full detail:
  [roadmap_delivered.md](roadmap_delivered.md#u56-upstream-board-sync-repair--faithful-parsers-stable-board-identity-orphaned-boards-).
  Absorbed Icebox **P35**; **P15** stays the recommended follow-up for cross-source twins.
  Follow-ups filed at the closeout: **P38–P41**.

### Tier 3 — Quick wins (ship anytime)

| ID | Item | Files | Effort |
|---|---|---|---|
| ~~U11~~ | ~~`R` key to reset switches/buttons to default~~ ✅ | `ui/board_display.py` | XS |
| ~~U12~~ | ~~Compact board summary format (e.g. `"4 LEDs · 2 BTN · 4 SW · 4-digit 7-seg"`)~~ ✅ | `board_loader.py` (`BoardDef.summary`) | XS |
| ~~U13~~ | ~~Arrow / Page-Up / Page-Down navigation in board + file lists~~ ✅ | `ui/board_selector.py`, `ui/vhdl_picker.py` | S |
| U14 | `P` key to pause/resume simulation; pause indicator in SimPanel | `ui/simulation_screen.py`, `ui/sim_panel.py` | S |
| U15 | Compact mode for `SimPanel` (toggle via existing `S` shortcut family) | `ui/sim_panel.py` | S |
| U16 | Enforce minimum window size (800x600) with friendly warning | `__main__.py` | XS |
| U17 | Pre-allocate common font sizes at startup (eliminates LRU eviction churn). **Note:** `ui/constants.py` now holds a *second* LRU — `render_text`, the cached widget-label renderer (maxsize 512) — whose entries are keyed on the font, so priming `get_font` alone no longer primes everything a first frame needs | `ui/constants.py` | XS |
| U18 | Recent-files section in `VHDLFilePicker` (consumes `recent[]` from U5 ✅) | `ui/vhdl_picker.py` | S |
| U19 | Metrics-enable checkbox surfacing `FPGA_SIM_METRICS` env var | `ui/sim_panel.py` or Settings dialog | XS |
| ~~U28~~ | ~~Auto-emit a `<design>.gtkw` GTKWave save file beside the dump (preload clk/sw/btn/led/seg)~~ ✅ | `sim_bridge.py` (`_write_gtkw`) | S |
| ~~U29~~ | ~~`FPGA_SIM_WAVEFORM` env to enable capture headlessly/CI + one-click auto-open (configurable-viewer template)~~ ✅ | `sim_bridge.py`, `platform_open.py`, Settings dialog | S |
| ~~U30~~ | ~~"Include memories" depth toggle — NVC `--dump-arrays` (GHDL's FST dumps arrays already) so embedded-core RAM/ROM/registers appear in the trace~~ ✅ | `sim_bridge.py` (`run_cmd`), Settings/env | S |
| U55 ✅ | Inspect mode — an addressable coordinate for every place on screen (F3 / F4) | `ui/inspect.py`, `ui/clipboard.py`, `version.py`, `scripts/gen_ui_map.py`, every UI screen | M |
| U52 ✅ | Learn-by-example — lab-shaped reference designs on the generic contract, plus two target-board natives (graduates **P11**) | `hdl/*.vhd`, `hdl/native/*.vhd`, `docs/writing_designs.md`, README | M |

**Note on U28–U30 (waveform-capture follow-ups):** all three extend **U10 ✅** and were raised 2026-07-09 during U10 review. U28 (a ready-made `.gtkw` view) and U29 (env-enable for CI/headless + one-click auto-open) are UX polish; **U30** makes capture useful for the mx65/t80 **embedded-core** designs, whose interesting state (RAM/ROM/registers) is exactly the nested arrays NVC skips by default (GHDL's FST/GHW dump them already — see the correction below). `scripts/capture_waveform.py` already contains a `.gtkw`-writer idiom U28 can reuse. **U28 shipped 2026-07-09** (Sprint 5 lead, issue #189) — `sim_bridge._write_gtkw` writes the save file after a produced dump, naming ports from the run generics (`sim_wrapper.led[N-1:0]`, `seg[8·digits-1:0]`); signal names were cross-checked against a real `sim_wrapper` VCD (plain + 7-seg). **U29 shipped 2026-07-09** (issue #190): `$FPGA_SIM_WAVEFORM` (env capture-enable, env-wins), a Settings **Auto-open** toggle (+ `$FPGA_SIM_WAVEFORM_OPEN`), and a **command-template** viewer `$FPGA_SIM_WAVEFORM_VIEWER` (`{dump}`/`{gtkw}`, default `gtkwave {gtkw}`; any CLI viewer via env, e.g. `surfer {dump}`) with an OS-default-handler fallback — U4's opener extracted to `platform_open.py` as that fallback. **U30 shipped 2026-07-11** (issue #191, PR #196): a Settings **Memories** toggle (+ `$FPGA_SIM_WAVEFORM_MEMORIES`, env-wins) threads NVC `--dump-arrays` through a new `WaveConfig.dump_arrays` field into `run_cmd`, so the embedded-core RAM/ROM/registers land in the trace (empirically an `mx65_hello` NVC dump jumps 202 → 2254 `$var` with the flag, expanding the 2 KB `cpu_ram` into per-cell `ram[i]` vars). **Correction to the premise:** the "GHDL dumps arrays already" shorthand holds only for GHDL's **FST/GHW** writers (memories included by default) — GHDL's **VCD writer** omits a memory (array-of-`std_logic_vector`), with or without any flag, so under GHDL the path to inspect a memory is to pick FST. This is a *writer* limit, not a *format* one: a VCD can hold a memory flattened to one vector var per element, and **NVC's VCD writer emits exactly that** under `--dump-arrays` (`ram[0][7:0]`…) — GHDL's VCD writer simply doesn't. NVC omits nested arrays in *every* format (VCD **and** FST — both empirically 202 → 2254 `$var`) unless `--dump-arrays` is given, which is why the opt-in is NVC-only and a no-op for GHDL. **Follow-up parked as Icebox P14:** a GHDL-VCD + Memories=On combination silently yields no memories (a format dead-end); a small Settings hint could steer such users to FST. **Deferred idea:** U28's `.gtkw` could set a default time dimension (verify GTKWave supports it) so units read sensibly without a viewer flag.

**Note on U55 — why an address, and why not a stack trace.** A finding in a markdown file has
a free address (`user_guide.md § Themes`); a finding in the *running app* had none, so filing one
meant describing pixels and having the reader grep. **F3** labels the screen, **F4** copies the
address under the cursor plus a context stamp (build · screen · board · design · simulator · theme
· size), and [`docs/ui_map.md`](ui_map.md) — generated by rendering the real screens, not by
scanning for what they would do — turns the address back into `file:line`. The two halves are kept
separate on purpose: an address that encoded state would be untypable, and state left unrecorded
would make the address unreproducible.

*Rejected: deriving the address from a stack trace.* `draw_button` is the single paint primitive
for **17 call sites across 8 files**, three of which draw several buttons from one line inside a
loop — the drawing frame is shared, so it cannot tell `sim.toolbar.reload` from `dlg.error.copy`.
Line numbers also churn, which is the same fragility `tests/test_paths.py` exists to prevent. The
generated map gets the anchor without either problem, and the *name* stays stable so a report filed
against an old release still resolves.

*Measured, not asserted.* On the worst board in the fleet (DE2-115, 57 widgets, 1280x800) the
median board draw is ~775 µs on `main` and ~775 µs on this branch with the overlay off — inside the
run-to-run spread, i.e. leaving the feature in costs nothing. With the overlay **on** the paired
delta is **+38 µs/frame (+4.8 %)**, about 0.2 % of a 60 fps budget; `--benchmark 20 --board DE2-115`
still reports 62.1 fps. 78 `--screenshots` stills contained zero pixels of the overlay's palette.

*Two findings from building it.* (1) The uniqueness rule caught a real defect on its first run: five
Settings rows are labeled "Toggle", so deriving their addresses from the button text gave all five
`dlg.settings.toggle` — they are now named for the *setting*. The `[PAUSE]`/`[RESUME]` button is the
same trap in miniature, and is named explicitly. (2) The two E2E clipboard tests initially **skipped
silently** because the `skipif` probe ran at collection time, before any display existed — the suite
was green with the two tests that matter most never running. Read the skip count.

**Note on U12:** `BoardDef.summary` already includes 7-seg digit count as of v0.5.0. Remaining work is the formatting change (dot separators, abbreviated labels).

**Note on U14 — carried-forward (from U1 ✅):** Register the new `P` key in the single `SHORTCUTS` table in `ui/help_dialog.py` (alongside ESC/S/etc.) so the help legend can't drift from the real handlers. When unit-testing the key handler, note that synthetic pygame KEYDOWN events lack `.unicode` — read it via `getattr(ev, "unicode", "")` (as `FPGABoard._handle_events` does).

**Note on U18/U19:** U5 ✅ shipped both prerequisites — `recent[]` is populated on every pick and launch, and the Settings dialog exists as U19's toggle location (the session's `metrics_enabled` key is reserved).

**Note on U18 — scope (retry start-dir moved to U49):** U18 surfaces `recent[]` as an "Open Recent" section at the top of the picker; the data source is live — **U5 ✅** populates `recent[]` and saves the session on *pick* (`on_vhdl_loaded()`), so a browsed-but-unrun file and its directory already survive a restart. The adjacent papercut this note used to claim — **don't reset the start dir on a validation retry** (the re-opened picker jumps back to bundled `hdl/` instead of the user's directory, forcing re-navigation exactly while they iterate on a failing file) — **moved to U49** on 2026-09-05, where it is one of the classroom arc's first-run fixes; U18 is now the Open Recent section alone.

**Note on U52 — what is missing, and what is deliberately excluded.** Every `hdl/*.vhd` contains `rising_edge`: there is no `led <= sw`, no gate or mux, no `case`-statement 7-segment decoder, no labeled-states FSM — nothing shaped like a first or second lab — and the ladder jumps 62 lines (`blinky.vhd`, which already carries four generics, `minimum()`, `mod`, a variable and two processes) → 314 → 1,382 (a generated soft CPU). `hdl/native/` covers seven boards, only one of which is a target board. U52 adds, **on the generic contract so they run on every board**: `gates_mux.vhd` (the function-selector shape), `hex_decoder_7seg.vhd` (the archetypal `case` decoder), `running_light.vhd` (**with `DIVIDER_BITS` as a generic defaulting to the hardware value** — the pattern **U48** teaches), `code_lock_fsm.vhd` (labeled-states FSM driven by buttons) and `countdown_7seg.vhd`; plus **DE10-Lite** and **Tang Nano 9K** natives, the latter six active-low LEDs with no inputs at all, which exercises **U31 ✅**'s tie-off. It also links `hdl/blinky_survey.md` — 466 lines, twelve categorized blinky idioms, a blink-rate formula table and a column headed "Teaching goal" — from README and `docs/writing_designs.md`, since today it is linked from **nothing**. **Deliberately excluded:** course exercises, verbatim solutions, and any `labs/` directory (decision D-3) — these are lab-*shaped*, with different specifics, and they double as the arc's soak material. **Graduates Icebox P11**, whose traffic-light suggestion is replaced by the code-lock FSM: the course's own Lab 2b makes that the more relevant labeled-states example.

**U52 shipped (PR 11).** All five generic designs plus both natives, each analyzed and elaborated across the boards that break assumptions — no switches, no buttons, one 7-segment digit, eight digits — on all four installed engines. Two findings worth keeping. (1) **`COUNTER_BITS` is not simply lowered; on a many-digit board it is *widened*** (24 on the six-digit DE10-Lite, because a hex-odometer design needs four bits per digit), so `countdown_7seg.vhd` used it whole and ticked once a minute. It now caps its own prescaler at `minimum(COUNTER_BITS, 18)`, which is the honest way to share a generic sized for somebody else — **found by looking at the rendered frames, not by a test**: 8 captures with 3 distinct images became 32 with 32. (2) A **board-native design writes the board's real physical polarity** and the wrapper undoes it; the two inversions cancel deliberately. The Tang Nano still disproved a comment claiming one *dark* LED walking a lit row — it is one lit LED on a dark row, and the prose was simply wrong.

**Note on U13 — done (2026-06-01, PR #85):** Keyboard navigation on both list screens — `↑`/`↓` + `PgUp`/`PgDn` move the cursor (auto-scrolled into view) and `Enter` activates the row; each screen's KEYDOWN now routes through a unit-testable `_handle_keydown()`. 32 new tests.

### Tier 4 — Larger features (long-horizon)

#### U39–U41. Simulated board peripherals — framework + character LCD + SPI OLED (QUEUED)

- **Status:** plan **approved 2026-08-05** (Rick; its architecture decisions were locked
  2026-07-27) — target **v0.25.0**: displaced on 2026-09-05 by the pre-semester classroom arc,
  which had a fixed external date, and again on 2026-10-31 by U56 (see
  [Current focus](#current-focus)); neither depends on this work. Unstarted either way; milestone and issues open at arc start.
  **U54** (testbench runner) rides this release alongside it; **U51** (multi-file designs) moved
  back to the classroom arc on 2026-09-06.
- **Why:** the board model stops at LEDs / switches / buttons / 7-seg, but on real hardware the
  lesson after "blink an LED" is "drive the LCD" — and today a design driving LCD ports
  analyzes, elaborates, runs, and is silently dark (extra `out` ports already pass the
  contract).
- **What:** a peripheral framework in the U9 duty-engine shape — capture in VHDL (fragment
  splice), decode in pure Python, render in the host, zero new Python wakes (**U39**) — plus
  two device families end-to-end on any board in the fleet: the HD44780 character LCD
  (**U40**) and the SSD1306 SPI OLED (**U41**). Auto-attach by port-convention match, a "how to
  add a peripheral" developer guide, a soft-core-drives-the-LCD demo, and an honestly-labeled
  HPS-side module. Consumes the `BoardDef.peripherals` subset of Icebox **P5**; supersedes the
  parked "LCD / OLED display support" item.
- **Plan:** [u39_peripherals_plan.md](plans/u39_peripherals_plan.md) — nine phases (spike-first),
  peripheral catalog, bus taxonomy, the open-drain finding, the HPS program, extraction
  strategy. Follow-ons reserved there: **U42** (lwHPS2FPGA bridge), **U43** (32-bit soft core +
  real C toolchain), **P25–P30**.
- **Effort:** L arc (comparable to U21 and the LED-complete arc).
- **Done when:** the plan's §16 — a design written against a module's port names auto-attaches
  with an info message and renders live on any board; both devices pass their cocotb suites
  under GHDL and NVC; the peripheral-free wrapper stays byte-identical; `--benchmark` shows no
  regression; a reader can add device #3 from the developer guide alone.

#### U20. Verilog / SystemVerilog support

- **Why:** Queued in memory (#1); broadens audience significantly. Icarus Verilog is the natural first target.
- **What:** New file picker extension filter `.v / .sv`, Verilog contract validator, `TOPLEVEL_LANG="verilog"`, new VPI lib, third backend class, example `blinky.v`.
- **Effort:** XL (10-15 h).
- **Dependencies:** ~~**Requires D2** (backend ABC)~~ ✅ — the ABC now shares `find()` / `available()` / `lib_dir()` / `sim_bin_lib()`, so a third backend overrides only `NAME` + the command builders.
- **Done when:** a `.v` file with the correct port contract simulates successfully with Icarus Verilog.

#### U21. Board-native VHDL mode (port conventions) ✅

- Shipped 2026-07-13, **released in v0.14.0** (arc: groundwork #198/#199, Part A #209–#215 + follow-ups #213/#214/#218/#219, Part B #216/#217/#220/#221 + this closeout; issues #200–#208). A design written to a board's *own* port names and fixed widths (Terasic `CLOCK_50` / `KEY` / `LEDR` / `SW` / `HEX0`-`HEX5`, **no `NUM_*` generics**) now simulates unmodified. **Part A** populated `port_conventions` across the fleet — schema deltas (A0) → re-sync preservation guard (A1) → dialect parsers + `classify()` (A2) → generator + curated overlay (A3) → population waves (A4). **Part B** consumes it: `BoardDef.port_conventions` (B1); a `check_vhdl_contract()` matcher returning a typed `ContractResult` + `ConventionMatch` (B2); a native `sim_wrapper` (`_generate_wrapper`) that adapts native ports to the `clk/sw/btn/led/seg` boundary — active-low LED/button inversion, `individual` 7-seg per-digit packing — with the cocotb testbench untouched, plus `hdl/native/` examples and GHDL/NVC e2e (B3a); and the run affordances / mode badge / session-log fields (B3b). **Contract:** the simulator always models the *selected* board and the board's convention supplies polarity, so a file written for the wrong board near-misses (rejected, mismatch named) rather than silently coercing or flipping polarity. Registry + arc plan: [`docs/port_convention_sources/`](port_convention_sources/), [`u21_board_native_vhdl_plan.md`](plans/u21_board_native_vhdl_plan.md). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U22. 7-segment v2 — physical scan interface ✅

- **Shipped 2026-07-23** (milestone v0.19.0; Phase D = PR #323, Phase MW = PR #324, Phase E = the closing PR, for issues #320/#321/#322) per [`u22_7seg_scan_plan.md`](plans/u22_7seg_scan_plan.md). The 2026-07-02 card's mechanisms (template placeholders / testbench readback / `physical_mux` toggle) were all retired by the plan — the physical interface landed on the **board-native path** as the `scan` convention style: Phase D fixed the Digilent classification (Nexys `CA..CG` was `individual`, Basys 3 `packed_vector`, Sword's serial `sseg_*` mislabeled; schema gained `dp`; the scan-aware cross-check unblocked the U38 sibling transplant), Phase MW added the matcher arm + the unlatched combinational wrapper demux (Full duty mode renders honest 1/N scan brightness — the U9 head start held: wiring, not measurement) plus the **relax + guard** rule (display matched-when-declared; strict subset = near-miss), and Phase E shipped the `hdl/native/{nexys4ddr,basys3}_scan.vhd` examples + cocotb duty suites (measured 1/8 and 1/4 duties, dp gating, lamp test, GHDL + NVC) + docs. Serial / per-segment-scalars stay generic; RZ-EasyFPGA / StepMXO2 via framework conventions parked as Phase F.
- **Effort:** L (actual: one day, 3 PRs).
- **Dependencies:** D1 ✅ (unified wrapper template is in place). U21 ✅ Part A landed the scan-style schema fields (`style: scan` + `digit_enable`) and registry-verified scan data (Basys3 packed `seg`+`an`, Nexys4-DDR `CA..CG`, Mimas A7 `SevenSegment`+`Enable` — see `docs/port_convention_sources/`) — consume that, don't re-research.
- **Done when:** a muxed 7-seg board (e.g. Nexys4-DDR) shows correct digits via the physical scan interface.
- **Carried forward (2026-07-02):** physical-mux mode must keep the logical packed-`seg` contract as
  the design-side **default** — every 7-seg example, including the generated embedded-core designs
  (`hdl/mx65_*.vhd`, `hdl/t80_*.vhd`), assumes it.
- **Data-quality prerequisite ✅ (found 2026-07-13, fixed 2026-07-23 in Phase D, PR #323):** the
  misclassifier was `scripts/digilent_parser.py` (not `classify.py`, whose scan rule was already
  correct and which never runs for digilent boards); `CA..CG`-as-`individual` falsely full-matched
  and the U38 transplant's 7-vs-8 width refusal blocked propagation — both resolved by the `scan`
  emission + scan-aware `cross_check_widths`.
- **Head start from U9 ✅ (2026-07-22):** the duty engine already renders time-multiplexed
  LEDs honestly — a 1/N-duty scan shows 1/N brightness (verified: a one-hot walker's
  per-window duties sum to exactly 100%) — which is precisely the display physics a
  physical-mux 7-seg needs; v2 is wiring, not measurement.

#### Board-native VHDL coverage (post-U21 ✅) — raised 23/278 → 258/278 ✅ (v0.14.0)

U21 ✅ shipped the matcher + native wrapper, but a full-fleet sweep (2026-07-13, U21 closeout) shows
only **23 of 278 boards** were genuinely native-usable at U21 closeout — the feature was **data-starved, not
broken**. **241 boards carry no `port_conventions` at all** (all 167 litex + 74 of 79 amaranth), and
even where data existed the matcher's former **"all four roles required"** rule throttled it — of
those 241 boards, 238 have clk + LED but only **52** have clk + LED + switch + button (most FPGA
boards have no switches). **U31 ✅** (2026-07-13, PR #226, issue #223) removed that rule: a design now matches
whatever roles its board's convention declares (clk + LEDs minimum), so partial-interface boards are
no longer capped — the remaining throttle is purely missing data. The native names / counts / clock
for those 238 boards were **already parsed** into the board JSON, just not emitted as a convention —
**U32 ✅** (2026-07-14) did that, emitting framework-derived conventions for **241/246** litex+amaranth
boards; **U33 ✅** added vendor-*canonical* quality where it matters most. Realistic combined ceiling ≈
150–200 (not 278: scan displays now adapt via **U22 ✅**; serial displays and boards with no
machine-parseable source remain out). **All shipped in v0.14.0:** **U31 ✅** + **U32 ✅** + **U33 ✅** — **258 of 278 boards** now
carry a `port_conventions` block (framework-derived + vendor-canonical), up from 23.

#### U31. Board-native partial-interface support ✅

- Shipped 2026-07-13, **released in v0.14.0** (PR #226, issue #223). `_attempt_convention` no longer requires all four roles: it now
  matches whatever roles the selected board's convention declares — clk + LEDs minimum, switches /
  buttons matched-if-the-convention-names-them — generalizing the existing "seg required only when
  the board has a display" rule, so a **switch-less or button-less** board-native design runs
  unmodified. `_render_native_wrapper` ties off an absent input bank (the top `sw`/`btn` boundary
  ports stay so the cocotb testbench is untouched, floored to a one-bit dummy and left unconnected —
  mirroring the generic path's `NUM_* = max(1, count)`) and leaves absent outputs dark; a design
  declaring an *input* the convention lacks stays an honest near-miss (an extra *output* is left
  `open`, as the DE0 example's decimal-point pins already are). `ConventionMatch.switches`/`.buttons`
  became `NativePort | None`. On today's full-interface conventions behavior is unchanged — the
  payoff is as the multiplier for **U32** (52 → ~238). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U32. Auto-derive `port_conventions` from the litex & amaranth platform files ✅

- Shipped 2026-07-14, **released in v0.14.0** (bundled with U21 + U31). The litex and amaranth sync parsers
  now emit a framework-derived `port_conventions.{litex,amaranth}` block for **241/246** boards
  (164/167 litex + 77/79 amaranth; the rest lack a clock or LEDs) via the new shared
  `scripts/framework_conventions.py`. Each advertises the framework's *own* port names — litex
  `clk100`/`user_led`/`user_sw`/`user_btn` (the raw `_io` names, not the normalized JSON net-names),
  amaranth `clk100`/`led`/`switch`/`button` — grouped into a vector or a `names[]` scalar bank (Basys3 /
  Nexys4 directional buttons), primary LED group picked (`led` over `rgb_led`), amaranth polarity from
  `PinsN`. Stamped `naming: "framework-derived"`; the matcher tries canonical blocks **first**
  (`_convention_precedence` in `sim_bridge.py`) so authoritative vendor data added later wins, and the
  A1 per-sub-key merge lets a framework block coexist with a canonical one. Exposed and fixed a native
  wrapper gap: a bank **narrower than the board's resource count** (litex `rgb_led` inflate `NUM_LEDS`
  past `user_led`) now zero-extends onto the board boundary, with wrapper default generics baked to the
  board counts so analyze == run. A litex Arty design (`hdl/native/arty_litex.vhd`) simulates unmodified
  on GHDL + NVC. Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### U33. Board-native population waves 2+ (registry-driven canonical conventions) ✅

- **Shipped 2026-07-15, released in v0.14.0.** Waves 1–4 populated vendor-canonical conventions across
  ~14 boards; combined board-native coverage reached **258/278**. Full detail →
  [roadmap_delivered.md](roadmap_delivered.md). The wave history and the forward notes below are
  retained as guidance for the ongoing canonical-population effort (**P2** / **P18**).
- **Progress:** ✅ **Wave 1** (5 Terasic teaching boards, U21) + the ✅ digilent-parser coverage fix
  (#229, +2). ✅ **Wave 2** (#231): 4 clean official-repo boards — Alchitry Au, Tang Nano 9K
  (active-low, cited), Icepi Zero, Trellisboard — plus a `resolve_commit_sha` `GITHUB_TOKEN` auth fix
  that unblocks clean commit-pinning for every future wave. ✅ **Wave 3** (#233): aligned the width
  cross-check with U32 (a source bank *narrower* than the board is a legit partial the native wrapper
  zero-extends — only *wider* is a mismatch) + Sipeed Tang Nano 20K (partial 6/7; the 7th LED is an
  RGB; active-low cited). ✅ **Wave 4** (#235): board-data quality fix — the litex & amaranth parsers
  classified LEDs with a bare `"led" in name` substring test that swept in `oled*` (OLED buses) and
  `segled_*` (7-seg lines); tightened to a token-boundary rule (keeps `m2led`/`led0`, drops
  `oled`/`segled`), fixing the phantom-LED counts on 7 boards and modeling Nexys4 (34→18 LEDs) + Numato
  Mimas A7 (20→8) `segled_*` as their real multiplexed 7-seg displays. This was the ULX3S "10-vs-8
  LEDs" blocker (a data-quality wart, not a canonical-population gap). Wave 4 also **populated Litefury
  - Nitefury II** (#237) — RHS Research PCIe cards, a clk+LED partial convention (`pcie_clkin_p` +
  `LED_A1..A4`), active-low cited to the vendor's own `CodeBlinker.v` — and established that **ICEBreaker
  Bitsy** stays on its framework convention (its canonical bank classifies to the RGB breakout, not the
  red+green primary, so a canonical block would regress it). **Empirical scoping
  (2026-07-14):** force-checking all 61 gate-eligible boards showed only **13** produce a clean,
  complete convention today; the *marquee* hobbyist boards (ICEBreaker, iCESugar, Tang Nano 20K, ULX3S,
  ULX4M) are **width-blocked** (source-vs-board-JSON count mismatch — the RZEasy pattern, needs
  per-board reconciliation and likely board-JSON edits, part of which Wave 4 addressed at the parser
  level), the Xilinx eval boards are **clk-only** (their pin-XML has no GPIO LEDs), so the "prioritize
  popular boards" aim below needs that reconciliation first (Wave 3+). Deferred map recorded in
  `waves.toml`.
- **Why:** U21 Part A built the whole registry → parser → generator → overlay pipeline but only
  **Wave 1 (3 Terasic boards)** shipped; the registry (#198) has ~124 fetch-verified sources awaiting
  population. This is the *quality* path — vendor-**canonical** conventions with distinctive real
  names (Terasic `LEDR` / `KEY` / `HEX`) and manual-verified polarity, which is where board-native
  mode earns its keep versus U32's framework names.
- **What:** Run successive population waves via `scripts/sync_port_conventions.py` (`waves.toml`),
  curating per-board as A4 did: verify each source is parseable + trusted, cross-check widths, add
  cited overlay entries for polarity / multi-clock / name-overrides. Prioritize boards users actually
  hand-write HDL for (Terasic teaching boards, popular Digilent / Xilinx dev boards).
- **Touches:** `docs/port_convention_sources/waves.toml` + `overlay.toml`; regenerated
  `boards/*/*.json` (production path). Mostly overlay-only, but two board-*parser* quality fixes fell
  out of the arc: the digilent section-header fix (#229) and the litex/amaranth LED-classifier
  token-boundary fix (#235).
- **Effort:** L (incremental; per-wave S–M).
- **Dependencies:** U21 ✅ (pipeline complete). Overlaps **P2** (sync curation).
- **Done when:** the registry's verified-source boards are populated wave-by-wave, each wave recorded
  in `waves.toml` with cited sources; unparseable-source boards (PDF / README-only) explicitly
  deferred.
- **Family disambiguation (the Arty case — keep in mind going forward):** "Arty" is a *family*, not a
  board. The repo already carries **15 Arty files**: **7 authoritative Digilent variants**
  (`digilent-xdc/`: original Arty + A7-35 / A7-100 / S7-25 / S7-50 / Z7-10 / Z7-20, each its own master
  XDC with a real `device`), 5 amaranth, and 3 litex (the litex A7/S7 leave `device: ""` because the
  variant is a runtime param, so they don't pin the silicon). A canonical convention must attach to the
  *exact* variant — key on `class_name` + `device`, never the fuzzy "Arty" name — and the
  low-specificity framework entries (litex's generic "Digilent Arty") are precisely the ones
  authoritative `digilent-xdc` data should out-rank via `_convention_precedence`. Multi-variant,
  multi-source families are the population-wave (and P18) stress test.
- **✅ Digilent XDC parser section-header fix (shipped 2026-07-14, #229 — one of the arc's two code
  touches; the other is the Wave 4 litex/amaranth LED-classifier fix #235; population waves themselves
  are overlay-only).** `digilent_parser._classify_section` recognized a
  clock section only when the header contained **both** "clock" *and* "signal", and a plain-LED section
  only by the *exact* string `led`/`leds`. Digilent's titles vary, so real clock/LED ports were silently
  dropped (the frequency still survived via the section-agnostic `create_clock` regex, so
  `default_clock_hz` stayed correct while `clocks[]` was empty and the convention had no `clk` → the
  native clk+LEDs floor failed). The clock matcher now accepts "clock" + a freq/`system`/`signal`
  qualifier **and excludes transceiver/mezzanine reference clocks** (an FMC card's GTP/MGT clock is the
  mezzanine's, not the FPGA fabric's — e.g. Nexys-Video `FMC Transceiver clocks … 156.25 MHz`; a fabric
  clock merely *sourced* from a peripheral — Eclypse-Z7's `125MHz Clock from Ethernet PHY`, port `clk` —
  is kept); the LED matcher is now a `\bleds?\b` word-boundary match (`4 LEDs`, not `OLED Display`).
  Regenerated from the pinned upstream (data-only diff, U32 regen discipline) + parser tests.
  **Recovered:** `usb104_a7-100t`, `cmod_s7-25` native (→ 267/278; Cmod S7-25 also regained 4 dropped
  user LEDs, count 1→5). **Still deferred:** `cora_z7-07s`/`cora_z7-10`/`eclypse_z7` regained a clock but
  are **RGB-LEDs only** (needs a treat-RGB-as-LED-bank decision); `genesys_zu-3eg`/`-3eg-d`/`-5ev-d` have
  **no fabric clock in the XDC** (Zynq US+ PL clock is PS-sourced) → need a cited **overlay** clock, not
  a parser change.

### Performance (mostly already done)

`memory/project_sim_performance.md` documents PR #31's tuning (37.7 fps, 0.0036x real-time on Arty A7-35; GHDL dominates at 98.4 %). Remaining cheap wins:

- **U23 ✅.** Dirty-flag redraw — skip `_draw()` when no LED / switch / button / 7-seg state changed since last frame. **Shipped 2026-07-23:** the `SimulationScreen` loop (`ui/simulation_screen.py`) skips the whole board/panel/overlay draw + buffer flip on any frame whose visual signature (`FPGABoard.visual_signature()` — quantized LED/seg levels + switch/button state + layout size), connection/pause state, and pygame events are all unchanged and no tooltip is dwelling (`FPGABoard.hover_active()`), while still ticking the fps cap. Pixels are unchanged (a skip leaves the surface byte-identical); a headless full-system benchmark of a static design skipped **~90% of frames at a steady 62 fps** (host draw share ~3% → ~0.5%), while dynamic designs redraw every frame. The `--benchmark` full-system report gained a `Drawn`/`Frames` line. **Done-when met.** Touched `ui/simulation_screen.py` + `ui/board_display.py` as scoped.
- **U24.** ~~Batch multiple `Timer` calls per frame at high speed-slider settings.~~ **Won't-do — resolved by measurement (U34 spike, 2026-07-16):** batching ×10 `Timer` calls per frame gained only **+3 %** on GHDL — the GPI round-trip is not the bottleneck (VHDL eval dominates), so the loop complexity is not worth it. The single-window child (U34) already free-runs the simulator to saturation on the benchmark path. **Effort:** M (not pursued).
- **U25 ✅.** Profile GHDL GPI vs VHDL eval to find the next bottleneck. **Shipped 2026-07-23:** written report at [u25_ghdl_perf_profile.md](u25_ghdl_perf_profile.md). Top-3 with data: (1) **build config** — GHDL's configure *default* is a debug build (`enable_checks=true`: unoptimized asserting GRT + `-O0` AOT ieee libs); a `--disable-checks` rebuild recovered **+40–70% on LLVM AOT** (mcode +2–9%), shrinking NVC's edge to ~1.5× on conventional workloads and 13.3×→8.6× on `rgb_rainbow`; (2) **per-op standard-library call cost** (generic `numeric_std` routines + array-temp copies per operator — the architectural residual NVC wins on); (3) **wake structure × per-wake cost** (per-clock-wake designs are the pathological class). GPI/VPI overhead measured **negligible** — confirms U24's won't-do. Local backends rebuilt `--disable-checks`; CI unaffected (pins release binaries).

The larger active performance + UX initiative:

- **U34 ✅.** Single-window simulation. Shipped to main 2026-07-17 (arc: process layer #252 → flag-gated `SimulationScreen` #253 → default flip + two-mode benchmark #254 → single-window review fixes #255 → legacy-removal closeout). The launcher's pygame window persists for the whole session; the GHDL/NVC + cocotb child runs **headless** and streams signal state over an IPC link (`sim_link`) to a `SimulationScreen` rendered in place — no window is created or destroyed between launcher start and app exit. Measured throughput gain (GHDL **+16–26 %**, NVC **×4.3**) at a responsive ~62 fps host UI; `SimExit` relocated to `ui/results.py`. Unblocks **U23** (its draw loop is now `ui/simulation_screen.py`). **Released in v0.15.0** (2026-07-17). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

See also **P1** (NVC elaborate-once / run-many) in the [Icebox](#icebox).

---

## Part 2 — Developer-facing improvements

### Tier 1 — DRY: collapse the duplications

#### D1. Generate the VHDL wrapper from one source ✅

- Shipped 2026-05-28. Unblocks **U21** / **U22**. Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### D2. Backend base class with override-only differences ✅

- Shipped 2026-06-25 (PR #115). `_SimBackend` is now an ABC; unblocks **U20** (a third backend overrides only `NAME` + the command builders). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### D3. UIComponent base class ✅

- Shipped 2026-07-07 (PR #183). Abstract `UIComponent` base holds the `(index, info)` ctor, `index` / `info` / `rect`, and the `label` property (prefix fallback via `_LABEL_PREFIX`, else `ComponentInfo.display_name`); `LED` / `Switch` / `Button` inherit it, `FPGAChip` / `SevenSeg` stay standalone. Enables **U3** (single `list[UIComponent]` for hover hit-testing). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### D4. Shared button-drawing helper ✅

- Shipped 2026-05-31 (PR #83). `ui/widgets/button.py` (`ButtonStyle` + `draw_button`); **U7** should reuse it (U5 ✅ did). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### D5. Platform-aware path helper

- **Why:** `_build_sim_env()` (`sim_bridge.py`) repeats the PATH-prepend pattern for Windows and Linux; the `IS_WINDOWS` branching is interleaved with logic that doesn't actually differ.
- **What:** Extract `_compose_path(extra: list[str], var: str = "PATH") -> str`; flatten Windows/Linux branches to differ only in their `extra` list contents.
- **Touches:** `src/fpga_sim/sim_bridge.py`. Modest LOC reduction, large clarity win.
- **Effort:** S.
- **Dependencies:** None.
- **Done when:** `_build_sim_env()` has no interleaved `if IS_WINDOWS` blocks; platform differences are isolated to the `extra` path lists.

#### D15. Consolidate scattered colors into the single source of truth ✅

- Shipped 2026-06-24 (PR #109). `ui/theme.py` (`Theme` + swappable `THEME`); front-loads **U6**'s container shape (see U6's ⚠ carried-forward note). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

### Tier 2 — Architecture & state

#### D6. Extract a `ScreenController` from `__main__.py` ✅

- Shipped in two stages: **D6a ✅** (screen-result enums, PR #121) + **D6b ✅** (2026-07-05, PR #168 — `ScreenController` + `SessionState` in `controller.py`; `main()` is now a thin driver). U5's save-on-pick landed in `on_vhdl_loaded` as designed (U5 ✅). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### D7. Decompose `start_simulation()` *(pre-U34: `launch_simulation()`, deleted)*

- **Why:** `sim_bridge.py` mixes env construction, generic injection, NVC re-elaboration, env-var marshalling, and child invocation.
- **What:** *Largely delivered by U34 ✅ (v0.15.0):* the prep half exists as `_prepare_simulation()` (seg detect, analyze/elaborate, waveform resolve, env + cmd build) with subprocess-free env unit tests in `tests/test_sim_child.py`. Remaining scope: extract `start_simulation()`'s spawn tail (`Popen` + stderr reader thread + link attach) into an `_invoke_run`-style seam — the wrap point **D16** needs.
- **Touches:** `src/fpga_sim/sim_bridge.py` — `sim_runner.py` once **D17** lands; tests extend `tests/test_sim_child.py`.
- **Effort:** S (was M — U34 delivered the prep split).
- **Dependencies:** None, but **order after D17**: that split moves this seam into `sim_runner.py`, so doing D7 first means extracting it twice.
- **Done when:** `start_simulation()` is a thin orchestrator over `_prepare_simulation()` plus a spawn seam D16 can wrap without touching prep.

#### D17. Decompose `sim_bridge.py` + one `paths.py` ✅

- **Why:** `sim_bridge.py` is **3,067 lines** and nine unrelated concerns — 2.5× the next-largest
  source file (`ui/board_display.py`, 1,222) and 22% of `src/`. It already carries `# ── section ──`
  banners that *are* the split lines: config · backends · discovery · venv/libpython · VHDL
  interface + contract · **the board-native convention matcher (728 lines)** · wrapper rendering +
  `analyze_vhdl` · waveform · runner. 46 import statements across 35 files point at it. It is also
  where the classroom arc's two largest pieces (**U53** pin map, **U48** generic override) would
  otherwise land — which is why this is done *first* in that arc rather than eventually: after the
  split they are written into small modules instead of growing the big one. And a student who reads
  this repo, as some of them will, meets that file first.
- ⚠ **The landmine that shapes the design:** four `Path(__file__).parent.parent.parent` constants
  live in this module (`_DUTY_FRAGMENT_DIR`, `_WRAPPER_TEMPLATE`, the venv default, and `_root` in
  the analyze path) — **two of them on the exact path a student's file travels**
  (`analyze_vhdl` → `_generate_wrapper`) — so moving the module one directory deeper would silently
  break all four. Four more sit in `board_loader.py`, `controller.py`, `__main__.py` and
  `scripts/generate_board_images.py`; `ui/icons.py` uses the correct `.resolve().parent` form.
- **What:** (1) land **`fpga_sim/paths.py`** first and in the same PR — one `REPO_ROOT` plus
  `HDL_DIR` / `BOARDS_DIR` / `SIM_DIR` replacing all eight fragile chains. (2) Split into **flat
  sibling modules in `fpga_sim/`, never a subpackage**: `sim_backends.py` · `sim_discovery.py` ·
  `vhdl_contract.py` · `conventions.py` · `wrapper.py` · `waveform.py` · `sim_runner.py`, leaving
  `sim_bridge.py` as a **re-export shim** carrying a section map, so all 46 import sites keep
  working. A `fpga_sim/sim/` package would change every module's depth (the landmine above) and
  would also collide conceptually with the top-level `sim/` directory already on the child's
  `PYTHONPATH`.
- **Touches:** `src/fpga_sim/sim_bridge.py` → the seven new siblings + `paths.py`;
  `board_loader.py`, `controller.py`, `__main__.py`, `scripts/generate_board_images.py` (the path
  constants); `docs/architecture.md` ("Simulator backends" and "How board-native works"), the
  CLAUDE.md file table, CONTRIBUTING → "Backend dispatch design".
- **Effort:** M (1.5–2 d) — classroom-arc PR 2, kept in that arc by decision D-6 when multi-file
  (**U51**) was traded out to pay for it.
- **Dependencies:** none. **D7**'s remaining spawn-seam scope and **D16**'s wrap point both land in
  `sim_runner.py` afterwards, so both are cheaper *after* this than before.
- **Done when:** no module exceeds ~800 lines; ruff, mypy and the **full** pytest — including the
  slow GHDL and NVC jobs, which are what exercise `_WRAPPER_TEMPLATE` and `_DUTY_FRAGMENT_DIR` — are
  green; CI is green on all platforms; and the architecture docs describe the new shape.

#### D16. Sandbox the simulation subprocess (untrusted-VHDL isolation)

- **Why:** A user-supplied `.vhd` is *executed*, not just parsed — the tool analyzes, elaborates, and **runs** it — so a downloaded design is a code-execution vector. On the **default GHDL** backend a design can read/write any file the user can via `std.textio` (enough to exfiltrate `~/.ssh/id_rsa` or overwrite `~/.bashrc`); on any **native-codegen** backend — NVC *and* GHDL-LLVM/JIT/GCC; only GHDL mcode blocks the route (scope corrected 2026-07-30; the earlier NVC-only framing was wrong) — it escalates to full native code execution: a `VHPIDIRECT` foreign binding resolves arbitrary libc symbols (`system`/`execve`/`socket`), empirically verified on NVC with a bare `.vhd` calling `getpid`/`geteuid`. It runs with the invoking user's privileges (not root — so not a direct kernel rootkit, but ample for data theft, tampering, a reverse shell, or fetching a second stage). Board **JSON is not a risk** (pure `json.loads` + typed coercion; values reach VHDL only as single `-g` argv elements — no shell, no injection). Reported to NVC via private disclosure (2026-07-04); **this card is the local mitigation and does not depend on an NVC fix** — it also closes the GHDL file-I/O vector that exists on the default backend. **Update 2026-07-30 → priority raised:** NVC closed the disclosure as intended behavior (wontfix), so this card is the **only** mitigation. Scheduled as v0.26.0, "the trust release" (see [Current focus](#current-focus); v0.24.0 → v0.25.0 on 2026-09-05 with the classroom-arc renumber, v0.25.0 → v0.26.0 on 2026-10-31 when U56 moved ahead); the interim README/user-guide warning that a design executes with the user's privileges shipped 2026-08-05. The classroom arc does not change the exposure either way — its students run designs they wrote themselves.
- **What:** A new `sandbox.py` that wraps the sim **run** subprocess in **bubblewrap (`bwrap`)** when available. Policy: **auto-on when `bwrap` + unprivileged user namespaces are present; warn-and-continue otherwise** — encourage, never mandate (mandating breaks Windows/macOS, hardened-kernel Linux, and adoption). Override via `FPGA_SIM_SANDBOX=auto|off|require|bwrap` (and a toggle in the **U5 ✅** Settings dialog). The sim legitimately needs **zero network**, so `--unshare-net` is a zero-cost, high-value control that kills the NVC exfil path outright.
- **Verified bind set** — *prototyped against `bwrap` 2026-07-04: a real headless `blinky` GHDL+cocotb run behaved identically sandboxed vs. unsandboxed (same `TESTS=4 PASS=3 FAIL=1`, VPI loaded); `pygame`+`cocotb`+`fpga_sim` imported fine inside; an in-sandbox network connect was blocked; a planted `$HOME` secret was hidden:*
  - **Strategy A (recommended default — robust, distro-agnostic):** `--ro-bind / /`, then *subtract* — `--dev /dev`, `--proc /proc`, `--tmpfs /tmp`, `--bind <work_dir> <work_dir>` (rw) + `--chdir <work_dir>`, `--tmpfs $HOME` (hides personal files), then re-expose **read-only** the two paths under `$HOME` the sim needs: the **project root** (`src/`, `sim/`, `.venv` incl. cocotb libs, `hdl/`) and the **uv interpreter root** `~/.local/share/uv/python` (venv-symlink target + libpython). Plus `--unshare-net --die-with-parent --new-session`.
  - **Strategy B (tighter minimal allowlist):** bind only `/usr` (+ usrmerge symlinks `/lib`,`/lib64`,`/bin`,`/sbin`), `/etc`, the project root, and the uv interpreter root — same isolation/`$HOME`/work-dir/net flags. Both confirmed working.
  - **Derive the bind list from the paths `_build_sim_env()` already computes** (`PATH` / `LD_LIBRARY_PATH` / `PYTHONPATH` / `PYGPI_*`), not a hard-coded list, so it stays correct if the venv or toolchain moves.
- **Touches:** new `src/fpga_sim/sandbox.py`; `src/fpga_sim/sim_bridge.py` (`start_simulation` — wrap the headless child `Popen` (U34); optionally the analyze/elaborate runs; **D17** moves all of that into `sim_runner.py`, which by then is the wrap point); `session_config.py` / Settings (**U5** ✅) for the toggle; a docs note that HDL is executable code; new `tests/test_sandbox.py`; one Linux-only CI job.
- **Effort:** M (wrapper + detection + tests + docs + CI job). The wrapper is small; getting the bind set right was the risk, and it is now prototyped.
- **Performance (benchmarked 2026-07-04):** negligible for bwrap and for syd's Landlock-only `syd-lock`; catastrophic only for the full `syd` seccomp supervisor. **bwrap** adds a **one-time ~5–6 ms** namespace/mount-setup cost (lost in the sim's ~150–200 ms elaboration jitter) and leaves **steady-state throughput at ~94–97% of native** (~50.2k `full_ro` / ~48.9k `allowlist` vs ~52.3k plain cocotb-driven cycles/s, median of 5, = 96%/94%; an earlier same-day session measured ~97%, 48.6k vs 49.9k) — i.e. the **effective simulated clock rate is not meaningfully lowered.** Namespaces are transparent after setup (no per-syscall interception; bwrap applies no seccomp filter by default), bind mounts are native-speed, and `--unshare-net` is free at runtime. Measured headless (the compute path that defines the rate); a bound display socket should add no per-frame cost (bind-mounted sockets are native I/O — inferred, not separately benchmarked). **syd splits into two very different tools when benchmarked.** **(a) The full `syd` supervisor (seccomp + user-notify)** *can* run the pipeline — via three exec relaxations (`allow_unsafe_exec_{nopie,stack,memory}`, the last so the mcode JIT isn't SIGSYS-killed), pointing cocotb at libpython by **absolute path** through `LIBPYTHON_LOC` (all cocotb libs carry `RPATH=$ORIGIN`, so the libpython *soname* search was `LD_LIBRARY_PATH`'s only job — and no flag preserves `LD_LIBRARY_PATH`), and restoring `PYTHONPATH` with `-mpassenv+PYTHONPATH` — reaching `TESTS=1 PASS=1`. **But steady-state collapses to ~280–300 cocotb cyc/s, ~170–190× slower than native's ~52k**, and mediating *only* the network (`-msandbox/net:on`) is just as slow (~304 vs ~279 cyc/s) as full FS+net: the tax is intrinsic to seccomp user-notify trapping the syscall-heavy GPI hot loop — **no fast-but-protective `syd`-supervisor config exists** (plain seccomp-BPF filtering is cheap; the tax is the user-notify supervisor) — plus ~175 ms setup (≈30× bwrap). **(b) syd's Landlock-only launcher `syd-lock(1)` is the opposite — it runs the sim at native throughput: 52,687 cyc/s, 100.8% of plain (parity — the +0.8% is measurement noise), ~2.5 ms setup (below bwrap's ~6 ms)** — because Landlock is an in-kernel LSM with no userspace round-trip. Scoped read rules (`-r /usr -r /etc -r <project> -r <uv-python>`, `$HOME` omitted) blocked reading a planted `~/.secret` (open → EACCES; unlike bwrap's `--tmpfs $HOME` this denies content, not *existence* — stat is not a Landlock-handled right); writes confine via `-w <work_dir>`; and on Landlock ABI ≥4 (kernel ≥6.7; this host reports ABI 8) **TCP egress is denied by default** (connect → EACCES unless a port is granted via `-c`), closing the NVC *TCP* exfil path at zero runtime cost (caveat: Landlock's net rights are TCP-only — UDP/ICMP are unhandled, so e.g. UDP DNS can still pass; bwrap's `--unshare-net`, which removes the interface entirely, stays the stronger network cut). `syd-lock` needs none of the seccomp relaxations (no ELF check) and no env fixes beyond native. **Net: on a modern-kernel Linux host, `syd-lock` matches native speed with in-kernel FS + network confinement — a viable bwrap alternative or a defense-in-depth co-layer; only the *seccomp* `syd` supervisor is the wrong tool.** The lesson: for this workload kernel-space enforcement (namespaces *or* Landlock) is ~free, while userspace syscall mediation (seccomp user-notify) costs ~180×.
- **Dependencies:** Soft: **D7** (extracting `start_simulation`'s spawn seam gives the clean place to wrap). Independent of the NVC upstream fix.
- **Open issues to resolve at implementation:**
  - **~~GUI-in-sandbox is the residual hole~~ — resolved by U34 ✅ (v0.15.0).** The "medium-term" split this bullet used to propose shipped as the single-window architecture: the sim child is headless (no pygame, no display) and streams LED/switch/seg state to the launcher over `sim_link`, so the sandbox needs no display access and full lock-down now applies to interactive runs too (X11's lack of inter-client isolation is no longer this card's problem).
  - **Cross-platform gap:** `bwrap` is Linux-only. Document the reduced protection on Windows/macOS; future per-OS backends = macOS `sandbox-exec`, Windows AppContainer / Job objects.
  - **userns availability:** unprivileged user namespaces are off on some distros / WSL1 / hardened kernels — detect and fall back with a visible warning.
  - **Session log — resolved by U34:** `save_session_stats()` moved to the host (`SimulationScreen`), so the sandboxed child no longer writes it. Waveform dumps still write from the child (`--vcd`/`--wave`, default under `~/.fpga_simulator/waveforms/`) — bind that dir rw when capture is on.
  - **firejail** is an easier-UX alternative but is **setuid-root** (a wrong-direction attack surface for running untrusted code) — offer as opt-in, not the default. **`syd-lock`** (syd's Landlock-only launcher) is a measured **performant** backend worth supporting as an alternative/co-layer where Landlock ABI ≥4 (kernel ≥6.7) is present — native throughput with in-kernel FS + default-deny-TCP confinement (derive `-r`/`-w`/port rules from the same `_build_sim_env()` paths; below ABI 4 it degrades to FS-only, and Landlock adds no PID/mount/user-namespace isolation — bwrap's layer — which is what makes co-layering attractive). The full **syd** seccomp supervisor (~180× slower here, and syd 3.56's supervisor has a confirmed not-profile-fixable self-kill defect under syscall-heavy load on many-CPU hosts — `syd-lock` is structurally immune) and **nsjail** remain power-user options, not the default.
- **CI:** add a Linux-only job — install `bubblewrap`, run the existing headless sim *through* the wrapper, and assert (a) output matches the unsandboxed run and (b) an in-sandbox network connect fails. Headless (`SDL_VIDEODRIVER=dummy`) exercises the fully-locked-down config. Don't gate the cross-platform matrix on it.
- **Done when:** the sim run is wrapped in `bwrap` when available (auto, with an explicit log line), falls back with a visible warning when not, and honors `FPGA_SIM_SANDBOX`; a headless sim runs identically sandboxed; an in-sandbox network attempt fails and `$HOME` is not readable; a Linux CI job proves both; docs state that simulating an untrusted design without a sandbox runs it with your privileges.

### Tier 3 — Type safety & tooling

#### D8. mypy strict mode ✅

- Shipped. `pyproject.toml`'s `[tool.mypy]` now carries a single `strict = true` (13 bundled flags, superseding the five it used to list individually); `uv run mypy .` is clean across 84 files and CI enforces it via the existing `uv run mypy .` step. Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### D9. `Literal` types for stringly-typed identifiers ✅

- Shipped. `Simulator = Literal["ghdl", "nvc"]` in `sim_bridge.py`; extend with `"iverilog"` when **U20** lands. Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### D10. Pin pre-commit hooks consistently; add `.editorconfig` ✅

- Shipped; superseded 2026-06-22 (#102) — hooks now run *local*, tracking `uv.lock`. Full detail → [roadmap_delivered.md](roadmap_delivered.md).

### Tier 4 — Documentation

#### D11. Module + mock-class docstrings ✅

- Shipped (#104 later moved the parser to `scripts/amaranth_parser.py`). Full detail → [roadmap_delivered.md](roadmap_delivered.md).

#### D12. Architecture diagram in CONTRIBUTING.md (partially done)

- **Why:** CLAUDE.md has a great file-role table. CONTRIBUTING.md now *has* an "Architecture overview" section (two-process model, VHDL-side clock, SimPanel, board-sync table, session state) — but in **prose**, deferring the deep view to the README, with no diagram or dataclass/contract summary.
- **What (remaining):** Add an **ASCII data-flow diagram** (launcher → sim subprocess) plus the `BoardDef` / `ComponentInfo` / `SevenSegDef` dataclass shapes and the VHDL contract summary — or, if the prose section is judged sufficient, close D12 as done.
- **Touches:** `CONTRIBUTING.md` (extend the existing `## Architecture overview`).
- **Effort:** XS (section scaffolding already exists).
- **Dependencies:** None.
- **Done when:** the Architecture overview includes an ASCII data-flow diagram and the dataclass/contract summary (or a documented decision that the prose suffices).

### Tier 5 — Tests

#### D13. Platform-specific `_build_sim_env` coverage

- **Why:** `tests/test_sim_bridge_backend.py` doesn't exercise the Windows vs Linux PATH / PYTHONHOME divergence; bugs there only surface on the actual platform.
- **What:** Parameterize tests with `monkeypatch` on `sim_bridge.IS_WINDOWS`; assert env dict shape for both branches.
- **Touches:** `tests/test_sim_bridge_backend.py`.
- **Effort:** S.
- **Dependencies:** None. Easier after D5 (platform-aware path helper) since branches will be cleaner.
- **Done when:** tests verify env dict contents for both `IS_WINDOWS=True` and `IS_WINDOWS=False`.

#### D14. Session-config edge cases ✅

- Shipped incrementally; completed by **U5 ✅** (2026-07-06, PR #169), whose merge-on-write made unknown-key preservation load-bearing. Full detail → [roadmap_delivered.md](roadmap_delivered.md).

---

## Dependencies

### Dependency table

Hard dependencies ("requires") must be completed before the blocked item can start. Soft dependencies ("benefits from") are not blockers but reduce effort or improve quality.

| Blocked item | Requires | Reason |
|---|---|---|
| ~~**U6** (Theme system)~~ ✅ | ~~**U5** (Settings dialog)~~ ✅ | Theme row now enabled and applies the choice live — both shipped |
| ~~**U6** (Theme system)~~ ✅ | ~~**D15** (Color consolidation)~~ ✅ | `set_theme()` swaps the `Theme` object's contents in place — both shipped |
| **U27** (User JSON themes) | ~~**U6** (Theme system)~~ ✅ | Registry + `set_theme()` shipped; U27 makes the registry dynamic |
| ~~**U10** (Waveform capture)~~ ✅ | ~~**U5** (Settings dialog)~~ ✅ | Both shipped; the reserved key became the tri-state `waveform` |
| **U18** (Recent files) | ~~**U5** (Settings dialog)~~ ✅ | `recent[]` is populated on every pick + launch |
| **U19** (Metrics checkbox) | ~~**U5** (Settings dialog)~~ ✅ | Settings dialog shipped; `metrics_enabled` session key reserved |
| **U20** (Verilog support) | ~~**D2** (Backend ABC)~~ ✅ | Third backend now overrides only `NAME` + command builders |
| ~~**U21** (Board-native VHDL)~~ | ~~**D1** (Wrapper merge)~~ ✅ | Adapter logic in unified template |
| ~~**U22** (7-seg physical mux)~~ ✅ | ~~**D1** (Wrapper merge)~~ ✅ | Shipped 2026-07-23 as the board-native `scan` style (no template placeholders) |
| ~~**D6b** (ScreenController)~~ ✅ | ~~**D6a** (Screen-result enum)~~ ✅ | Enum-typed transitions in the controller — both shipped |
| **U54** (Testbench runner) | **U51** (Multi-file designs) | A testbench plus the design it tests is by definition more than one file; U51 is the analysis loop U54 runs on top of |

### Soft dependencies

| Item | Benefits from | Reason |
|---|---|---|
| **U1** (Help dialog) | **D4** (Shared button helper) ✅ | Consistent "Close" button styling |
| **U3 ✅** (Tooltips) | **D3 ✅** (UIComponent base) | Unified hit-testing across component types |
| **U5** (Settings dialog) | **D4** (Shared button helper) ✅ | Reuse button rendering in dialog |
| ~~**U7** (In-sim toolbar)~~ ✅ | **D4** (Shared button helper) ✅ | Consistent toolbar button styling |
| **U8** (Splash) | **U0** (Board filtering) | Left panel already has filter chips |
| ~~**D9** (Literal types)~~ ✅ | — | Extend the `Simulator` alias in `sim_bridge.py` to add `"iverilog"` when U20 lands |
| **D13** (Env tests) | **D5** (Path helper) | Cleaner branches are easier to test |
| **D16** (Sandbox sim) | **D7** (`start_simulation` split) | the spawn seam is where the `bwrap` wrap belongs |
| **U53** (Project pin map) | **D17** (`sim_bridge.py` split) | the pin map extends the contract matcher and the wrapper renderer — after the split it is written into the new small modules instead of growing the 3,067-line one |
| **U48** (Frozen-board advisory) | **U53** (Project pin map) | the generic override passes through *three* wrapper kinds; doing it once U53's exists covers all three in one pass |
| **D7** (`start_simulation` split) · **D16** (Sandbox sim) | **D17** (`sim_bridge.py` split) | D17 relocates the spawn seam both cards target into `sim_runner.py` — order after it, or extract twice |

### Dependency graph (hard dependencies only)

```text
D1 (wrapper merge) ✅ — U21 and U22 are now unblocked

D2 (backend ABC) ✅ — U20 unblocked; a third backend overrides only NAME + command builders
 └──> U20 (Verilog support)

U5 (settings dialog) ✅ — U6 ✅ + U10 ✅ shipped; U18 / U19 remain unblocked
 ├──> U6  (theme system) ✅     # also required D15 (below)
 ├──> U10 (waveform capture) ✅
 ├──> U18 (recent files)
 └──> U19 (metrics checkbox)

D15 (color consolidation) ✅ — U6 (theme system) ✅ — both shipped
 └──> U6  (theme system) ✅

U6 (theme system) ✅ — U27 is now unblocked
 └──> U27 (user-defined JSON themes + example scheme pack)

D6a (screen-result enum) ✅ — D6b (ScreenController) ✅ — both shipped

U51 (multi-file designs)      # back in the classroom arc 2026-09-06 (D-5 reversed)
 └──> U54 (testbench runner)
```

All other items (U0, U1, U2, U3, U4, U8, U9, U11-U17, U21-U25, U28-U30, U48-U50, U52, U53, D3-D5, D7-D17) are independently shippable — though the classroom arc orders several of them deliberately (soft table above): D17 before U53 before U48.

---

## Suggested merge order

> **Historical record.** This table is the 2026-07-09 sequencing, kept for the delivery history
> (the ✅ marks are accurate); arcs have rightly jumped it since (U22, U34, and the U39–U44
> plans). The live queue is [Current focus](#current-focus) at the top of this document.

A practical sequencing if all items were in flight (impact-weighted, with foundations early enough to unblock later work). Sprint 1 is split into two sub-sprints to keep batch sizes manageable (~8-12 h each).

| Sprint | Theme | Items |
|---|---|---|
| **1a** | Quickest wins + foundations | ~~U0 Board filtering~~ ✅ · ~~U11 Reset key~~ ✅ · ~~U12 Board summary format~~ ✅ · ~~D1 Wrapper template merge~~ ✅ · ~~D9 Literal types~~ ✅ · ~~D10 .editorconfig + hook pins~~ ✅ · ~~D11 Mock-class docstrings~~ ✅ |
| **1b** | Small features + DRY foundations | ~~D4 Shared button helper~~ ✅ → ~~U13 Arrow/Page nav~~ ✅ → ~~U1 Help dialog~~ ✅ → ~~U2 Analysis spinner~~ ✅ · ~~D2 Backend base class~~ ✅ · ~~U26 Visual README~~ ✅ |
| **2** | Foundations that unblock later UX | ~~D6a Screen-result enum~~ ✅ · ~~D6b ScreenController~~ ✅ · ~~D15 Color consolidation~~ ✅ · ~~U5 Settings dialog + extended session~~ ✅ · ~~D8 mypy strict~~ ✅ |
| **3** | Visible polish | ~~U3 Tooltips~~ ✅ · ~~U4 Contextual errors~~ ✅ · ~~U6 Theme system~~ ✅ · ~~U7 In-sim toolbar~~ ✅ |
| **4** | Feature breadth | U8 Splash · ~~U9 PWM brightness~~ ✅ (grew into the LED-complete arc U9/U36–U38 → v0.17.0 + v0.18.0) · ~~U10 Waveform~~ ✅ · U23 Dirty-flag redraw · U27 User JSON themes |
| **5** | Waveform polish | ~~U28 Auto-emit `.gtkw`~~ ✅ · ~~U29 `FPGA_SIM_WAVEFORM` env + auto-open~~ ✅ · ~~U30 "Include memories" (`--dump-arrays`)~~ ✅ |
| **6** | Board-native VHDL (lab↔sim round-trip) | ~~U21~~ ✅ **shipped 2026-07-13** (A0–B4, PRs #209–#222) per [`u21_board_native_vhdl_plan.md`](plans/u21_board_native_vhdl_plan.md). **Coverage follow-on (raised the 23/278 genuine-usable count to 258/278 — see the "Board-native VHDL coverage" note under U22):** ~~U31~~ ✅ partial-interface → ~~U32~~ ✅ litex/amaranth auto-derive (241/246 boards) → ~~U33~~ ✅ canonical population waves. **All released in v0.14.0** |
| **7** | Iteration & panel UX | U18 Recent files (+ keep dir on retry) · U14 Pause/resume · U15 Compact SimPanel · U19 Metrics checkbox |
| **8** | Startup hardening + dev-DRY base | U16 Min window size · U17 Font pre-alloc · **D5 Path helper** → D13 Env-branch tests · D12 Arch diagram |
| **9** | Untrusted-VHDL isolation | **D7 Decompose `start_simulation`** → D16 Sandbox the sim subprocess |
| **10** | Performance deep-dive | ~~U25 Profile GHDL GPI vs eval~~ ✅ (2026-07-23 — report: [u25_ghdl_perf_profile.md](u25_ghdl_perf_profile.md)) · ~~U24 Batch `Timer` calls~~ (won't-do, resolved by measurement) · ~~**U34 single-window**~~ ✅ (shipped ahead of this sprint — own release, v0.15.0) |
| **11** | Verilog / SystemVerilog | U20 Verilog support (Icarus) |
| **12** | 7-seg physical mux | ~~U22 7-seg physical scan interface~~ ✅ **shipped 2026-07-23** (v0.19.0 milestone, PRs #323/#324 + Phase E) — pulled ahead of sprints 7–11 off the U9 duty-engine head start |

**Status (2026-07-09).** Sprints 1a, 1b, **2, and 3 are fully shipped**, and **milestone v0.13.0 is now a waveform-themed release** (re-cut 2026-07-09): **U10 ✅** (capture, PR #187, issue #186) plus the folded-in **Sprint 5 waveform-polish** cards **U28 ✅** (`.gtkw`, PR #192) / **U29 ✅** (env + auto-open, PR #193) / **U30 ✅** (include memories, PR #196 / issue #191 — completing **Sprint 5** and the **v0.13.0** waveform release, 2026-07-11); the other Sprint-4 UX cards **U8 / U9 / U23 / U27** moved to **v0.14.0**. Sprint 3 (milestone v0.12.0) delivered **U6 ✅** (Theme system, PR #178), **U4 ✅** (Contextual errors, PR #181), **U7 ✅** (In-sim toolbar, PR #182), and **U3 ✅** (Tooltips, PR #184) — with the **D3 ✅** UIComponent-base refactor (PR #183) landed first as prep for U3. The phases otherwise remain correctly ordered. **Sprints 5–12 are now mapped** (2026-07-09) from the previously-unscheduled backlog — waveform polish (5) → board-native VHDL (6, its own sprint per the lab↔sim round-trip priority) → iteration / panel UX (7) → startup + dev-DRY base (8) → untrusted-VHDL isolation (9) → performance (10) → Verilog (11) → 7-seg physical mux (12). The only cross-item constraints are the soft chains **D5 → D13** and **D5 + D7 → D16**, both honored (D5 in 8; D7 + D16 in 9); every other 5–12 sprint is order-free. Per the hybrid backlog model, only the *active* sprint gets a GitHub milestone + issues — 5–12 stay strategy-only until promoted.

---

## Icebox

**Parked / deferred-on-trigger items.** Each carries a **trigger** — the condition under which it should graduate into a tier above. Unlike the tiered backlog these are blocked or speculative, so they hold no sprint slot and don't appear in the dependency graph. *(Consolidated here 2026-06-27 from session memory, where neither contributors nor a future maintainer could see the item or watch its trigger.)*

**Embedded-core follow-up arc — complete 2026-07-02 (PRs #140–#154):** [`embedded_core_improvement_plan.md`](plans/embedded_core_improvement_plan.md) — turned the 2026-07-02 review behind **P7**'s and **P8**'s notes below into ordered, executable phases; its status ledger has the per-phase PRs.

| ID | Item | Trigger to schedule | Effort | Notes |
|---|---|---|---|---|
| **P1** | NVC backend tuning — elaborate-once, run-many | Any push to raise NVC simulation throughput | M | `start_simulation()` re-elaborates NVC (`-e`) on every run (see **D7**). Caching the elaborated design across runs of the same VHDL would cut per-run startup. NVC-only (GHDL has no separate elaborate step); benchmark before/after. |
| **P2** | Board-sync Phase 3 — merge-aware / curation sync | Upstream removes a board we ship (recon to date: 0 removed) | L | Retain upstream-removed boards, dual upstream/adopted timestamps, `--check`, `--with-dates`. The schema `source` block permits additive provenance fields. A *subset* (preserve hand-added `port_conventions` / `peripherals` on re-sync, ~10 lines) shipped as **U21 Phase A1 ✅** (#210). Maintainer tooling in `scripts/sync_*.py`, not the app. |
| **P3** | Mercury board 7-segment | A user requests it, or the I2C-expander path becomes worth modeling | M/L | Mercury's display sits behind an I2C GPIO expander (not directly pinned), so it was excluded from 7-seg v1. Needs an expander model + readback path. |
| **P4** ✅ | Python 3.14 in the CI matrix | fired 2026-09-07 | S | **Shipped.** The trigger was written as "cocotb ships `cp314` wheels", and re-checking the *tags* rather than the release dates is what fired it: **cocotb 2.1.0 ships `cp314`** (macOS x86_64 + arm64, Linux x86_64, Windows; still no Linux aarch64 wheel, so that leg keeps building the sdist). `requires-python` is now `>=3.10,<3.15` — 3.15 stays out because cocotb has no `cp315` yet, though pygame-ce does — and the matrix runs 3.10 through 3.14, closing the 3.11 hole at the same time. **The real work was not the version bump:** cocotb 2.1 changed the GPI loading contract, requiring a `GPI_USERS` load list with libpython *first*, and that failed identically on 3.12 — a cocotb migration wearing a Python problem's clothes. `sim_runner` sets it in a way both 2.0 and 2.1 accept. Note cocotb 2.1 also adds `pytest>=6` as a **runtime** dependency. |
| **P5** | Sync-time peripheral extraction | A peripheral type becomes consumable — the sim gains a peripheral model (VGA/audio/…), or the board-info UI wants to list on-board peripherals | M | All three parsers extract only LED/button/switch (+clock/7-seg) and discard everything else — `peripheral` appears nowhere in `scripts/` or `src/`. Upstream exposes the data richly: amaranth already has typed `Resource` stubs (`VGAResource`, `UARTResource`, `SDRAMResource`, `DDR3Resource`, …) that are currently inert; Digilent XDC section headers (`## VGA`, `## Audio`, …) are already parsed, then dropped; litex `_io` names (`serial`, `sdram`, `eth`, …) need a name→type map. `BoardDef` has no `peripherals` field, so the 6 hand-authored `custom/` boards' `peripherals` blocks are schema-valid but silently dropped at load. Needs: parser extraction → new `BoardDef.peripherals` field → JSON round-trip (the schema already defines `peripheral`). **The `BoardDef.peripherals` round-trip subset is scheduled in the U39–U41 arc (its Phase 2); the parser-extraction remainder is P28, reserved in that plan.** Auto-extracted data is shallower than the hand-curated attributes (`bits_per_channel`, `size_mb`, chip names). Complements **P2** / **U21** (preserve hand-added peripherals on re-sync) and the eventual per-type discriminated-union schema. **Addressable/serial RGB (ws2812-style) routes here too** (decided at U37): the census found 1-pin `rgb_led` impostors (colorlight_i9plus, sipeed_tang_nano_20k) that are single-data-line addressable parts, not analog 3-channel RGB — they need a peripheral model, and the U37 `is_rgb` gate (`name == "rgb_led" and len(pins) == 3`) deliberately excludes them until then. |
| **P6** | User-configurable / external boards directory | A user installs via wheel (custom boards under the package dir are wiped on upgrade), or asks to keep board JSON outside the package | S/M | `get_default_boards_path()` hardcodes `<package>/../../boards` with no override and `discover_boards()` is only ever called with it, so the board selector is closed to the bundled tree (custom boards must live in `boards/custom/` *inside* the package). Add a `FPGA_SIM_BOARDS_PATH` env var and/or a Settings entry (U5) pointing at an extra source root (e.g. `~/.fpga_simulator/boards/`), merged with the bundled sources. The loader already treats each subdirectory as an independent source, so an external root drops in with no schema change. Distinct from **P2** (upstream sync curation) — this is user-supplied boards. Pairs with **U5** / **U18** (same Settings/persistence surface; the VHDL picker already browses arbitrary dirs, so this closes the equivalent gap on the board side). |
| **P7** | VHDL lint/format via **VSG** (VHDL Style Guide) | The embedded-core **generator (Stage 3, see [embedded_core_system_plan.md](plans/embedded_core_system_plan.md)) starts emitting VHDL** — at which point a canonical formatter pays off (stable generated diffs + consistent hand-written `hdl/` examples). | S | VHDL is the only language here with no linter/formatter; the others run as `uv run <tool>` *local* pre-commit hooks pinned by `uv.lock` and mirrored in CI (see **D10 ✅**). VSG (`uv`-installable) slots into that exact pattern: add to the `dev` group, a `vsg` local hook, and a **check-only** CI step (like `ruff format --check`; `--fix` stays a local convenience). **Hard exclusions — VSG must never touch:** `scripts/embedded_core/cores/**` (vendored verbatim; reformatting breaks byte-identity and the pinned-commit integrity tests in `test_embedded_core.py`), `tests/fixtures/hdl/bad_*` (deliberately broken negative-test fixtures, moved out of `hdl/` by U49), `sim/sim_wrapper_template.vhd` (`{placeholder}` tokens are not valid VHDL), and `scripts/embedded_core/templates/**` (`.vhd.tmpl` files carry `@@TOKEN@@` markers, and `.vhd.frag` fragments are partial design units — VSG cannot parse either, for the same reason as `sim_wrapper_template.vhd`). **Generator nuance:** a generated `mx65_*.vhd` embeds the verbatim mx65, so never `--fix` generated output — author templates to the ruleset's style by hand (VSG never parses them; CI checks hand-written `hdl/` only). *Refinement idea, not a requirement:* a generated file's system blocks (everything after the `-- System blocks (generated)` ruler) are complete, valid design units on their own and could be mechanically style-checked via a temp-file slice — the vendored core above the ruler is what must stay untouched. Land it as its own PR (the one-time reformat of the ~9 `hdl/*.vhd` examples is isolated churn; tune a ruleset that respects the readable teaching style rather than fighting it). **Limit:** style only — not a substitute for `ghdl -a` / `nvc -a` analysis (the real correctness gate) and won't catch logic bugs (e.g. the `walking_counter` switch-rate issue, [#133](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/133)). |
| **P8** | Third core: **RISC-V (NEORV32)** embedded-core example | Appetite for a 32-bit third core to prove the "any core" abstraction beyond 8-bit; best started after #135 (the embedded-core feature) merges. NEORV32 is the natural pick — it's the standout **VHDL** RISC-V core; most compact ones (PicoRV32, VexRiscv) are Verilog, which GHDL/NVC can't analyze. | L | **Feasibility spike done 2026-07-02 — the core is clean; this is a skeleton-generalization arc, not a Z80-style drop-in.** Against a fresh `stnolting/neorv32` clone: the CPU (`rtl/file_list_cpu.f`, 20 files, ~11k lines — CPU only; the full SoC is far larger) **analyzes 100% clean under both GHDL `--std=08` and NVC `--std=2008` with no `-fsynopsys`** (standard IEEE, `std_ulogic`), clearing the core requirement (guide §4.1). The real work is the **8→32-bit jump** the 6502/Z80 never forced: **(1) bus bridge** — NEORV32 exposes *two* 32-bit **handshaked** buses (Harvard `ibus_req_o`/`dbus_req_o` of record `bus_req_t`: `addr(31:0)`, `data(31:0)`, byte-enable `ben(3:0)`, `stb`/`rw`; + `bus_rsp_t` data/ack/err) vs our normalized **8-bit same-cycle combinational** bus, so the adapter becomes real logic (arbitrate or keep Harvard, generate `ack`, honor `ben`), not a trivial `block`; **(2) data width** — parameterize the ROM/RAM/IO skeleton to 32-bit (word-addressed IO) or bridge byte lanes (`cpu_din`/`cpu_dout` are 8-bit today); **(3) named library** — the core uses `library neorv32; use neorv32.…` (analyze with `--work=neorv32`), so the single-file/`work` model needs a mechanical `neorv32.`→`work.` rewrite across the files (a broader T80-style patch) or multi-library support; **(4)** `std_ulogic`/records at the boundary (minor); **(5)** boot is easy — a `BOOT_ADDR` generic, no fixed reset vector. **Firmware toolchain:** none installed, but Fedora packages it — `binutils-riscv32-linux-gnu` (`as`/`ld`/`objcopy` → an assembly-source→`.bin` flow mirroring ca65/z80asm) and `gcc-riscv32-linux-gnu` (adds C); one `dnf install` when the arc starts (rv32 target = the riscv32 packages; riscv64 works via `-march=rv32i` multilib). They are `-linux-gnu` (not bare-metal `-elf`), but a **freestanding** build (`-ffreestanding -nostdlib -nostartfiles` + our own linker script) is fine for minimal firmware — we don't need NEORV32's own `riscv-none-elf` software framework. (clang also targets riscv32, but `ld.lld` is absent, so binutils is the simpler linker path.) The `qemu-*`/`edk2-*` RISC-V packages aren't relevant (we simulate the RTL in GHDL/NVC). Dev-time only — the checked-in `.bin` stays the source of truth, not a CI dep. **Vendoring:** CPU-only, configure unused features off via generics (FPU/PMP/crypto/debug/`C`) to shrink the ~11k lines inlined per design. Start with the data-width decision + a minimal `neorv32_cpu` + bridge spike before any firmware. **Sequencing (2026-07-02):** build the bus bridge as **"normalized bus v2 first"** — a handshaked, width-parameterized bus (valid/ready + byte enables) — and re-express the mx65/T80 adapters as its degenerate case (ack always `'1'`, width 8) rather than special-casing a second bus beside v1. Script the `neorv32.` → `work.` library rewrite as a re-runnable patch script (a T80-style documented patch, but automated — 20 files is too many to hand-edit reproducibly). **Decision point:** at ~11k inlined lines per design, evaluate whether `sim_bridge`'s single-file rule should gain a relief valve (analyze a design + companion files) before committing to inline-everything for a 32-bit core. **Requires** [`embedded_core_improvement_plan.md`](plans/embedded_core_improvement_plan.md) Phases 0–4 (spec validation + the emitter's fragment seam) to land first. |
| **P9** | Embedded-core walking firmware: `N_LEDS >= 2` clamp | First real report of someone running a CPU design on a 1-LED board, or the next planned firmware reassembly wave | S | The bounce logic in the walking-style firmwares (`mx65_walking_counter_7seg.s`, `mx65_irq_counter_7seg.s`, and all four `t80_*` walking-style `.asm` sources) underflows `POS` when `NUM_LEDS = 1` (no second LED to bounce toward), going dark on a 1-LED board (the 7-seg odometer is unaffected). Documented as a known gap in the guide (Phase 0 of [`embedded_core_improvement_plan.md`](plans/embedded_core_improvement_plan.md)) rather than fixed, because a fix means re-editing and reassembling all six checked-in `.bin`s — churn unjustified without a real report. |
| **P10** | Committed T80 IM 1 (`irq_mode = "simple"`) reference design | A third core lands (completing the interrupt-mode matrix then has real demonstration value), or a user asks for an IM 1 reference | S/M | Z80 IM 1 is generator-supported today — the base `t80.vhd` adapter plus the same emitter branch `mx65_irq_counter_7seg` already exercises — but no committed `systems/*.toml` selects it, so the path is declared but unexercised by any shipped design. A 7th ~150 KB generated design + new firmware would complete the (core × `irq_mode` × `io_transport`) matrix, but Phase 7 of [`embedded_core_improvement_plan.md`](plans/embedded_core_improvement_plan.md) judged the pedagogical return too low to justify the size right now. |
| **P11** ✅ | Traffic-light FSM teaching design | graduated 2026-09-05 → U52 | S/M | A classic labeled-states FSM (red → green → yellow → red) would round out the hand-written teaching examples, but `hdl/stopwatch_7seg.vhd` (Phase 7 of [`embedded_core_improvement_plan.md`](plans/embedded_core_improvement_plan.md)) already demonstrates FSM-ish control plus live user interaction, so adding a second, narrower FSM example was judged example sprawl for now rather than added teaching value. **Graduated 2026-09-05 → U52**, in spirit rather than in letter: the course's own Lab 2b makes a **code-lock FSM** the more relevant labeled-states example, so U52 ships that instead of a traffic light. Retired at U52's closeout. |
| **P12** | Hex-counter firmware variant | Never, by design — unless the guide gains a solutions appendix | S | Deliberately **not** implemented: `docs/embedded_core_system_guide.md` §13 already names "hex vs BCD" as the reader's own first-firmware exercise (the walking counter's BCD ripple is the worked example to adapt). Implementing it here would remove the homework value it is meant to have. |
| **P35** ✅ | Fix the display-name *parsers*, and re-sync | absorbed 2026-10-28 → U56 (Phase 1b, #471) | S/M | `_prettify_class_name` (`scripts/amaranth_parser.py`) and its copy in `scripts/litex_parser.py` build a display name by splitting an upstream class name on case and digit boundaries: `DE1SoC` → "DE1 So C", and a trailing underscore becomes a dangling hyphen (`ULX3S_45F_` → "ULX3 S-45 F-"). **U49 ✅ repaired the symptom at load time** (`board_loader._DISPLAY_NAME_OVERRIDES`, 20 entries, guarded by `tests/test_board_display_names.py`) because fixing the parsers forces a re-sync of every generated board that the CI drift job (`scripts/check_board_drift.py`) must then agree with byte for byte — real risk three weeks before a semester, for a cosmetic defect. Nothing is broken while this waits: the override table is authoritative and its guard fires on any *new* mangling, so the cost of deferring is a growing table, not a growing defect. **When it is done:** the parsers gain the same corrections, every source re-syncs **in place at its recorded `source_commit`**, and each override that the parser now emits on its own is deleted — `test_every_override_actually_changes_the_name` names them, so the cleanup is mechanical. Note the two names that only *look* mangled (`Genesys ZU-3EG-D` / `-5EV-D`, Digilent's own file naming): the parser must keep them, and the guard registers them as vendor spellings. **Trigger fired 2026-10-28** (a re-sync is now needed for other reasons): absorbed into **U56** Phase 1b (plan approved 2026-10-31, → v0.24.0), after U56 Phase 1a freezes board file names so the parser fix renames no file ([plan](plans/u56_upstream_board_sync_plan.md)). **Shipped 2026-11-01 in U56 Phase 1b (#471):** both parsers stop mangling names (14 boards re-synced, `name` fields only, no file renamed); nine overrides deleted, eleven vendor-styling entries remain. |
| **P13** ✅ | Waveform capture is unbounded in size — weigh the consequences | fired 2026-09-07 | S/M | Native waveform capture (**U10 / U28 / U29**, now shipped) writes for the **entire** simulated run with **no size bound**. Concrete: ~1–2 s smoke runs produced **42–119 MB** VCDs; FST is ~10–20× leaner (2–5 MB) but still unbounded, and a mid-write `/tmp` `EDQUOT` **truncated** one dump (GTKWave then reads the torn VCD as "times range zero"). **Consequences to weigh:** filling `~/.fpga_simulator/waveforms/` / the disk / a tmpfs quota; torn dumps on `ENOSPC`; sluggish viewer loads; and that successive runs **accumulate** timestamped dumps with no retention/cleanup. **Candidate resolutions (open — decide at schedule time, not prescriptive):** a **size cap** (stop at *N* MB, keep + flag the partial); a **pre-/post-run "capture is ~N MB" heads-up** (Settings hint or an end-of-run line); nudging **FST as the leaner default**; a **retention sweep** of the waveforms dir; documenting the existing `FPGA_SIM_WAVEFORM_DIR` escape hatch; or something else we choose then. **Not a U29 bug** — capture works as designed; this is about the ergonomics/safety of the unbounded default. (The `/tmp` tmpfs per-user quota that triggered the truncation is a separate environmental footgun.) **Scheduled 2026-09-05 → the classroom arc's documentation PR** (decision D-14): **FST becomes the first non-off choice** when capture is enabled, an end-of-run line reports the dump's size, and the docs state sizes per simulated millisecond and where the files go. The retention sweep rides along only if that day has room. **Shipped 2026-09-07** (PR 12): the Settings cycle is now off → FST → VCD, and `_announce_waveform` prints the dump's size beside its path, with one extra line under VCD naming what the format costs and where to change it. The numbers are now measured rather than recalled — a 10 s run of `blinky.vhd` wrote **9 MB of FST against 190 MB of VCD** (21x file-to-file, 29x per simulated millisecond, the gap being that writing VCD is itself slow enough to cost the run simulated time) — and they are stated in `docs/troubleshooting.md` with the command that reproduces them. **The retention sweep was not taken:** nothing deletes a dump, deliberately, because a per-run size line puts the decision in front of the one person who knows whether the file still matters. Re-card it if dumps actually pile up. |
| **P14** ✅ | GHDL-VCD + Memories=On is a silent dead-end — steer users to FST | fired 2026-09-07 | XS/S | U30's Memories toggle drives NVC `--dump-arrays` but is a **no-op under GHDL**: GHDL's VCD *writer* omits memories (its FST/GHW writers include them by default, no flag), so **GHDL + VCD + Memories=On silently yields nothing**, with no indication why. Correct-by-design, but a confusing combination. **Candidate resolutions (open):** a Settings hint when GHDL+VCD+Memories is selected ("memories need FST under GHDL"); auto-suggesting/switching to FST; or a one-line end-of-run note. Cosmetic/ergonomic only — the format matrix is documented (embedded-core guide §15, CHANGELOG, `WaveConfig` docstring). Sibling of **P13** (both waveform-capture ergonomics). **Scheduled 2026-09-05 → the same PR as P13:** a `docs/troubleshooting.md` entry, and the FST-first default that stops the combination arising by accident in the first place. **Shipped 2026-09-07** (PR 12), both halves. Reordering the cycle to off → FST → VCD is the structural fix: the dead-end combination is no longer on the path of anyone who clicks once. The entry (*"I enabled Memories and my arrays are still not there"*) is indexed by the symptom rather than by the cause, since a reader who knew the cause would not need it, and the end-of-run VCD line names memories as a second reason to switch — so the steer appears whether or not the toggle was ever touched. |
| **P15** | Global cross-board convention *ambiguity* detection | A future board introduces a name+width-identical, polarity-*different* collision (today's `test_native_convention.py` invariant would fail loudly first), or a user reports a board-native file matching the "wrong" board | S/M | U21 ✅ resolves the wrong-board case safely by construction: a native file either near-misses on a differing port name or matches an electrically identical board (the only cross-board full match in the current data is DE23-Lite ↔ DE25-Standard, same polarity). What's **not** built is *global* ambiguity detection — "does this file also match another board *better* than the selected one?" Not needed for the current fleet (proven by the data-invariant regression test, which fails loudly if a name+width-identical, polarity-different pair ever appears), so it's deferred rather than speculatively built. **If triggered:** sweep the fleet's canonical conventions at match time and surface a "this also matches board X" note, or gate on a distinct discriminator (e.g. a unique clock name). See U21's plan §"Cross-board safety". **2026-10-28:** **U56** (approved 2026-10-31) keeps cross-source twins as separate boards and deliberately does not copy one entry's canonical conventions onto another, so a Terasic-native design matches the Amaranth DE10-Lite but near-misses on the new LiteX "Terasic De10lite"; this card's "also matches board X" note is the proposed remedy (U56 §14). |
| **P16** | Surfer waveform signal *preselection* (`-c`/`--command-file`) | A user asks for an auto-preselected signal list in Surfer (not just GTKWave), or Surfer's command-file API stabilizes | S | U21 B3 ✅ made the auto-`.gtkw` save file preselect a board-native run's *own* `sim_wrapper.uut.<native>` signals (was contract names) — but `.gtkw` is **GTKWave-only**. Surfer (installed; opened via `$FPGA_SIM_WAVEFORM_VIEWER=surfer {dump}`) already shows the full tree with both the native and contract names present, so there's no wrong-default — just no auto-*preselect*. A symmetric Surfer preselection via its `-c`/`--command-file` is **orthogonal to U21** (it would help generic mode too), and Surfer's `--help` flags that API as "not permanent," so it's parked rather than built. Pairs with **U29 ✅** (the configurable-viewer template that already launches Surfer). |
| **P17** | Board-native "frozen-divider" warning heuristic | A user reports a board-native design that renders as static LEDs/digits because it divides the full clock down, or board-native authoring becomes common enough to warrant a lint | S | Board-native designs (U21 ✅) carry **no `COUNTER_BITS` override** — that generic is generic-contract-only — so a design that derives its visible rate from the top bits of a real 50 MHz divider looks **frozen** at the simulator's sub-real-time throughput (a real board would tick it fast). U21 handled this **by documentation**: the `hdl/native/*.vhd` examples tap *mid* counter bits, and CLAUDE.md's board-native section calls out the gotcha. A **literal-constant warning heuristic** — detect a large fixed divider threshold / top-bit tap in a native design and warn "this may look static at sim speed; tap lower bits or reduce the divider" — was parked here (U21 decision 6) rather than built, since it's advisory and easy to get wrong (false positives on legitimate slow signals). **Graduated 2026-09-05 → U48 — and the parked reservation was right.** U48 does not lint the source at all: it observes at *runtime* that no output bit has changed for T wall-seconds **while simulated time is advancing**, then answers with arithmetic measured on that machine plus an opt-in generic override. No heuristic, no false positives, and it covers pin-map (**U53**) and generic-contract designs too, not just board-native ones. Retired at U48's closeout. |
| **P18** | `add_port_convention.py` — one-command authoritative-convention authoring | A user (or maintainer) finds an authoritative source for a specific board's port names and wants it usable board-native without hand-editing JSON | S | Today, adding a *vendor-canonical* convention for one board means either the registry + `waves.toml` + `overlay.toml` path (rigorous, cited, but needs a machine-parseable constraint file) or a hand-edited `port_conventions.<vendor>` block in the board JSON (preserved by the A1 guard, but hand-written JSON). Neither is a *single* command. A small helper — `add_port_convention.py --board X --key terasic --clk CLOCK_50 --leds LEDR:10 --buttons KEY:4:active_low --seg HEX:6:active_low --cite <URL>` — would emit a schema-valid `naming: "canonical"` block with a `source` citation and merge it into the board JSON's `port_conventions` the way `sync_port_conventions.write_results` does (coexisting with any U32 framework-derived block, winning via `_convention_precedence`). Raised during U32 (2026-07-14) when weighing how a future authoritative source gets incorporated as ground truth; the data model already supports it, so this is pure authoring ergonomics. |
| **P19** | `analyze_metrics.py` rework for split-process metrics | Someone analyzes the per-frame metrics CSV again and finds the draw/idle columns zeroed | S | Single-window (**U34 ✅**) split the sim loop (headless child) from rendering (host). The `FPGA_SIM_METRICS` CSV is still written child-side with real `timer_us` / `sim_step_ns` / `clk_period_ns` / `speed_factor`, but `draw_us` / `tick_us` are now **`0.0`** there (rendering moved to the host, which does not write the CSV). `scripts/analyze_metrics.py` therefore reports zero draw/idle for single-window runs. Rework it to read the host-side draw/idle (from the session log / `SimulationScreen.run_stats`) or merge the two sources. Parked at U34 closeout — no active metrics-analysis consumer today. |
| **P20** | Modernize `sim/capture_frames.py` (offline GIF capture) | The offline GIF/demo-capture path needs updating, or it drifts far enough from the single-window model to confuse | XS/S | `sim/capture_frames.py` + `scripts/capture_demo.py` legitimately keep the **pygame-in-the-cocotb-child** pattern (headless offline GIF capture, invoked outside the launcher), so **U34 ✅** left them untouched. They now diverge from the production single-window path (which renders in the host). Optionally refactor them to drive the sim over `sim_link` and render via `SimulationScreen` for a single rendering path, or leave them as the standalone capture tool they are. Cosmetic / DRY only — they work as-is. **Scheduled 2026-08-05: retired by Docs & Assets round 2 PR 3 under decision A2** (the capture path moves onto `sim_link` + `SimulationScreen` — one renderer). |
| **P21** | GUI "Browse…" to register a simulator (reuse the VHDL picker) | A user wants to add an off-PATH simulator from the UI rather than `--add-sim` / hand-editing the session | S | U35 ✅ registers undiscoverable installs via `fpga-sim --add-sim <path>`, the `extra_simulators` session list, and `FPGA_SIM_EXTRA_SIMS` — deliberately **no new text-input widget** (the app has none, which shaped that design). A file-picker "Browse…" button on the preview/settings surface, reusing `ui/vhdl_picker.py` to point at a `ghdl`/`nvc` binary and probe it (`_probe_simulator`), would close the last hand-editing gap. Parked as phase-2 at U35 planning: the CLI/env/file paths cover the need, so a picker is pure ergonomics. |
| **P22** | Replicate real boards' physical component layouts | Appetite for a board-fidelity pass (Rick, someday 2026-07-21), or per-board photos/coordinates become available for the popular boards | L | The U36 ✅ flow-packer lays components out as generic banked rows (balanced, centered, labeled) — readable but not where they sit on the physical board. A physical-layout mode needs per-board coordinates (curated, or extracted from vendor images), a schema field for them, and a renderer path that honors them with the banked flow as fallback. Raised by Rick during the U36 layout review. |
| **P23** | Session-log duty statistics | A user asks for per-run brightness/duty analytics, or the session log gains a consumer that wants them | S | The child measures exact per-channel duty all run (U9 ✅) but `sim_session_log.py` records none of it. Cheap adds: final/mean duty per channel, time-at-full, blink counts. Deferred at U38 closeout — no consumer today. |
| **P24** | Bi-color 2-pin LEDs + charlieplexed LED matrices | A board with a 2-pin bi-color LED (red/green anti-parallel) or a charlieplexed matrix joins the fleet and someone wants it faithful | M | Neither shape fits the U37 channel model: a 2-pin bi-color LED is *one* component whose color depends on drive polarity (red / green / amber via alternation), and a charlieplexed matrix multiplexes N·(N−1) LEDs over N tri-stated pins. The U9 ✅ duty engine already renders the *time-division* half honestly (see the U22 head-start note); what's missing is the component model + tri-state pin awareness. No current board needs either (census 2026-07-19: zero such parts). |
| **P31** | Input record/replay over `sim_link` | Scripted input is needed for capture — [#129](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/129) / Docs & Assets round 2 PR 2 wants it for GIFs — or a user asks to replay a bug's exact input sequence | M | U44 ✅ made the tap point exist: input is now **one coalesced full-state message per frame** carrying a monotonic `seq`, and the child echoes `input_seq` in every `state` payload (`sim_testbench.py`), so a recorder is "log the flushed messages" and a player is "feed them back with the same frame spacing", with the echoed seq as the acknowledgement channel. This is the principled version of the *preset/macro buttons* pattern rejected during U44 planning — same capability, no invented UI, and it has an independent driver. |
| **P32** | Multi-touch board input (`FINGERDOWN` / `FINGERUP`) | A user runs the simulator on a touchscreen | M | The truest analog to fingers on a real board — several simultaneous holds with no keyboard indirection — and U44 ✅ makes it cheap: the hold-source model already accepts arbitrary per-source tokens, so a finger is just `"touch:<id>"` and nothing else changes. Deferred because **it cannot be tested without the hardware**: `SDL_VIDEODRIVER=dummy` synthesizes no touch events, so the headless suite could not cover it. |
| **P33** | Arm-and-fire staging (arm several buttons, commit atomically) | A user hits the transient-combination hazard — a combo where pressing A alone *before* A+B triggers unwanted behavior — and the keyboard chord is not available to them | M | Evaluated and **cut** during U44 planning: latching already yields "several buttons down at once", and frame-coalescing already makes each change atomic, so staging would add a third visual state, a third `visual_signature()` entry, and a *mode* — for a capability that already exists. The residual gap is genuinely narrow: a user who cannot use the keyboard chord (accessibility, one-button input) *and* has a design that misbehaves on the intermediate state. If that user appears, this is also the case where a global sticky **mode** (U44 Decision A2) finally beats a gesture, and it would justify wiring a gear button into the sim screen. |
| **P34** | Three-way renderer convergence — pygame / SVG / offline capture | A fourth renderer appears, or a third drift bug lands in one renderer and not the others | M | `ui/components.py` (pygame), `scripts/generate_board_images.py` (SVG) and `sim/capture_frames.py` (binary LEDs) each re-implement LED / switch / button / 7-segment independently, and they have **already drifted**: [#396](https://github.com/Machai-Kydoimos/fpga-board-sim/pull/396) had to teach the SVG renderer about the LED and segment *levels* the product renderer has drawn since **U9 ✅**, and `capture_frames.py`'s binary `set_led` path is precisely what Docs & Assets round 2 PR 3 exists to fix. Filed 2026-09-05 during the classroom arc's baseline review as the honest home for that duplication — **no trigger yet**: students look at board images, not at renderers, and round-2 PR 3 already removes one of the three by moving capture onto `sim_link` + `SimulationScreen` (**P20**). Converge only what survives that. |
| **P36** | Swap pre-commit for **prek** as the hook runner | A prek release whose wheel's CycloneDX SBOM shows no OSV advisories (0.5.7 bundles 11: rustls 0.23.45, quinn-proto 0.11.16, tokio 1.53.2, crossbeam-epoch 0.9.18) | S | prek is a Rust reimplementation that reads `.pre-commit-config.yaml` unchanged. **Measured on 0.5.7, 2026-10-26:** `validate-config` passes; all 7 hooks pass; a probe recording each hook's arguments shows **identical file selection** to pre-commit for every hook; with no `priority` set the hooks run sequentially, as now; a full run takes ~0.65 s against ~0.9 s. The lock drops from 36 to 28 packages, losing nine that never run here — among them virtualenv and filelock, the source of 18 of that day's 59 Dependabot alerts — and gains one with no dependencies. prek itself has no advisories (OSV, GitHub), its PyPI attestation verifies, and clamscan and VirusTotal flag nothing. **Why it waits:** the 11 RUSTSEC advisories sit in prek's networking code, which our local, `system`-only hooks never reach (strace: no `connect()` at all), but bundled crates are invisible to Dependabot, so each candidate release needs its SBOM checked against OSV. Touch points: the dev dependency, and `CONTRIBUTING.md`'s `pre-commit install` line. |
| **P37** | Python 3.15 — raise the `requires-python` upper bound | cocotb ships `cp315` wheels | S | P4's successor. cocotb 2.1.0's `setup.py` **refuses 3.15 outright** ("only supports a maximum Python version of 3.14"), so the gap is a release, not a wheel build: upstream `250562f13` ("Support Python 3.15", 2026-10-23) raised that ceiling on master, and its cibuildwheel config builds every `cp*`. **Never by building cocotb from source** — students won't, and a typical student's Windows machine has no C++ toolchain. When it fires: pin `cocotb>=` that release (PyPI still says `requires_python >=3.9`, so the pin is what keeps a resolver off 2.1.0), move `requires-python`, `doctor.REQUIRES_PYTHON` and `doctor._PYTHON_MAX_EXCLUSIVE`, add 3.15 to the CI matrix, and re-check every compiled dependency's wheel *tags* (PyYAML 6.0.3 had no `cp315` on 2026-10-26). |
| **P38** | Multiplexed LED arrays as a scan model | A user wants a design to light the ButterStick's or the Supercon badge's LEDs, or a second scanned display joins U22's 7-segment scan | M | Of the resources the sync keeps whole and lists in its ledger as `unsupported_shape` (U56 Phase 5, D-3), four are multiplexed LED arrays. The ButterStick's seven user LEDs share three color lines (LiteX `gsd_butterstick` `user_led_color`, Amaranth `butterstick` `rgb_leds_muxed`), and the Hackaday Supercon 2019 badge drives an LED matrix through anodes and cathodes (LiteX `hackaday_hadbadge` `led` 1, Amaranth `supercon19badge` `led_cathodes`; LiteX's 11 anodes are drawn as 11 LEDs, as the Amaranth twin declares them). Drawn this way, no design can light these LEDs as the hardware does. **U22 ✅** already demultiplexes a scanned 7-segment display combinationally, which is the model to extend. Named in the U56 plan, §14. |
| **P39** | One unresolved LED bit freezes the whole LED word | A report of LEDs that stop updating, or the next change to how the sim child reads its outputs | S | `sim/sim_testbench.py` reads the boundary with `int(dut.led.value)` inside a `try`, and cocotb raises on any bit that is not `0` or `1`; the `except`, written for the metavalues at t=0, keeps the previous word. With LED PWM off, where the display shows those bits, a single `U`, `X` or `Z` bit stops every LED from updating for as long as it lasts, with no message: an LED output the design never assigns, an open-drain `'Z'`, or the `'X'` of two conflicting drivers (**P40**). The 7-segment word is read the same way. Found by reading the code during U56 Phase 6 and not reproduced; what the duty path behind LED PWM does with such a bit was not checked. A fix reads the word bit by bit and shows an unresolved bit as off, or as unknown. |
| **P40** | Warn on a signal with two drivers | A design that simulates here but fails synthesis with a multiple-driver error, or the next contract-check work | S/M | Driving one `std_logic` signal from two processes is legal VHDL, because `std_logic` is a resolved type, so GHDL and NVC simulate it without a word, and where the drivers disagree the signal reads `'X'` (measured in U56 Phase 6 on one net driven twice; on `std_ulogic`, elaboration fails instead). Synthesis refuses it: Quartus stops with Error 10028, Vivado reports DRC MDRV-1, and `ghdl --synth` reports multiple assignments. So a student's design can run here and fail in the lab, and with LED PWM off the `'X'` also freezes the LED display (**P39**). A check could run `ghdl --synth` where the build has it, or look for one signal assigned in two processes. |
| **P41** | Labels built from a name's suffix: "N0", "10" | A label pass on the board view, or a user asks what "N0" means | XS/S | `ComponentInfo.display_name` (`board_loader.py`) puts whatever follows the kind in a component's name in front of its number. LiteX's active-low `user_btn_n` becomes `button__n`, so 59 LiteX boards label their buttons "N0", "N1"…, where `user_btn` gives "BTN0". LEDs named `led_n` read "N0"… on the Tang Nano 20K and Tang Mega 138K Pro, and the ECP5 EVN's and VIP's one button, upstream's `button_1` 0, reads "10". A button's tooltip still names its vector bit (`btn(0)`), and no design is affected. A fix drops the polarity suffix `_n` and keeps a number from running into the index. |

**Also parked (speculative, no trigger):** *LCD / OLED display support* — a stretch goal from the original `prompt_info` vision (alongside 7-seg, which shipped). **Superseded 2026-08-05: scheduled as the U39–U41 peripherals arc (HD44780 character LCD + SSD1306 SPI OLED; plan approved) — see the Tier-4 card.** This line is retired at that arc's closeout.

---

## Critical files modified across the roadmap

- `src/fpga_sim/doctor.py` — U50 ✅ (`--doctor`: the checks, the per-OS fix-its, the report; imports no pygame, so it also runs as `python -m fpga_sim.doctor` when pygame is the thing that is broken)
- `src/fpga_sim/__main__.py` — U2 ✅, U5 ✅ (window-size restore), U21 ✅ (`res.match` → analyze/launch), U16, D6a ✅, D6b ✅ (now a thin driver), D9 ✅, U35 ✅ (`--sim` slugs + `--list-sims` + `--add-sim`), U49 (`--board` / `--vhdl` seed the *interactive* launcher; `--pinmap` / `--generic` reserved), U50 ✅ (`--doctor` — the checks themselves live in `doctor.py`)
- `src/fpga_sim/controller.py` — D6b ✅ (new: `ScreenController` + `SessionState`), U4 ✅ (`example_vhdl_for` wiring), U5 ✅ (save-on-pick/change/quit + speed plumbing), U7 ✅ (`on_simulate` acts on the returned `SimExit`; reload/back/change routing), U21 ✅ (`SessionState.convention` + `ConventionMatch` threading), U35 ✅ (persist simulator engine + path), U49 (seeded start + the retry start-dir, moved here from U18), U48 ✅ (`SessionState.generic_overrides` + the [Generics…] hook the preview calls), U53 (`ContractResult.match` gains `PinMapMatch`)
- `src/fpga_sim/sim_bridge.py` — U4 ✅ (parsed contract checks + `add_error_hints`), U5 ✅ (`speed_factor` → `FPGA_SIM_SPEED`), U7 ✅ (`SimExit` enum + exit-intent sidecar; `launch_simulation()` returns it), U10 ✅, U21 ✅ (convention matcher + native `_render_native_wrapper`; native `.gtkw` preselection), D1, D2 ✅, D5, D7, D9 ✅ (defines `Simulator`), D16 (wrap the run subprocess), U34 ✅ (`SimChild` + `start_simulation` + `finish_waveform`; `launch_simulation` and the exit-intent file removed — `SimExit` now lives in `ui/results.py`), U35 ✅ (simulator discovery/identity + stage-3 runtime-elab probe), **D17 (split into seven flat siblings + a re-export shim — every row below that names this file moves with it)**, U50 ✅ (`-fsynopsys` + hint coverage — both now in `sim_backends.py` / `vhdl_contract.py`), U53 (pin-map matcher + `_render_pinmap_wrapper`), U48 (generic pass-through on all three wrapper kinds)
- `src/fpga_sim/board_loader.py` — U12, D11 ✅, U21 ✅ (B1: `BoardDef.port_conventions` + serialization), U49 (display-name override table + guard test), U53 (`SevenSegDef` gains segment pins), U56 ✅ (`match_boards` / `find_board`: `--board <source>/<file>`; LED `aliases`; the orphan fields; nine name overrides retired)
- `src/fpga_sim/conventions.py`, `wrapper.py`, `pinmap.py` — U56 ✅ (every upstream LED name a native bank, per-bit channel maps wired bit by bit, one LED under two names refused; one port per pin in a constraint file)
- `scripts/` — U56 ✅: new `upstream_reader.py` (reads upstream board files, never executes them), `sync_identity.py` (identity, the ledger, orphans, versions) and `gen_board_design_matrix.py` (the design × board impact matrix); the three parsers and `framework_conventions.py` reworked
- `src/fpga_sim/session_config.py` — U5 ✅ (merge-on-write; new `update_session` / `push_recent`), U18, D9 ✅, D14 ✅, D16 (sandbox toggle), U35 ✅ (`extra_simulators` + `simulator_path`), U46 (persisted display-skin toggle)
- `src/fpga_sim/ui/constants.py` — D15 ✅ (base neutrals), U17 (and the `get_font` / `render_text` LRU caches)
- `src/fpga_sim/ui/theme.py` — D15 ✅ (new: `Theme` dataclass + `THEME`), U2 ✅ (`spinner_arc` / `spinner_track` roles), U5 ✅ (`THEME_NAMES` / `THEME_LABELS` + settings button styles), U6 ✅ (`dark` / `high-contrast` instances + `set_theme` / `current_theme_name`), U27 (dynamic registry + JSON loader), U46 (glass / socket / glow roles)
- `src/fpga_sim/ui/components.py` — U3 ✅, U9/U36–U38 ✅ (`LED.level` brightness, colored banks, `RGBLED` puck, debug duty bars), D3 ✅, D15, U46 (a Nixie sibling renderer beside `SevenSeg`), U56 ✅ (the chip label's fit; an LED's number in place of a label that would overprint)
- `src/fpga_sim/ui/board_display.py` — U1 ✅, U3 ✅, U5 ✅ (gear trigger), U11, U16, D3 ✅, D4 ✅, D6a ✅ (`run()` returns `ScreenResult`), D9 ✅ (simulator round-trips through `FPGABoard`), D15, U35 ✅ (`[SIM:…]` cycles labeled backend variants), U46 (digit geometry for the taller tube), U48 ✅ (`output_signature()`, the output-only companion to `visual_signature()`), U50 ✅ (the Synopsys note slot), U53 (the pin-map badge), U56 ✅ (the orphan note; per-bank compact LED labels)
- `src/fpga_sim/ui/board_selector.py` — U0, U1 ✅, U8, U12, U13 ✅, D15, U49 (`"name"` sort branch, vendor in the filter, `hovered = 0`; scroll helpers extracted), U56 ✅ (the "orphaned upstream" tag)
- `src/fpga_sim/ui/sim_panel.py` — U5 ✅ (`speed_factor` ctor param; public `SPEED_DEFAULT`), U21 ✅ (native-convention INFO note), U34 ✅ (`set_remote` remote stats feed; child `sim_pct` G zone), U14, U15, U19, D4 ✅, D15 — U48's advisory did **not** land here: it lives in `simulation_screen.py` over `stall.py`, and reads the panel only for `current_clock_hz` / `speed_factor`
- `src/fpga_sim/ui/vhdl_picker.py` — U1 ✅, U13 ✅, U18, D15, U49 (`bad_*` fixtures gone, preselection, retry start-dir, `DROPFILE`, help button), U51 (what a folder pick reports)
- `src/fpga_sim/ui/error_dialog.py` — U4 ✅ (`example_path` → [View Example]), D4 ✅, D6a ✅ (`run()` returns `DialogResult`), D15, U50 ✅ (indentation-preserving wrap: GHDL's caret keeps its column, and follows the segment it marks when the line wraps; [Copy] / `C`)
- New: `src/fpga_sim/ui/theme.py` (D15 ✅), `src/fpga_sim/ui/help_dialog.py` (U1 ✅), `src/fpga_sim/ui/spinner.py` (U2 ✅), `ui/settings_dialog.py` (U5 ✅), `ui/sim_toolbar.py` (U7 ✅), `ui/tooltip.py` (U3 ✅), `ui/widgets/button.py` (D4 ✅), `src/fpga_sim/ui/results.py` (D6a ✅, U34 ✅ — `SimExit` relocated here), `src/fpga_sim/controller.py` (D6b ✅), `src/fpga_sim/sandbox.py` (D16), `src/fpga_sim/ui/nixie.py` (U46), **`src/fpga_sim/paths.py` + `sim_backends.py` / `sim_discovery.py` / `vhdl_contract.py` / `conventions.py` / `wrapper.py` / `waveform.py` / `sim_runner.py` (D17)**, `src/fpga_sim/pinmap.py` + `src/fpga_sim/constraints/` (U53 — the latter relocated from `scripts/port_convention_parsers/`), `src/fpga_sim/generics.py` + `src/fpga_sim/stall.py` + `ui/generics_dialog.py` (U48 ✅), `src/fpga_sim/ui/_scroll.py` (U49), `docs/first_design.md` + `docs/troubleshooting.md` + `docs/plans/` (the classroom arc's docs), `scripts/capture_demo.py` / `scripts/capture_selector.py` / `scripts/capture_common.py` + `sim/capture_frames.py` (U26), `docs/assets/` (U26 — committed GIFs)
- `README.md` — U26 (hero GIF + screenshot embed)
- `sim/sim_wrapper_template.vhd` — D1 ✅ (absorbed 7seg template)
- `sim/sim_testbench.py` — U34 ✅ **replaced it with the headless bridge** (no pygame; streams state over `sim_link`; the pre-U34 pygame-testbench notes U5/U7/U21 ✅ are history — those UI surfaces now live in `ui/simulation_screen.py`), U9 ✅ (child-side duty sampling + the U38 pause-instant sample); U22 ✅ needed no testbench change (the native wrapper adapts scan below the boundary)
- `src/fpga_sim/ui/simulation_screen.py` — U34 ✅ (new: in-launcher `SimulationScreen` + `RunStats`), U23 (dirty-flag draw loop), U9/U37 ✅ (streamed brightness, channel-domain routing, pause-follow), U14 (`P` pause key), U48 ✅ (stall detection in the live run loop; the offer, its panel, and the `interactive=False` suppression that keeps it out of `--benchmark` captures)
- `pyproject.toml` — D8 ✅ (`[tool.mypy]` now just `strict = true`), U26 (`dev` group gains Pillow)
- `.pre-commit-config.yaml`, new `.editorconfig` — D10 ✅
- `CONTRIBUTING.md` — D12

## Existing utilities to reuse

- `ErrorDialog` modal pattern (`ui/error_dialog.py`) -> reuse layout for help / settings / tooltip dialogs.
- `get_font()` LRU cache (`ui/constants.py`) -> already used everywhere; pre-allocation in U17 just primes it.
- `render_text()` LRU cache (`ui/constants.py`) -> every widget label, the FPGA chip's text lines and the
  button key badges go through it, keyed on `(font, text, color)`; ~9-15% of a board draw. Any new
  per-frame text with **constant** content belongs here rather than calling `font.render` directly (a test
  registers the remaining direct calls). **The Surface it returns is shared — blit it, never mutate it.**
- `_generate_wrapper()` (`sim_bridge.py`) -> unified template substitution with conditional 7-seg splicing (D1 ✅).
- `_SimBackend` ABC (`sim_bridge.py`) — D2 ✅ made it an ABC sharing `find()` / `available()` / `lib_dir()` / `sim_bin_lib()` as classmethods; a third backend (U20) overrides only `NAME` + the command builders.
- `session_config.save_session` / `load_session` / `update_session` / `push_recent` (`session_config.py`) -> U5 ✅ extended the schema with merge-on-write; U18 consumes `recent[]`, U6 ✅ writes `theme`, U10/U19 write their keys via `update_session`.
- `sim_metrics.py` / `scripts/analyze_metrics.py` -> consumed by U19; no new infra needed.
- `BoardDef.summary` property (`board_loader.py`) -> update format for U12; extend for U0 filter logic.
- `ui/theme.py` `THEME` object (D15 ✅) — the grouped semantic palette, rethemed in place by U6 ✅'s `set_theme()`; `ui/constants.py` retains the base neutrals (`WHITE`, `GRAY`, …) until U27's phase 0 promotes the component-label/border neutrals into themed roles.
- `scripts/upstream_reader.py` (U56 ✅) -> the only way this project reads upstream Python: parse and
  interpret, never execute (decision D-7; `tests/test_no_upstream_exec.py` enforces it). A sync that
  reads more of upstream (peripherals, say) teaches the reader the constructs it needs.
- `scripts/gen_board_design_matrix.py` (U56 ✅) -> regenerate it whenever board data or matching
  changes; the diff of `tests/fixtures/board_design_matrix.json` is that change's impact evidence.

---

## Verification

Per-item verification is described in each entry's "Done when" criterion above. Cross-cutting checks for any merge:

1. **Tests** — `uv run pytest` (2350 tests across 83 files as of 2026-08-31, including UI scaling, board selector filtering, board loader, both backends, 7-seg, embedded-core generator + designs, help overlay, theme value-preservation, screen-result enums, ScreenController transitions, settings dialog + session persistence, in-sim toolbar + exit-intent round-trip, UIComponent base contract, component hover tooltips). All sprints must keep this green.
2. **Lint / type** — `uv run ruff check .` and `uv run mypy .` (`strict = true` since D8 ✅).
3. **Manual smoke** — `uv run fpga-sim` end-to-end on a known board (e.g. Arty A7-35) with `hdl/blinky.vhd`; for 7-seg work use `counter_7seg.vhd` on DE10-Lite.
4. **Benchmark regression** — `uv run fpga-sim --benchmark 10` before/after performance-touching merges (U9 / U23); add `--no-ui` to isolate the simulator from UI changes. Baseline (single-window, v0.15.0): ~62 fps host; GHDL/Arty/blinky 0.0038–0.0041x (`--no-ui` ~0.0040–0.0043x); NVC/Arty/blinky 0.024–0.027x; GHDL/DE10-Lite/counter_7seg ≈0.0061x (from `memory/project_sim_performance.md`).
5. **Headless CI** — every PR runs the existing Linux + Windows x GHDL + NVC x Py 3.11-3.14 matrix.
6. **Visual checks** — for UI work, screenshot the affected screen on Linux and attach to the PR; no automated visual diff today.

---

## Delivery log

Completed-item detail and the cross-cutting carried-forward notes now live in **[roadmap_delivered.md](roadmap_delivered.md)**. Per-PR detail is also in `CHANGELOG.md` and the linked PRs; forward-relevant gotchas from completed work appear as **⚠ Carried-forward** notes on the open cards they affect (e.g. the Tier-3 note on **U14**).
