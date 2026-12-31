# Changelog

All notable changes to this project will be documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- **pygame-ce 2.5.9** replaces 2.5.8. Its newer text library, SDL_ttf 2.25, smooths the
  edges of letters slightly differently: under half a percent of a screen's pixels change,
  and no text or widget changes size or position. A plain `uv sync` also takes packaging
  26.4 and Pygments 2.21.1, which cocotb brings in through pytest. The other twelve
  packages that move are development tools and what they pull in.

### Security

- **Fifteen published advisories cleared that Dependabot never reported** (1 high, 5
  medium, 9 low), because they are not in GitHub's advisory database: only the projects'
  own pages list them. They leave with rumdl 0.4.2 → 0.4.5, virtualenv 21.14.13 → 21.19.0,
  python-discovery 1.6.4 → 1.9.16 and platformdirs 4.13.5 → 4.16.0. The high one is
  rumdl's (GHSA-295v-wm9h-qg3w): a repository's own settings or symlinks could make
  `rumdl check` delete or overwrite files outside it. This repository does neither, so
  the exposure was running the linter on somebody else's checkout, such as a pull
  request. All four are development tools that a plain `uv sync` does not install.
- **All 30 open Dependabot alerts fixed** (5 medium, 25 low) by moving filelock
  4.2.4 → 4.6.1. filelock is a development dependency that arrives only through
  pre-commit, via virtualenv and python-discovery. Nothing under `src/` or `sim/`
  imports it, every pre-commit hook here is `language: system`, so pre-commit never
  builds an environment that would use it, and a plain `uv sync` has not installed it
  since 0.23.0. Every advisory also needs a second local account that can write to the
  lock's directory. 4.6.1 includes three later filelock fixes (in 4.3.3 and 4.4.2)
  whose advisories came out afterwards, so those will not reopen against this pin.
- **The development tools move to their latest releases with it**, which clears
  advisories that no Dependabot alert reports: PyYAML 6.0.5 fixes CVE-2026-142207
  (only the test suite parses YAML, and only this repository's own workflow files),
  ruff 0.17.7 drops the 22 advisories in the zip and zstd crates that ruff 0.17.3's
  binary shipped, and rumdl 0.4.2 drops five (pulldown-cmark, url and serde_json).

### Fixed

- **The install guide sent Intel Mac users to a download that does not exist.** It told
  them to take the `x86-64` build from the same GHDL release, but GHDL 6 has macOS builds
  for Apple Silicon only. It now points them to GHDL 5.1.1, the last release with an Intel
  build. The full test suite passes with 5.1.1 on Linux; it is untested on an Intel Mac.

### Internal

- **CI tests against GHDL 6.1.0**, up from 6.0.0, on Linux, macOS and Windows, and the
  macOS install instructions move with it. NVC needs no change: CI installs its latest
  release, which is now 1.23.1.

## [0.24.0] - 2026-11-03

### Added

- **156 more boards: 441 in all, up from 285.** LiteX goes from 171 boards to 320,
  Amaranth from 80 to 86 and Digilent from 26 to 27; the eight custom boards are
  unchanged. The next four entries say where the new boards come from. Where an entry
  under Changed or Fixed counts the boards a change reached, it counts the 285 that
  v0.23.0 shipped; the new boards arrive with every change applied. (Roadmap U56.)
- **56 more boards from the existing sources**, which the sync could not read before:
  52 LiteX boards, its iCE40, Microsemi and QuickLogic boards among them, three more
  Amaranth boards, and the Digilent ZedBoard. Three of them share a name with an
  Amaranth board and open by their file, e.g. `--board litex-boards/icebreaker`.
  (Roadmap U56, Phase 1c.)
- **Three more LiteX boards whose I/O arrives through a dock or variant:** the Sipeed
  Tang Primer 20K and 25K and the ZTEX 2.13. (Roadmap U56, Phase 2.)
- **Eleven boards from upstream as it stands today.** The syncs now read each source at
  its current head instead of the commits they were pinned to; for LiteX that is 399
  commits later, October 30 instead of July 20. LiteX adds eight boards, among them the
  Sipeed Tang Mega 60K, the Alinx AX7035 with its 7-segment digit, the Lattice Certus-NX
  Versa and LiteX's own Digilent Eclypse Z7. Amaranth adds the ButterStick, the iCESugar
  Pro and the RFSoC 4x2. Nothing upstream wrote was executed, and a static scan of the
  three heads found nothing that reaches for the environment, a command or the network.
  (Roadmap U56, Phase 4.)
- **Every version LiteX lists is a board of its own: 86 more.**
  A LiteX platform file can describe several versions of a board, chosen by a
  constructor argument, and the sync used to read only the default. It now reads every
  value upstream's own code lists, one argument at a time, and each version gets its
  own file and name: "Digilent Arty (variant a7-100)", "Gsd Orangecrab (revision 0.1)",
  "Sipeed Tang Primer 20k (dock lite)", "Radiona Ulx3s (device LFE5U-85F-6BG381C)".
  13 have other LEDs, switches, buttons or clocks than their default; 66 differ in the
  FPGA part alone, as Amaranth already ships the ULX3S and the OrangeCrab per part; 7
  match their default in everything the simulator models, and differ upstream in I/O
  it does not. A board setting such as an I/O-voltage jumper is not a version. Every
  existing board keeps its file and name. (Roadmap U56, Phase 7, D-4.)
- **A clock upstream never states is marked as assumed.** Five boards define no clock
  frequency upstream (the Genesys 2, the ZedBoard, the NewAE CW305, the QuickFeather and
  the Sipeed SLogic16U3), so the sync falls back to 100 MHz (Digilent) or 12 MHz
  (LiteX). The chip now reads "100 MHz, assumed" instead of presenting the guess as the
  board's, and the benchmark report says so too. The fallback values are unchanged.
  (Roadmap U56, Phase 2, D-6.)
- **A board upstream no longer defines says so.** When a source removes a board, or a
  version of it, or stops listing its LEDs, switches and buttons, the sync keeps the
  board file as a saved copy instead of deleting it. The selector now tags its row
  "orphaned upstream". The preview opens with a note saying why, and when the sync
  noticed. When upstream has a board with the same FPGA, clocks and I/O, the note names
  it as the successor, right under the saved copy's own file, so the two names can be
  compared. `--board` prints the same note, and the session log records
  `board_upstream_status` and `board_successor`. A design still runs on the saved copy;
  nothing is blocked. No board is orphaned yet. (Roadmap U56, Phase 3.)

### Security

- **Board syncs no longer execute upstream code.** The Amaranth and LiteX syncs read
  each upstream board file — Python — by executing it against mock classes, with the
  real `os` and `subprocess` modules in reach: a compromised upstream file would have
  run with your privileges, on your machine or in CI. They now parse each file and
  interpret only the Python board files use (`scripts/upstream_reader.py`), calling
  nothing but the parsers' own mocks and a short list of side-effect-free builtins;
  anything else is refused and the file reported. Every committed board came out
  byte for byte the same, and a static scan of every upstream revision the old
  syncs ran found nothing that reached for the environment, a command or the
  network. A test now forbids `exec`, `eval`, `compile`, `__import__` and
  `importlib` in the sync tooling. (Roadmap U56, Phase 0.)

### Changed

- **Every synced board now records where it came from, and every sync keeps a ledger.**
  A board file's `source` block names its upstream file, its platform class and, for
  LiteX, the constructor's version arguments (`{"variant": "au"}`). That identity keeps
  each board's file name stable across syncs. Each source's `_sync_metadata.json` now
  lists, for every upstream file, the boards it produced or why it produced none, so a
  file the parsers cannot read is recorded, not silently skipped. A board that vanishes
  upstream is kept and marked orphaned instead of lingering unnoticed. When only a
  person can tell why a board vanished, the sync stops instead of guessing. No board's
  contents changed. (Roadmap U56, Phase 1a.)
- **A board follows its upstream file's rename, and three boards changed upstream.**
  Upstream renamed five Efinix dev kits' files; `efinix_trion_t20_bga256_dev_kit`, for
  one, is now `efinix_t20_f256_dev_kit`. When a file is renamed and its board is the
  same, the board keeps its file, so `--board`, saved sessions and recent boards still
  find it. It reads the renamed file from then on and takes upstream's new name, "Efinix
  T20 F256 Dev Kit". Three boards follow upstream's edits: the Sipeed Tang Console has 2
  buttons instead of 3, because upstream now uses the first one (EX_KEY.0) as the reset;
  the Alinx AX7010's buttons 2 and 3 swap pins; and the ModRetro Chromatic's part number
  is now `GW5A-EV25UG256CC1/I0`. (Roadmap U56, Phase 4.)

### Fixed

- **Board data now reads what upstream wrote.** 91 chips print their part number, which
  used to be blank. Ten boards run at the clock upstream defines instead of a guessed
  12 or 100 MHz: on-chip oscillators such as the UPduino's 48 MHz, and the Genesys ZU
  boards' 25 MHz. Mono and RGB LEDs are no longer drawn interleaved; each group reads as
  one bank, and every `led(i)` drives the same LED as before. The XTRX boards' RF-path
  switch controls and QuickFeather's debug port are no longer drawn as user switches.
  (Roadmap U56, Phase 1c.)
- **A chip's label stays inside the chip.** Some of those part numbers are wider than
  the chip, such as `XCZU11EG-FFVF1517-2-I` on `litex-boards/adi_adrv2crr_fmc` and
  `LFE5UM5G-85F-8BG381C` on `litex-boards/radiona_ulx4m_ld_v2`, so a line too wide now
  breaks onto two at a dash, slash or space. The text shrinks only when breaking is not
  enough, and in a window too small for that, it is clipped at the chip's edge. The SVG
  export lays the label out the same way. Boards whose label already fit look exactly
  as before. (Roadmap U56, Phase 1c.)
- **Docks and board variants add their LEDs, switches and buttons.** The LiteX sync
  ignored `add_extension`, so whatever a dock or a variant adds was missing: the Zybo Z7
  gains its 4 buttons and 2 RGB LEDs, and the Tang Console, Mega 138K and Mega 138K Pro
  their dock's buttons. The Zybo Z7 now also takes designs written to Digilent's own port
  names, as the Digilent copy of the board does. (Roadmap U56, Phase 2.)
- **Red Pitaya and Snickerdoodle run at their own clocks.** Both set the clock in their
  constructor, which the sync never read: Red Pitaya now runs at 125 MHz and the
  Snickerdoodle at 100 MHz, instead of an invented 12 MHz. (Roadmap U56, Phase 2.)
- **Each group of LEDs, buttons and switches stays together, and a native design drives
  the LED it names.** The LiteX sync sorted them by number alone, so differently named
  groups interleaved: the Tang Nano 20K drew its first LED, then its WS2812, then the
  other five. Where a design written to LiteX's own port names was split this way, it
  drove the wrong LED: on the Tang Nano 20K, `led_n(1)` lit the WS2812 and the last LED
  never lit. This affected 10 boards, the Tang Mega 138K Pro among them. Each name's
  resources now stay together, in number order, and the Amaranth Nexys 4 DDR's switches
  follow their numbers instead of putting 8 and 9 after 15. On the 18 boards whose order changed, a generic design's
  `led(k)`, `btn(k)` or `sw(k)` can now reach a different LED, button or switch than
  before: it follows the order the board shows. (Roadmap U56, Phase 2.)
- **DIP switches are switches.** LiteX names its DIP switches `user_dip_btn`, so nine
  boards drew them as buttons: the Lattice Versa ECP5's eight DIP switches were its eight
  "buttons", and the CertusPro-NX evaluation board showed 11 buttons where it has 3. They
  are switches now. Three boards whose DIP switches the sync dropped altogether
  (`user_dip`) get them back: the TrellisBoard, ZCU102 and ZCU216. On these boards a
  generic design's `sw(k)` now reaches the DIP switches and its `btn(k)` the real buttons
  only; the Versa ECP5 and the Antmicro SDI-MIPI converter have no real button. A design
  written to LiteX's own names keeps its `user_dip_btn` port, which keeps its width.
  (Roadmap U56, Phase 5, D-2.)
- **A resource with several pins shows each of its LEDs.** Eight boards drew several
  LEDs as one: the Versa ECP5's 14-segment display was a single "LED", and the Trenz
  C10LP RefKit's eight GPIO LEDs one more. Each pin is its own LED now, and the Efinix
  Ti60's two RGB LEDs light in color. Where a bank's labels are wider than the space
  between its LEDs, as the Versa ECP5's "ALNUM_LED0" to "ALNUM_LED14" are, each LED shows
  its number under the bank's own label, and hover still shows the full name. What is
  really a bus or a multiplexed array (the Siglent front panel, the Hackaday badge's LED
  cathodes, the ButterStick's color lines) stays as it was, and the sync's ledger lists
  it. (Roadmap U56, Phase 5, D-3.)
- **One LED per pin.** Upstream lists some LEDs under several names: the OrangeCrab's
  `user_led` 0-2 are its RGB LED's red, green and blue, and Amaranth's iCEBreaker adds
  `led_r` and `led_g` as "semantic aliases" of its two LEDs. The sync drew every name as
  an LED of its own. 20 boards now draw one LED per pin: the OrangeCrab one RGB LED
  instead of three more LEDs beside it, the ZCU216 8 RGB LEDs instead of 8 more LEDs,
  the Black Ice 4 colored LEDs instead of 8. A generic design's `led(k)` follows: on a
  board whose only LED is now an RGB LED, `led(0)` to `led(2)` are its red, green and
  blue. Hovering an LED lists its other names. (Roadmap U56, Phase 6, D-1.)
- **A design written to a board's own port names may use any name upstream gives.**
  Each of an LED's names is a port (`led_r` on the iCEBreaker, `user_ledr_n` on the
  iCE40UP5K EVN), and so is every LED group: the XTRX's `user_led2`, the Versa ECP5's
  `alnum_led` segments, the OCP Timecard's `user_led`. The GMM-7550 and the Hackaday
  badge, which had no such convention, get one. A design that drives one LED under two
  names is refused with a message naming both and the pin they share, the way FPGA
  toolchains refuse a pin driven twice. (Roadmap U56, Phase 6.)
- **A board-native bank's bit k reaches the resource it names.** Banks of separately
  named buttons listed the names alphabetically while the board lists the buttons in
  upstream's order, so on the Basys 3 a design's `user_btnc` answered to the board's
  `user_btnu`. On the ECP5 EVN and VIP, whose DIP switches upstream numbers from 1,
  every switch was one off. Each bank now maps its bits to the board's resources; eight
  boards' banks change. Every bit of every framework bank in this release was checked
  against upstream's own pins: 3,252 bits on the 406 LiteX and Amaranth boards.
  (Roadmap U56, Phase 6.)
- **A constraint file that puts two ports on one pin is refused, naming both and the
  pin.** The later port used to win silently: on an LED or a display segment the
  earlier output went nowhere, and two inputs on one pin both read the same switch. No
  FPGA build places two ports on one pin (Quartus stops with Error 176310), so the
  file would not have built for the board either. (Roadmap U56, Phase 6.)
- **Board names no longer come out of the sync mangled.** The Amaranth parser broke part
  numbers apart ("ULX3 S-12 F-", "AX7325 B", "DE1 So C") and the LiteX one lowered
  upstream's capitals ("Brisbanesilicon"). Both now keep a name as upstream wrote it,
  and nine load-time name corrections that existed only to undo them are gone. No board
  file was renamed. (Roadmap U56, Phase 1b; Icebox P35.)
- **`--board` can open every board.** Fourteen boards could not be opened from the
  command line at all, because an Amaranth board earlier in load order has the same
  name or class name: nine Digilent boards (Nexys 4 DDR, Arty A7, Arty S7, Arty
  Z7-20, Cora Z7, Genesys 2) and five LiteX boards. `--board` now also
  takes a board's file, `<source>/<file>` (`digilent-xdc/nexys_4_ddr`, `.json`
  optional), which names exactly one board. A name still opens the first match, as
  before, but now lists the other matches on the terminal, and the benchmark's
  `Board:` line says which file ran — a smoke test or screenshot of the other
  source's board used to look exactly like the one intended. (Roadmap U56, an early
  item.)

## [0.23.0] - 2026-10-26

### Changed

- **Python 3.11 is now the minimum** (`requires-python = ">=3.11,<3.15"`).
  3.10 reaches end of life on 2026-10-31, and its dependencies left first:
  Pillow 13.0.0 and filelock 4.1.1+ require 3.11 and have no fixed release
  that runs on 3.10, so while the lock had to satisfy 3.10 it could not take
  their security fixes (see Security). A student whose only Python is 3.10
  still just runs `uv sync`: uv reads the bound and fetches a suitable
  interpreter itself, as it already did for a machine whose Python is too new.
  The CI matrix drops its 3.10 leg, the TOML readers lose their `tomli`
  fallback (stdlib `tomllib`), and the `rpds-py` lock fork collapses. The
  upper bound stays at 3.14: cocotb 2.1.0 refuses to build on 3.15, and the
  support upstream merged on 2026-10-23 is not in a release yet.
- **Waveform capture offers FST first, and says how big the dump is** (roadmap
  P13/P14). The Settings row cycled off → VCD → FST, which walked everyone
  through the worse of the two formats: measured on one machine, a ten-second
  run of `blinky.vhd` wrote **9 MB of FST against 190 MB of VCD** — the same
  waveform, 21× the size file-to-file and 29× per simulated millisecond, since
  writing VCD is slow enough to cost the run simulated time — and under GHDL
  the VCD writer omits
  memories entirely, so "off → VCD" plus the **Memories** toggle was a silent
  dead end. The cycle is now off → FST → VCD, and the end-of-run line reports
  the size next to the path, with one extra line under VCD saying what it costs
  and where to change it. Nothing sweeps the directory, so the moment the file
  is written is the only moment anyone can act on its size.
- **`uv sync` now installs three packages instead of about thirty.** uv includes
  the `dev` group by default; `[tool.uv] default-groups = []` turns that off, so
  the one command the README and `docs/install.md` give a student installs
  pygame-ce, cocotb and find_libpython and stops. The tooling they were also
  getting — pytest, ruff, mypy, pre-commit, rumdl, pillow — is not needed to run
  the simulator, and **one of those packages publishes no wheels at all**:
  `actionlint-py` builds from an sdist that downloads a release binary from
  GitHub, so a proxy or a school network turned "install the simulator" into a
  build failure about a workflow linter. Every dependency on the student's path
  is now a wheel on every supported platform.
  - **Contributors add one flag:** `uv sync --group dev`, and again after a pull
    that changes `uv.lock`. `uv run pytest` / `ruff` / `mypy` keep working in
    between, because `uv run` never removes what is already there — but it never
    upgrades the dev tools either, since `dev` is no longer a group it syncs.
    The pre-commit hooks therefore call `uv run --group dev`, which syncs the
    group before each tool runs; without it, one checkout's hooks were still
    linting with ruff 0.16.6 and rumdl 0.2.67 two lock bumps after CI moved on.
    CI already passed `--group dev` in every job.
  - **It also fixes what the install-docs workflow was measuring.** That
    workflow exists to run the documented commands verbatim, and it verified
    with `uv run pytest` — which the docs stopped prescribing when `--doctor`
    arrived. It now ends at `uv run fpga-sim --doctor`, needs no dev group, and
    therefore rehearses the install a reader actually gets.
- **Python 3.14 is supported, and the CI matrix now runs every version in the
  range.** `requires-python` becomes `>=3.10,<3.15` (later in this release the
  floor rose to 3.11 — see the first entry above), and the matrix gains **3.11**
  (a version we advertised and never ran) and **3.14**. The bound is still
  cocotb's — it ships `cp314` wheels as of 2.1.0 and has no `cp315` yet — and it
  stays load-bearing: without it `uv sync` picks the newest interpreter on the
  machine and dies in a setuptools traceback.
- **cocotb 2.0 *and* 2.1 both work** (roadmap P4, closed). 2.1 stopped loading
  the Python bridge implicitly: its GPI reads `GPI_USERS`, a `;`-separated load
  list, and without it every simulation exits with "No GPI_USERS specified".
  `sim_runner` now sets it — **libpython first**, because `simulator.<abi>.so`
  links Python's symbols and cannot resolve them (`undefined symbol:
  PyExc_SystemExit`) unless libpython is already global. cocotb 2.0's GPI does
  not know the variable at all, so one code path serves both and the project
  keeps working across the version boundary rather than pinning across it.
  - `sim/test_blinky.py` stopped wrapping `Clock(...).start()` in
    `cocotb.start_soon`. That was always redundant — cocotb documents the return
    as "an object which can be passed to `cocotb.start_soon` **or ignored**",
    and `start()` already drives the signal — and cocotb 2.1's stubs type
    `start_soon` as taking an `Awaitable[Never]`, which its own `Task[None]`
    does not satisfy. Removing the call is the fix; suppressing the type error
    would have kept the redundancy.
  - **The runtime install grows from 4 packages to 9**: cocotb 2.1 adds
    `pytest>=6` as a *runtime* dependency (2.0.1 needed only `find_libpython`),
    which brings pluggy, iniconfig, pygments and packaging with it. All are
    pure-Python wheels on every platform, so nothing about the install gets
    more fragile — but it does mean the previous entry's "three packages" is
    now nine.
- **Dependency refresh:** pytest-randomly 4.1.0 → 5.0.0, ruff 0.16.5 → 0.16.6,
  rumdl 0.2.62 → 0.2.67, plus transitives. cocotb is deliberately held at 2.0.1:
  2.1.0 changes the GPI loading contract (it requires a new `GPI_USERS`
  environment variable that 2.0.1 does not even have a `cocotb-config` flag to
  produce) and that migration is its own piece of work.
- **The "it looks frozen" advisory now names a faster simulator when one is
  already installed**, and points at the preview's `SIM:` toggle. There is
  deliberately **no [Switch to NVC] button on the panel**: the simulator is
  chosen in exactly one place and it stays that way. A second control would have
  meant something different from the first — switching engines mid-run tears the
  child down and restarts simulated time rather than continuing it, so a button
  reading "go faster" would silently discard the three minutes of counting the
  reader had just spent waiting. "[Stop], then the toggle" keeps one control and
  is honest that a re-run is a re-run.
  - **It gives no ratio.** The ordering (mcode → LLVM-JIT → LLVM → NVC) does not
    vary between machines, so it is safe to state; the *factor* does — NVC is
    ~3.5–6x mcode precisely because it depends on the design — and this panel
    refuses to print a number about somebody's computer that was not measured on
    it. The next run supplies the number.
  - Nothing is said when there is nothing to switch to: one install, or already
    on the fastest. A backend the ordering does not recognize is ignored rather
    than guessed at, so a code generator added later cannot be called slower by
    accident.
- **The README's install step says which simulator to pick, with figures.** The
  relative-speed table lived only in `docs/install.md`, which is read once,
  before any of it means anything — two documents away from the person choosing.
  The ratios are now where the choice is made, linked rather than duplicated.
- **`sim_bridge.py` is now nine modules and a shim** (D17). It was 3,067 lines
  and nine unrelated concerns — 2.5x the next-largest file in the project and
  22% of `src/` — and it is where the two largest pieces of the current work
  would otherwise have landed. It already carried section banners, and those
  banners were the seams: `sim_config` (the domain's types and duty policy) ·
  `sim_backends` (one class per engine) · `sim_discovery` (which installs exist,
  U35) · `vhdl_interface` (parse a toplevel; judge nothing) · `conventions` (the
  board-native matcher) · `vhdl_contract` (the decision, and the message) ·
  `wrapper` (generate `sim_wrapper`, `analyze_vhdl`) · `waveform` (capture and
  open) · `sim_runner` (the child's environment and `SimChild`). No module now
  exceeds 710 lines.
  - **Nothing moved except which file each function sits in.** `sim_bridge`
    remains as a re-export shim whose docstring is the map, so the ~35 modules
    and tests that import from it by name keep working; `__all__` is explicit
    because mypy's strict mode requires it and because the list is the module's
    written contract.
  - **The one thing a re-export cannot forward is a monkeypatched module
    global.** Tests that faked `shutil.which`, `subprocess.run`, `glob.glob`,
    `WAVEFORM_DIR` or `_build_sim_env` through `fpga_sim.sim_bridge` now name the
    module that reads them. The suite said so itself: before they were
    repointed, the discovery tests silently measured this machine's real GHDL
    installs instead of their fakes.
- **The repository root is derived in one place** (`fpga_sim.paths`). Eight
  `Path(__file__).parent.parent.parent` chains across five modules counted
  directories between themselves and the root, so each was correct only at one
  depth and would have broken *silently* in the split above — two of them sat on
  the path a user's VHDL travels. `tests/test_paths.py` walks the AST of every
  module in the package to keep the pattern from coming back.

### Added

- **Inspect mode — a name for every place on screen** (roadmap U55). **F3** labels
  the window: each region gets a short, typable address (`sim.panel.speed.slider`,
  `sim.board.led[5]`, `dlg.settings.duty-bars`) and a corner readout names whatever
  is under the cursor alongside the build, board, design, simulator, theme and window
  size. **F4** copies that line to the clipboard, so a question about the app can say
  *where* as precisely as a question about a document — and
  [`docs/ui_map.md`](docs/ui_map.md), generated by rendering the real screens rather
  than by scanning for what they would do, turns the address back into a file and a
  line. Works on all four launcher screens, in every dialog, on the analysis
  spinner and on the "it looks frozen" advisory, and every list row and help
  section has its own address; the addresses are
  stable across releases, so a report written today still resolves after the code
  moves.

  **Shift+F4** copies a fuller record as JSON, for when something is actually
  wrong rather than merely worth a comment: what the widget was showing (a
  switch's position, a digit's segment bits, and for an LED **both** its
  measured duty and the level displayed — with LED PWM off the renderer is
  handed the raw bit, so an LED driven at 42% displays 100%, and a `display`
  block names the render modes so that gap reads as a setting rather than a
  bug), how the
  design was run (generic / board-native / pin map, plus any generic overrides),
  and the run's own state (simulated time, paused, speed, virtual clock). Two
  formats because the two readers want opposite things — somebody filing a dozen
  review findings wants a line they can paste inline; somebody reporting a
  defect wants everything, machine-readable. It deliberately carries no OS or
  library versions: `--doctor` reports those in more detail, and the record says
  so. **Shift+F3** cycles the overlay's size, remembered across sessions.

  It is a label, not a mode: nothing else changes behavior, and the overlay is
  off at every start and never saved to the session. Measured on
  the worst board in the fleet (DE2-115, 57 widgets): with the overlay **off** the
  median board draw is indistinguishable from `main` (~775 µs, inside the run-to-run
  spread), and **on** it costs **+38 µs/frame — about 0.2 % of a 60 fps budget**.
  `--benchmark` still reports 62.1 fps, and 78 `--screenshots` stills contained zero
  pixels of the overlay. Board LEDs, switches, buttons and digits are deliberately
  never badged — 57 names are less readable than none, and they already show their
  own labels — and a badge that would land on another is dropped rather than stacked.

- **`--screenshots` now writes a `manifest.json` beside the PNGs**
  ([#388](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/388)). Each
  file is already named by *simulated* time, which makes it a waveform marker —
  but a still is an **interval, not a sample**, and the interval was not
  guessable from outside: the U9 engine measures each LED's duty over the window
  between two child state sends, and the host then eases that over ~100 ms for
  persistence of vision. Measured over 72 (frame, LED) samples of `blinky` on an
  Arty, pixel brightness correlates **r = +0.02** with the instantaneous `led`
  bit at the named time and **r = +0.70** with the duty over the preceding
  window. Documenting that was the weak fix; printing the numbers is the real
  one. Per shot the manifest gives `window_ns`, the measured duty per channel,
  and the level actually displayed.
  - **The pair is the point.** On one captured frame LED 5 measured a full 100%
    duty and was drawn at 92%, still easing up, while **LED 6 measured 0% and was
    still lit at 8%**, easing down from the window before. Comparing either
    against the trace at a single nanosecond would have looked like a bug in the
    simulator; against `window_ns` they agree exactly.
  - **A legend says what every array index means** — because a number is
    useless until you know which LED it is. `led` is indexed by boundary
    *channel*, not by component: an **Arty A7-35 has 16 channels for 8 visible
    components**, so `led.duty[7]` is the red of RGB site 1, on pin G3. Each row
    carries the label the board draws, the pin, the cited color, and **which bit
    of the user's own VHDL drives it** — which depends on how the design was
    matched, so `run.mode` (`generic` / `board-native` / `pin map`) is recorded
    too. 7-segment channels get the rule (`8 * digit + segment`, `a`…`g`, `dp`)
    rather than 8N rows, plus the two facts nobody can guess: **digit 0 is the
    rightmost digit as drawn**, and the values are lit-ness at the boundary, not
    the level on the pin.
  - **`active_low` is per channel, and it is the trap worth naming.** On a board
    wired active-low the wrapper inverts, so the manifest can report a duty of
    1.0 while the design's own signal sits at `'0'`. Both are correct — opposite
    sides of an inverter — and a reader without that note would file a bug.
  - **The window is the one number the host could not know.** It lives in the
    child's `DutyTracker`, so it is now sent in the `state` payload. It
    deliberately does **not** advance when a sample measures nothing — the
    previous duties are still what is on screen, and attributing them to a window
    they were never measured over is the confusion being removed.
  - **Both the marker and the window are written in both viewer dialects**,
    because they disagree about units: `time` (`"7292960 ns"`) for GTKWave and
    Surfer's own prompt, and `ticks` for Surfer's `-C`, which parses before the
    waveform loads. The multiplier comes from the dump's **own** `$timescale`
    rather than a constant. Both backends do write `1 fs` today — but they also
    **gzip-wrap their FSTs** (`FST_BL_ZWRAPPER`), so the header block is at
    offset 0 of the *decompressed* stream; a reader trusting the documented
    layout against the raw bytes reads compressed noise. An unreadable dump omits
    the tick dialect rather than printing a wrong number.
  - **Any dump scale converts, not just `1 fs`.** GHDL's `--time-resolution`
    changes what a dump is scaled in, so the tick count is computed from the
    nanoseconds against whatever the dump declares — `1 ns` gives `7292960`,
    `10 ns` gives `729296`. It is emitted **only when the conversion is exact**,
    and a window converts as a pair or not at all: half a window, or a figure
    wrong in its last digits, is worse than saying nothing. (The simulator never
    passes that flag and offers no way to — the point is that the dump is the
    authority, not that the resolution varies in practice.)
  - **With LED PWM off the manifest says so** instead of describing an average
    that never happened: that preference drops the duty integrator from the
    generated wrapper entirely (~4.8x throughput), so `duty` is empty,
    `window_ns` is `null`, `level` is exactly 0.0 or 1.0 with no easing — and in
    that mode a PNG really *is* an instantaneous sample.
  - **[docs/screenshot_manifest.md](docs/screenshot_manifest.md)** is the
    reference: every field, the index rules, worked segment decodes, and `jq` and
    viewer recipes.

- **Twenty board display names now read the way the vendor spells them** (U49,
  closing the card). The sync parsers build a name by splitting an upstream class
  name on case and digit boundaries, which is right for most of the fleet and
  produced `DE1SoCPlatform` → **"DE1 So C"**, `ULX3S_45F_Platform` → **"ULX3 S-45 F-"**
  and fourteen more; the Terasic boards this project's own course fleet is built
  on read **"DE10 Lite"** and **"DE0 CV"**, with a space where Terasic prints a
  hyphen. A curated override table in `board_loader.py` corrects them at load
  time, so they are right in the selector, the session log, and the board copy
  handed to the headless child.
  - **Deliberately not a parser fix.** Correcting `_prettify_class_name` means
    re-syncing every generated board, which the CI board-data drift job then has
    to agree with byte for byte — real risk for a cosmetic defect. Nothing
    regenerates here and no board JSON changes. The parser fix is carded as
    Icebox **P35**, with the cleanup made mechanical: a guard names every
    override the parser has learned to emit on its own.
  - **Renaming cannot cost anyone their board.** `find_board` compares names with
    separators and case stripped, so `--board "DE10 Lite"` still resolves, as do
    the new spelling and the class name; saved sessions store `class_name`. All
    three are asserted rather than reasoned about.
  - `tests/test_board_display_names.py` is the guard: a shape rule over every
    board's final name (no lone capital as a word, no dangling separator) that
    fires on any *new* mangling, plus checks that the table stays honest and
    introduces no lookup ambiguity. **Two names that only look mangled are
    registered as correct** — Digilent ships `Genesys-ZU-3EG-D-Master.xdc`, so
    the trailing `-D` is theirs.

- **`docs/first_design.md` — the walkthrough that did not exist.** Written for a
  student alone with a `.vhd` file they wrote for a real lab board and no lab
  around them: install, `--doctor`, one of ours, then **theirs**, straight out of
  the Quartus or Vivado folder it already lives in. It carries the two things
  nothing else explained in one place — **the two clocks** (why a *correct*
  design can sit there looking dead, with the arithmetic done on real measured
  numbers rather than assumed ones) and **what the simulator wraps around your
  file**, including why `COUNTER_BITS` is not the value your file declares.
  Every command, error message and advisory quoted in it was run to produce the
  text that is printed, rather than written from memory.

- **`docs/troubleshooting.md` — indexed by symptom, not by cause**, because a
  reader who knew the cause would not need it. It mirrors the error-hint catalog
  the app itself ships, so the same wording answers you whether you meet it on
  screen or search for it; and it documents the things the app cannot say for
  you — **running your own testbench by hand** (the GHDL and NVC recipes, and
  the fact that a `severity failure` ending is a testbench *working*, non-zero
  exit and all), where waveforms go and how large they get, and the active-low
  surprises that separate a board-native run from a generic-contract one.

- **Five lab-shaped reference designs, written to be read** (U52). Every design
  in `hdl/` used to contain `rising_edge` — there was no `led <= sw`, no gate,
  no mux, no `case` decoder and no labeled-states FSM — so the ladder went from
  a 62-line blinker straight to a generated soft CPU. These fill the bottom of
  it, all on the generic contract so they run on all 285 boards:
  - **`gates_mux.vhd`** — two switches through AND / OR / XOR / NOT to one LED.
    No clock anywhere, so every output can be predicted by reading a truth
    table. It is the new starting point.
  - **`hex_decoder_7seg.vhd`** — a byte on the switches, in hex on two digits:
    the archetypal `case` decoder, written once as a function and shared by
    both digits.
  - **`code_lock_fsm.vhd`** — a three-press combination lock. Enumerated states
    (so a waveform shows `ONE_OK`, not `"01"`, and an illegal state will not
    compile) and edge-detected buttons, because a held button is `'1'` for
    millions of cycles and testing the level walks the machine straight to
    open — the classic first-FSM bug.
  - **`countdown_7seg.vhd`** — 99 → 00 and round again, in BCD with a borrow.
  - **`running_light.vhd`** — one LED walks the row, **deliberately timed for
    hardware**, see below.

- **Two more board-native references** (U52): **`de10_lite.vhd`**, which carries
  all three Terasic polarities in one file (active-high `LEDR`, active-low `KEY`
  and `HEX`), and **`tang_nano_9k.vhd`**, which declares **no inputs at all**
  beyond its clock and so exercises the U31 tie-off — the smallest complete
  board-native design in the repository. It matches both the amaranth and the
  litex spelling of that board, since both carry the cited `sipeed` convention.

- **The two clocks, taught by two designs that differ in one word.**
  `countdown_7seg.vhd` divides with `COUNTER_BITS`, which is part of the
  contract, so the simulator **overrides it** and the countdown ticks about
  once a second. `running_light.vhd` divides with `DIVIDER_BITS`, which is the
  design's own name, so its hardware-sized default of 24 stands — and at
  simulator speed that is minutes per step. Neither is wrong, and the
  difference is the most common surprise when a working design is brought to a
  simulator. Run the second one unchanged and the "it looks frozen" advisory
  (U48) picks it up by name and prints the value to try, which is the whole
  lesson in one screen.

- **`hdl/blinky_survey.md` is now linked** from the README and
  `docs/writing_designs.md`. Twelve idioms for the same simple task, with a
  blink-rate formula table and what each one teaches — and until now, nothing
  in the repository pointed at it.

- **`fpga-sim --doctor` answers "is this machine ready?"** (U50) — and, for
  whatever is not, prints the command to fix it *on this operating system*. Nine
  rows, no display needed, non-zero exit when something is broken: the Python,
  `uv`, pygame-ce and cocotb versions; every simulator found (label, backend,
  version, path) and which one a run uses when you do not say; how many board
  definitions loaded, from how many sources; whether `~/.fpga_simulator/` is
  writable; whether cocotb's VPI/VHPI plugin and the Python shared library the
  simulator child is handed both exist — and, last, `hdl/blinky.vhd` compiled
  and elaborated on **each** simulator found.
  - **It replaces "run the test suite" as the documented install check** in the
    README and `docs/install.md`. 2,800 tests, most of them about board JSON,
    were never an answer to *why will the window not open* — and they take
    minutes to say something a student cannot act on. The doctor takes under a
    second and every failure comes with a command.
  - **The last row is the one worth having.** A simulator can answer
    `--version` and still be unable to compile anything: a broken GHDL install,
    a PATH that finds the binary but not its libraries, a Windows DLL that is
    not where the child looks. Discovery cannot see that; a real analyze can, so
    every discovered install gets one rather than only the default.
  - **It runs the product's own code**, not a description of it — the same
    discovery the launcher uses, the same environment builder the simulator
    child is launched with, the same contract check and wrapper generation a
    user's file goes through. A health check that re-derives what the product
    does can agree with itself while the product fails.
  - **It survives the environment it diagnoses.** The pygame/pygame-ce pip
    collision it reports is exactly the state in which `import pygame` raises —
    and `fpga-sim` imports pygame before argparse ever sees the flag. So nothing
    in the module imports pygame at module scope, cocotb is read through its
    distribution metadata rather than imported, and
    `python -m fpga_sim.doctor` is a supported entry point.
  - **Every install command it prints is one `docs/install.md` documents** and
    the install-docs workflow runs verbatim on all three operating systems; a
    test asserts the two agree. The report is ASCII, because it is printed to
    Windows consoles where a stray dash is a `UnicodeEncodeError` in place of
    the diagnostic.

- **A compiler error now says what to do about it, for six more failures** (U50).
  The analyzer's own text is still shown unedited — that is the wording a search
  engine and the person next to you both recognize — with a `Hint:` under it:
  - a missing **`use ieee.numeric_std.all;`**, which the existing `std_logic`
    rule was one word away from. `unsigned`, `signed` and the conversion
    functions (`to_unsigned`, `to_integer`, `resize`) all reach it.
  - an **undeclared identifier**, named, with where a signal is declared.
  - a **reserved word used as an identifier**. Neither engine says "reserved
    word": GHDL says only *"an identifier is expected instead of 'units'"*, and
    nothing in a first course explains why `units` — the obvious name for a
    countdown's ones digit, and what the author of the soak corpus reached for
    without thinking — is one. It **suppresses** the syntax hint, whose "check
    the previous line" would be wrong advice here.
  - a **syntax error**, with the observation that it is reported where the text
    stopped making sense, which is usually the line *after* the mistake.
  - an **entity not found in `work`**, with the folder rule that finds it.
  - a **positional port map with too many actuals**, which is the shape two of
    the three course testbenches ship with.
  - Every pattern was captured by running the failure against both GHDL and NVC,
    which word all six differently.

- **A file whose entity declares no ports is reported as a testbench**, rather
  than as a design missing `clk`, `sw`, `btn` and `led`. Pick the design it
  tests: the simulator *is* the stimulus — the board's switches and buttons are
  the inputs, and it drives the clock. The testbench can stay in the folder.

- **[Copy] on the error dialog** (or the `C` key) puts the title, the compiler's
  text and the hints on the clipboard in one piece — the part worth pasting into
  a message is exactly the part you would otherwise have to scroll to reach.

- **The simulator now offers to explain when a design only *looks* frozen** (U48). A design
  that gets its visible rate from the top bits of a clock divider is correct,
  runs, and shows nothing: at the simulator's throughput a 24-bit divider steps
  once every forty-five seconds to three minutes depending on which simulator
  you have, which on screen is indistinguishable from a design that does not
  work. If no LED or digit changes for ten seconds **while simulated time is
  still advancing**, the simulator offers to explain — and the panel, opened
  only if you ask for it, carries the arithmetic: cycles simulated, how much
  board time that was, and, when the design declares a divider generic, how long
  one step takes here against how long it takes on the bench.
  - **It says what to type.** Naming the design's divider generic is what makes
    the advice actionable — "lower it for the simulator" is a diagnosis, not an
    instruction — so the message prints the flag:
    `fpga-sim --generic CNTR_LEN=15`, with the width **computed from the rate it
    just measured** so the suggestion suits the machine in front of the reader
    rather than the author's. A divider already quick enough here is left alone
    and says so; a design with no divider generic is told how to add one.
  - **It never interrupts.** All the detection earns is a small
    `ⓘ Why is nothing happening?` control beside [Pause]; the panel with the
    numbers opens only if the user clicks it. The detection cannot distinguish a
    quietly counting divider from a design that is simply waiting for a button,
    so it is not confident enough to be worth a banner — and the commonest first
    design there is, press-a-button-light-an-LED, must not be talked over while
    it is working. The control is phrased as the student's own question so it
    self-selects: whoever already knows why the board is still ignores it.
  - **Every number is measured during the quiet spell that just happened.**
    Cycles are counted at the clock *actually being simulated* — the user can
    move that preset, and counting at the board's nominal frequency instead
    overstated the headline figure by the whole ratio (50x for a 50 MHz board
    dropped to 1 MHz). Changing the clock restarts the measurement rather than
    mixing two rates. The "here" throughput is the window's own (cycles ÷
    seconds), not the stats panel's moving average, which would carry
    throughput from before the board went quiet. So GHDL-mcode and NVC give
    different figures and both are right; a number that is wrong about the
    user's machine would teach them to ignore the box.
  - **It never fires when simulated time has stopped.** A slow design and a dead
    child look identical on screen, and blaming a student's divider for our
    crash is worse than saying nothing. Both clauses must hold.
  - **It ignores switches and buttons.** Somebody who cannot tell a slow design
    from a dead one will flip switches to find out — which is exactly when the
    timer needs to keep counting. `BoardDisplay.output_signature()` is the
    output-only companion to the redraw gate's `visual_signature()`.
  - **It does not accuse a design that is simply waiting for input.** A design
    that lights an LED while a button is held is *correct* to show nothing when
    nobody is pressing anything — and from outside that is identical to a
    divider quietly counting: still inputs, still outputs, simulated time
    running. Nothing observable separates them, so when the board has controls
    and none has been touched this run, the advisory leads with "try a switch"
    and keeps the divider arithmetic as the alternative. The first version
    asserted "your design may just be slow" and would have said it to a working
    combinational lab.
  - **A single step does not withdraw the offer**, because that step is evidence
    *for* the slow-divider reading rather than against it: a design that toggles
    an LED once every thirty seconds is the case this exists for, and hiding the
    offer at the instant that is confirmed — then restoring it ten seconds later,
    forever — was both wrong and a flicker. It withdraws after fifteen seconds
    (1.5x the threshold) of the board genuinely animating, and an already-open
    panel is never closed by the design at all: only [ Close ] closes it.
  - Opening it **re-measures**, so somebody who watched for a minute before
    asking is told about the minute rather than about the first ten seconds.
  - **`--benchmark` never offers it.** That path drives the same screen with
    nobody at the keyboard, and an offer nobody can accept is not help — it is a
    control painted into every `--screenshots` capture of a design that is
    legitimately static, which is how this project's board stills are made.
  - **It counts time it actually observed.** Every clock accumulates the gap
    between consecutive samples, clamped to one second, so wall time in which
    the run loop was not running at all — the F1 help modal, an error dialog, a
    window drag, an alt-tab freeze — is not mistaken for the board being still.
    Reading the help for thirty seconds used to raise the offer the instant the
    dialog closed. Clamped rather than discarded so a genuinely slow machine,
    whose user most needs to be told the board is not broken, keeps working.
  - **Changing the clock preset or the speed slider restarts the measurement**
    without withdrawing an offer already made: a window straddling either would
    report a rate nobody ran at, but the board is no less still than it was.
  - **A pause contributes no simulated time to the window either.** "Paused"
    does not actually stop simulated time — the child shrinks its step to 1 ns
    rather than halting — so a long pause added milliseconds of simulated time
    to a window that gained no wall-clock time at all, overstating the rate by
    11% for a 60-second pause. Both clocks now accumulate over the same frames,
    which keeps the ratio honest by construction.
  - **A pause freezes it rather than resetting or clearing it.** Paused
    wall-clock time is not evidence of a stall (no simulated time passes
    either), so a pause never raises the offer — and it never withdraws one,
    because pausing to read the numbers carefully is the obvious thing to do
    with a board that will not move. Waiting already done is kept: a board eight
    seconds into a silence when it was paused is two seconds from the offer when
    it resumes.

- **A design can be split across several files** (U51). `analyze_vhdl` ran
  exactly one `-a`, so a design was one file — but the course's Lab 3 ships
  `counter.vhd` as a separate sub-entity, every lab folder holds a
  `testbench.vhd`, and the second course's student projects are nine sources and
  five testbenches apiece. When a design does not compile on its own, the other
  VHDL files in its folder are analyzed into the same library and it is tried
  again.
  - **Dependency order is discovered by retrying, not by parsing.** Each round
    analyzes whatever is left and anything whose dependencies just landed now
    succeeds; the sweep stops when a round adds nothing. Getting the order
    "properly" would mean understanding `use` clauses, component declarations,
    configurations and library aliases — this reaches the same answer with none
    of that, and cannot be wrong about a construct it has never seen.
  - **A neighbor that will not compile is irrelevant, not fatal.** Two of the
    three course testbenches do not build as shipped and sit right beside the
    design they test; refusing to run a student's design because the
    *instructor's* testbench is broken would be indefensible. If the design
    really did need that file, its own analysis fails next and reports its own
    error — which is the message worth reading.
  - Only the picked file is simulated; the rest are compiled so that it can be.
  - **The sweep is lazy, and that is measured rather than tasteful.** An eager
    version — sweep first, always — is free on GHDL's mcode backend and on NVC
    (0.22 s and 0.38 s over `hdl/`, 18 files and 29.7k lines) and *five times*
    the cost on GHDL's AOT LLVM backend, where analyzing a file means compiling
    it: the CI job went from 139 s to 663 s while buying nothing for the
    single-file designs that are the overwhelming majority. A design that
    compiles alone now never reads its folder, and there is a test that says so.
  - The retry hangs off **both** failure paths, because a missing neighbor
    surfaces in two places: a direct `entity work.x` instantiation fails at
    analysis, while a *component* declaration with default binding analyzes
    perfectly well alone and only fails to bind at elaboration.

- **A [Generics…] editor on the preview, and `--generic NAME=VALUE` on the
  command line**, both overriding a generic on your design's top level
  (U48, decision D-9). The dialog lists the top level's generics with the values
  your file declares, checks what you type when you apply it — a `positive` set
  to 0 is refused there, with the reason, rather than becoming a confusing
  analysis error a minute later — and re-analyzes on [Apply]. The preview then
  carries a line naming what is overridden, because an override is otherwise
  invisible: the design on disk still says 24. A design that gets its visible
  rate from the top bits of a clock divider is fine on hardware and looks dead
  here: `CNTR_LEN = 24` at 50 MHz steps three times a second on the bench, and
  once every forty-five seconds to three minutes in simulation depending on
  which simulator you have — which on screen is indistinguishable from a design
  that does not work. Repeatable; values are checked before anything runs, and a
  name
  the design does not declare is reported together with the names it does.
  - **Never automatic.** Your file's own defaults run unless you ask for
    something else — silently rewriting somebody's constant would make the
    simulator disagree with their hardware without saying so, and agreeing with
    the hardware is the whole point.
  - Editable kinds are whole numbers, `boolean`, and single-bit literals.
    Anything else is *listed* but not editable rather than hidden: "you cannot
    change this here" is information, and a blank space is not. The board-sized
    generics (`NUM_LEDS` and friends) stay the board's.
  - **`COUNTER_BITS` is overridable, and that dispels a mystery**: the simulator
    already lowers it (to 17, not your file's 24) so a contract design blinks
    visibly, and until now it did that silently.
  - Works on all three wrapper kinds — generic-contract, board-native (U21) and
    pin-map (U53). The value is written into the generated wrapper as a literal
    rather than passed as `-g` at run time, which means it behaves identically on
    GHDL and NVC, a changed override re-analyzes for free (`wrapper_is_stale`
    compares the rendered wrapper), and a bad value fails at *analysis*, while
    you are still looking at the thing you typed.
  - The `--pinmap` and `--generic` flags both stop saying "reserved: not yet
    consumed" in `--help`.

- **A design can now run through its own constraint file** (U53) — the pin map.
  Board-native mode recognizes a design by its port *names*, which covers
  designs written to a vendor's published naming and nothing else. Real course
  work names ports whatever the assignment says and lets the project's `.qsf` or
  `.xdc` bind them to pins, so the simulator now maps by **the pin**: the
  design's ports are looked up in the constraint file to get pins, and the pins
  in the board to get resources. The design's own names stop mattering.
  - Found automatically beside the picked file, or named with `--pinmap PATH`.
    When one is present it is tried **before** the convention matcher and the
    generic contract, because it is the only one of the three carrying the
    user's own statement of intent.
  - **Polarity comes from the board.** A design bound to an active-low button
    gets the inversion whether or not it knows the board is active-low, and the
    display is inverted per segment the same way.
  - **An input the constraint file never binds is tied off with a note**, not
    rejected — real lab top levels declare ports their own `.qsf` does not
    assign, and Quartus places those pins automatically.
  - **A design may drive part of a display**; the digits it does not reach are
    explicitly dark. A scanned display is demultiplexed per digit, unlatched, so
    Full duty measures the honest 1/N brightness.
  - The preview badge and the session log say `pin map: <file>` rather than
    `generic`, and the wrapper names the constraint file it was built from.
  - **One folder is one project.** The design, whatever it instantiates, and one
    constraint file go in a single directory, and the simulator reads that
    directory and nothing else. It deliberately does not learn Quartus's or
    Vivado's project layout: Vivado's is user-configurable and
    version-dependent, so a tool that chased it would be right today and wrong
    after the next release — and wrong here means a design silently wired to the
    wrong pins. Documented in `writing_designs.md` and `user_guide.md`.
  - **A design still inside a tool's project tree is told where its constraint
    file is**, rather than failing quietly. Vivado keeps sources in
    `x.srcs/sources_1/new` and constraints in `constrs_1/new`, and silence there
    reads as "this tool cannot do pin maps" when the truth is one copy away. The
    search is anchored on the enclosing *project root*, so it can never reach
    into the lab next door, and what it finds is used **for the message only** —
    a file the user did not put beside the design is a guess about their intent,
    and a wrong pin map is worse than no pin map.
  - The eight constraint-file parsers move from `scripts/` into the package as
    `fpga_sim.constraints`; they were importable only through a `sys.path`
    insert in the test suite.

- **Board data now carries the pins the pin map needs** (U53, groundwork).
  - **Clock pins survive loading.** The board JSON has carried
    `{"name": "clk50", "hz": 50e6, "pin": "AF14"}` objects for 196 of the 274
    boards, and `BoardDef` narrowed them to bare Hz on the way in *and wrote
    floats back out* — so the pin was dropped at load and would have been
    erased by any round-trip. `BoardDef.clock_defs` keeps the whole object;
    `clocks` stays the Hz-only view its two consumers want.
  - **7-segment displays can carry their pins**: `segment_pins` (one row per
    digit when directly driven, one shared row when scanned), `dp_pins` and
    `digit_enable_pins`, all optional. The presence of `digit_enable_pins` is
    what distinguishes a scanned display from a one-digit board.
  - The Digilent XDC parser now retains what it already saw, so **Basys 3,
    Nexys 4, Nexys 4 DDR and both Nexys A7s** gained their pins from a re-sync
    at the recorded `source_commit` (the board-data drift check was proven a
    byte-identical no-op first, and is green after). **DE10-Standard** — the
    hand-authored board the course targets — was written from the rank-1 cited
    QSF already in the registry, and its digits 0–3 were corroborated
    pin-for-pin by an unrelated Quartus project that binds the same physical
    pins through a differently-named port.
  - **DE2-115 and VEEK-MT2** gained their eight digits from the same cited QSF,
    one source for both boards: the VEEK-MT2 *is* a DE2-115 with a multimedia
    kit attached — same EP4CE115F29C7, same `Y2` clock, and the LED, switch and
    button pins in the two board files agree pin-for-pin, which was checked
    against the source before the display rows were taken from it. Both are now
    pin-map targets.

- **The board selector finds boards** (U49). Three defects in the screen every
  session starts on:
  - **"Name" now sorts by name.** `_filtered()` had branches for vendor, LEDs,
    switches, buttons, 7-seg and total — but none for `name`, so the *default*
    sort silently returned discovery order (source directory, then filename)
    while the header said otherwise.
  - **The filter searches the manufacturer.** It matched only the name and class
    name, so typing `terasic` returned **zero** boards. Vendor is now matched
    too — it is printed on every row — and so is the board's **canonical
    port-convention slug**, which is the only place the board data records who
    *made* the board: `vendor` is the *silicon* vendor, so every Terasic board
    says "Intel". `terasic` now finds 17 boards and `digilent` 49.
    Framework-derived slugs (`litex`, `amaranth`) are deliberately excluded —
    they name a toolchain, and matching them would return a third of the fleet.
  - **Enter works on the first frame.** The cursor started at `-1` and Enter
    requires `0 <= hovered`, so on a fresh profile Enter did nothing — and
    typing a filter reset it to `-1` again, disarming Enter at exactly the
    moment someone has narrowed the list to the board they want. The cursor now
    rests on the first row whenever the list is non-empty.
  - Ride-along: the two list screens' `_page_rows` / `_ensure_visible` /
    `_move_cursor` were byte-identical copies (`_move_cursor` differed only in
    where it asked for the row count). They are now one `RowCursorMixin` in
    `ui/_scroll.py` with a single `_row_count()` hook, and a test asserts
    neither screen re-defines them.

- **The first run stops being an obstacle course** (U49).
  - **The seven deliberately-broken fixtures are out of `hdl/`.** They are
    negative-test fixtures (`bad_contract_*`, `bad_semantic_*`,
    `bad_encoding_*`), and `sorted()` put every one of them **above**
    `blinky.vhd` — so the first seven things a new user saw in the file picker
    were files designed not to work. They now live in `tests/fixtures/hdl/`,
    where they belong.
  - **The preview starts on the board's own example** instead of "No VHDL file
    loaded" with **Start Simulation** grayed out. It is a suggestion, not a
    choice: changing the board changes the example (`counter_7seg.vhd` on a
    7-segment board, `blinky.vhd` otherwise), and it is never replaced once you
    load a file of your own.
  - **Drag and drop a `.vhd` onto the window** — the picker or the board preview
    — and it loads through exactly the same encoding → contract → analysis chain
    a picked file does. Students will not move their designs under this
    repository, so this and `--vhdl` are how the files stay where they are. A
    dropped **directory** browses there; anything else is ignored in silence.
  - **A failed validation re-opens the picker where you were**, on the file you
    just tried, instead of jumping back to the bundled `hdl/` — which was worst
    exactly when it happened most, while iterating on a design that does not
    load yet.
  - The file picker gains the **(?)** help button the other screens already had.

- **A weekly CI tripwire on the install documentation.** `ci.yml` installs every
  simulator from a version-pinned release asset with a checked sha256, because a
  required check must not go red when a package index has a bad afternoon — which
  is right for a gate and useless as a rehearsal: it proves the pinned zip works,
  never that `winget install ghdl.ghdl.ucrt64.mcode` still resolves to anything.
  The new `install-docs.yml` asks that question instead, running the commands a
  reader actually types — README's quick start and `docs/install.md`'s per-OS
  matrix — verbatim on Linux, macOS and Windows, and ending where the docs end,
  at `uv run pytest`. Weekly, on demand, and on pull requests that touch the
  install docs; **never a required check**, because it fails for reasons a
  contributor did not cause and cannot fix, and that is the signal.
  - `tests/test_install_docs_workflow.py` keeps the two from drifting in the
    direction that rots: every command the workflow runs *as documentation* must
    still appear in the document it came from.
  - It also verifies package identifiers against the winget manifest repository
    directly, so the "does this package still exist?" half reports even on runner
    images where winget itself is absent.
  - **It found a live defect on its first run.** `brew install ghdl` — the macOS
    instruction in `docs/install.md` — has been broken since **2026-09-01**:
    GHDL's Homebrew *cask* was disabled for failing the macOS Gatekeeper check,
    and there is no formula to fall back to. macOS GHDL is now documented as the
    official release tarball, fetched with `curl` (a browser download carries the
    quarantine attribute and Gatekeeper blocks it the same way), and NVC is
    recommended as the shorter macOS path. It also confirmed the other open
    question: `winget install ghdl.ghdl.ucrt64.mcode` still resolves and installs.
  - **And a second one, on every platform.** `uv sync` — the one command the
    install docs tell a reader to run — died inside a setuptools traceback on any
    machine whose newest Python is 3.14: cocotb 2.0.1 refuses to build there, and
    `requires-python = ">=3.10"` let uv pick 3.14 anyway. Now `>=3.10,<3.14`, so
    uv selects (or downloads) an interpreter that works. The CI test matrix could
    not have caught this — every job in it pins its own `python-version`, which is
    exactly what a student does not do.

- **The pre-standard Synopsys packages now work** (U50). `std_logic_arith`,
  `std_logic_unsigned` and their siblings predate `ieee.numeric_std` and are not
  part of any VHDL standard, so GHDL refuses them outright — *"use of synopsys
  package `std_logic_arith` needs the -fsynopsys option"*. A great deal of
  teaching and vendor example code is written with them, which meant a student
  whose instructor's own file would not even **analyze** had no way to tell a
  broken tool from a broken design. The simulator now passes `-fsynopsys` on
  analysis, elaboration **and** the run (GHDL's mcode backend elaborates inside
  `-r`, so a design analyzed with the flag still failed without it on the other
  two); NVC accepts these packages unflagged and needed no change.
  - The preview shows **one non-blocking line** naming the packages found, and
    the session log records them. It is a note, not a warning: nothing is
    blocked and nothing behaves differently. Refusing would tell a student their
    instructor's file is wrong; saying nothing would leave them to discover the
    dialect is non-standard on their own hardware.
  - Detection reads the design's `use` clauses with comments stripped and the
    `ieee.` qualifier required, so a package named only in a comment — or
    somebody's own `work.std_logic_arith` — does not count. It rides on
    `ContractResult`, so the file is read once and no caller has to look for it
    separately.
  - `docs/writing_designs.md` gains a section on why they are accepted, plus a
    conversion table for authors of new designs.

- **`--board` and `--vhdl` now start the interactive launcher, not just the
  benchmark** (U49). `fpga-sim --board DE10-Standard --vhdl lab1/top.vhd` opens
  the preview with the board selected and the file loaded, validated and
  analyzed — the state you would otherwise reach by walking three screens. Both
  flags existed before and were *ignored* outside `--benchmark`, with a warning
  saying so; the launcher now seeds itself through the same
  `on_board_selected()` / `on_vhdl_loaded()` transitions a hand-driven session
  uses, so a seeded run is indistinguishable from there on.
  - `--board` accepts either spelling a user has actually seen — the name on
    screen (`DE10-Standard`) or the class name (`DE10StandardPlatform`) — and
    ignores case and separators, because the two spellings disagree about
    punctuation and neither can reasonably be required. The benchmark path now
    resolves its `--board` through the same function, so the two cannot drift.
  - `--vhdl` resolves relative paths against the directory you ran the command
    from: student designs stay where the student keeps them.
  - **Neither flag can strand a launch.** An unknown board name opens the
    selector and a missing or invalid file opens the preview with nothing
    loaded, each with one line on stderr *and* — for a validation failure — the
    same dialog the file picker would have shown, because the run may have come
    from a desktop shortcut with no terminal attached, or from a terminal with
    nobody watching the window.
  - `--vhdl` without `--board` only preloads the path, exactly as a restored
    session does: the contract check is board-aware, so there is nothing to
    validate against until a board is chosen.
  - `--pinmap PATH` and `--generic NAME=VALUE` (repeatable) are accepted and
    carried but not yet consumed — they belong to the project pin map (U53) and
    the generic override (U48). Reserving them now keeps the flag set from
    changing shape between releases; a malformed `--generic` is rejected at
    parse time.

- **LED PWM display toggle in the Settings dialog** (U47,
  [#385](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/385)). LEDs
  and 7-segment digits normally render continuous brightness measured from the
  design's real duty cycle; the new **LED PWM** row renders them plain on/off
  instead, and the choice persists across sessions.
  - It is also the **largest speed control the simulator offers**, because
    measuring duty splices an integrator into the generated wrapper once per
    output channel — so the cost scales with channel count. Measured on the
    product's own benchmark path over three runs: `counter_7seg` on a DE10-Lite
    (6 digits, 48 segment channels) runs **4.7x–5.5x faster** with PWM off
    (0.00117x → 0.00548x through 0.00123x → 0.00676x real-time; the spread is
    machine load, not the setting), while `rgb_rainbow` on an Arty A7 (16
    channels) gains ~1.1x.
  - **Two states, not three.** `sim_bridge` has carried `DutyMode` values
    `"off"`, `"color"` and `"full"` since U9, but `"off"` and `"color"` are
    behaviorally identical — both take the `mode != "full"` branch in
    `_duty_channels` and the `else "led"` branch for `led_sig`, and nothing else
    reads the mode. `"color"` stays an env-only synonym rather than becoming a
    third radio button that does nothing.
  - The flag is read at the **source** of the display pipeline, not applied to
    its output: the persistence-of-vision filter is an exponential, which never
    reaches zero, so thresholding its result would leave an LED that turned off
    faintly — then permanently — lit. Taking the binary bits unsmoothed means
    that case cannot arise, and a test asserts an LED reaches exactly 0.0.
  - The preference resolves inside `resolve_duty_mode()` rather than being
    threaded from the launcher, keeping the existing invariant that every
    wrapper-generating path funnels through one place; `FPGA_SIM_DUTY` still
    overrides it for scripted runs. Changing the row re-analyzes on the next
    launch — which works because the wrapper comparison shipped in v0.22.0
    ([#386](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/386));
    without it the row would have been silently inert.
  - `--benchmark --screenshots` honors the preference too. It exits before the
    launcher's other session restores, so the captured frames would otherwise
    have shown PWM brightness for a run whose wrapper measured no duty at all —
    found by pixel-sampling the captured frames, where PWM off now yields
    exactly **two** distinct LED brightness values against 51 with it on.

### Fixed

- **The Ubuntu/Debian install commands now run `sudo apt update` first.** A
  bare `apt install` uses the machine's saved package list, so on a machine
  where that list is out of date — a fresh install, a container, WSL — it asks
  for package versions the mirror has already replaced and fails with
  `404 Not Found` or `Unable to locate package`. The install-docs workflow,
  which runs the documented commands verbatim, hit exactly that on 2026-10-26
  (a superseded `liblzma-dev` in the NVC build dependencies). The update now
  leads every apt block in `docs/install.md`, the README quick start,
  `docs/first_design.md` and the `--doctor` fix-it text. The workflow runs it
  as documented, and its test pins each update to the install it precedes.
- **The "it looks frozen" advisory named the one generic the reader cannot
  usefully change.** Every generic-contract design declares `COUNTER_BITS`
  whether it divides with it or not, and the simulator overrides that at launch;
  a design that divides with a name of its own then offered two candidates of
  equal declared width, and picking by width alone landed on the contract's.
  The advice was to lower a value the tool had already replaced — editing it in
  the file would have changed nothing. A generic the simulator is not overriding
  now wins, and only then does width decide. Found by checking the promise
  `running_light.vhd` makes in its own header, rather than by a failing test.
- **The error dialog no longer cuts the message off at the bottom edge.** Its
  body was a fixed third of the window and never a whole number of lines, so the
  last row was always drawn half-clipped — which reads as text running off the
  panel rather than as text you can scroll. It now takes the room the window
  actually has, in whole lines, which shows a hinted error **complete** at every
  window size down to 800x600. What genuinely does not fit now scrolls with the
  **keyboard** (↑ ↓ / PgUp / PgDn / Home / End) and not only the wheel, and the
  footer says so when there is more to see. (The full text has always also gone
  to the terminal `fpga-sim` was launched from.)
- **A missing unit reported against the generated wrapper no longer sends you
  looking for a file you already have.** Only `sim_wrapper.vhd` instantiates the
  design, and it is analyzed after the design compiled — so the unit is missing
  because the entity is named something other than the file, which is what the
  hint now says.
- **GHDL's `^` column marker no longer collapses to column 0.** The error dialog
  word-wrapped with `.strip()`, so the one line of a diagnostic that is nothing
  but indentation lost all of it, and the caret pointed confidently at the wrong
  character. Wrapping now carries indentation through, and a wrapped line hangs
  under its own indent. When a source line is too long to fit the panel, the
  caret is re-anchored to the *segment* whose columns contain it, so it still
  sits under what it marks instead of floating past the end of a continuation.
- **The advisory quoted the divider width from your *file*, not the one the run
  was using.** The simulator floors `COUNTER_BITS` so a contract design blinks
  visibly (17, or 20 on NVC, or `4 x digits` on a many-digit 7-segment board), so
  a design declaring 24 was described as stepping every 16.8 M cycles while it
  was really doing 131 k — **wrong by 128x**, and wrong in the direction that
  invents a problem: it demanded a change that was not needed. On a 6-digit
  DE10-Standard the floor lands on 24 and the two agreed, which is why this was
  not visible in the stills; on a 4-digit Basys 3 it does not.
  - Worse, and newer: a student who took the advisory's own advice and lowered
    the generic in **[Generics…]** came back to it still quoting the value they
    had replaced, recommending the change they had just made.
  - `find_divider` now takes the wrapper's contract generics and the user's
    overrides — kept apart, so the message can say **who** moved it ("you set
    that here" vs "the simulator lowers it so a design blinks visibly here")
    rather than hedging. The "your file is not touched: `COUNTER_BITS` stays 24"
    promise still quotes the file, because that is the number in the editor.
- **Long advisory lines ran out through the panel's right border.** The panel
  clamps its own width to the window but blits every line at a fixed left edge,
  so anything wider simply overflowed — 307px past the border at 1024x700 once
  the message began naming both the running and the declared divider width. It
  now wraps, with a hanging indent so the continuation of the `[Stop], then …`
  command still reads as part of that command. Latent since the panel was
  written; the longer wording is what made it show.
- **A brightness test raced the Windows clock.** It back-dated `_ema_t` by 50 ms
  but `_apply_state` reads `time.monotonic()` again, so the interval was
  `0.05 + however long two calls took`. On Linux that is microseconds; Windows'
  monotonic clock advances in ~15.6 ms ticks, giving dt = 0.066 and a level of
  0.483 against an expected 0.393. The clock is now frozen outright, so the
  assertion is exact rather than tolerant of a tick.
- **The README told macOS users to run `brew install ghdl`, which has not worked
  since 2026-09-01** — the cask was disabled for failing the Gatekeeper check.
  `docs/install.md` was corrected when the install-docs workflow (D-19) caught
  this; the README was not, and CI's macOS job follows `install.md`'s tarball
  path, so nothing re-caught it. The quick start now installs NVC there, with
  the tarball route noted.
- **A dim LED's halo now shrinks with it, instead of washing the whole board.**
  The halo's radius was fixed at twice the LED body whatever the brightness —
  only its alpha tracked duty — so on a DE10-Lite, whose 21px LEDs sit on a 60px
  pitch, a 42px halo reached across the 30px midpoint between neighbors at
  *every* level. A row of ten LEDs at 30% duty turned the PCB green from
  `(34,139,34)` to `(88,120,38)`; it now measures `(34,139,34)` exactly, while
  full brightness is byte-identical to before.
  - The radius is **linear in the perceptual brightness `k`**, which is the
    *area* law rather than a coincidence: the alpha already scales with `k`, so
    `alpha x area ~ k.(2.r.k)^2 == k^3`, and `k` is `duty ** (1/3)` — the halo's
    painted light comes out exactly proportional to the LED's real duty cycle.
    That mirrors how scattered light actually behaves (the CIE disability-glare
    equations put the veil a bright source lays on the retina at ~`1/theta^2`,
    under which visible glare *area* is proportional to source luminance).
  - **No second compressive curve, and no floor at the body radius.** `k` is
    already `duty ** (1/3)`, so a further `sqrt` would leave the midpoint washed;
    and a floor — which looks like it protects a halo that has shrunk behind the
    opaque LED body — multiplies the painted light at 10% duty by 2.5x over the
    area law and re-washes the board at every level. Both wrong policies are
    pinned by their own regression tests.
  - Free where nothing changes and cheaper where it does: identical draw time at
    full brightness (+0.1%), **7–8% faster** on a whole-board draw at low duty,
    because the halo's scratch surface is sized from the radius.
  - `generate-board-images`' SVG path takes the radius from the same
    `glow_radius()` the renderer uses, rather than restating `radius * 2` — the
    drift that made the two renderers disagree before #396 — and its parity test
    is now parametrized over brightness.
- **`generate-board-images`' SVG output now matches its own PNG.** The SVG
  renderer hardcoded `THEME.led_off` for every LED and `THEME.seg_off` for every
  segment, so it could not show a lit board — but the more immediate problem was
  that it already **disagreed with the PNG of the same board**: a colored LED
  (U36) tints its dark epoxy 12% toward its own hue, which the raster draws and
  the SVG did not. On a DE10-Lite an unlit LEDR is `#650707` in the PNG and was
  `#500000` in the SVG.
  - Both renderers now take their colors from one place — new
    `LED.display_colors()` / `RGBLED.display_colors()` / `SevenSeg.segment_color()`,
    which `draw()` already used internally and now returns. Duplicating the
    formula is what let the two drift apart, so the fix removes the duplicate
    rather than adding a third copy. A lit LED also gets its halo in SVG.
  - **Board images are still generated with everything off** — no new flag, no
    behavior change to the generator. This only makes the SVG correct *if*
    levels are ever set.
  - Output impact across the fleet: **42 of 285 boards change**, exactly those
    carrying a named LED color, and each moves to match its own PNG. The other
    243 are byte-identical, including every board with RGB pucks (a dark puck's
    fill is `max(led_off, 0)`, which is `led_off`) and every 7-segment digit (an
    unlit segment interpolates to `seg_off` exactly).

### Security

- **All 59 open Dependabot alerts fixed** (5 critical, 31 high, 18 medium,
  5 low) by moving three packages to fixed releases: Pillow 12.3.0 → 13.0.0
  (41 advisories, every critical among them), virtualenv 21.14.1 → 21.14.13
  (15) and filelock 3.32.5 → 4.2.4 (3). All three are development
  dependencies, and the simulator never runs them: nothing under `src/` or
  `sim/` imports them, at this release or at 0.22.0. Pillow serves only the
  `scripts/capture_*` tools, and virtualenv and filelock arrive through
  pre-commit, which never builds a hook environment here. They were still
  *installed* for students, though: up to and including 0.22.0, a plain
  `uv sync` also installed the dev group, which brought in vulnerable versions
  of all three. With the `uv sync` change above, it now installs none of
  them. Two of the three fixes need Python 3.11, which is why the floor moved
  (see Changed).

### Internal

- **Widget labels are rendered once and cached** (`render_text`). Every `LED`,
  `RGBLED`, `Switch`, `Button` and `SevenSeg` re-rendered its label from the
  font on **every frame**, for a string that never changes — 28 renders per
  frame on a DE10-Lite, 45 on a Sword. Measured whole-board draw:
  **546.8 → 495.3 µs (9.4% faster)** on the DE10-Lite and
  **563.3 → 480.5 µs (14.7% faster)** on the Sword. Verified
  **pixel-identical across all 285 boards**.
  - Cached by `(font, text, color)` — the same trick `get_font` plays one level
    down — and it needs no quantization, because the text is constant. Color is
    part of the key, so a theme switch re-renders rather than serving the old
    palette. The FPGA chip's vendor/device/package lines and the button key
    badges are cached too; the debug view's duty percentages are not, being
    genuinely dynamic.
  - The risk a cache adds is **sharing**, not speed: one Surface handed to many
    callers, where a single `fill` or `set_alpha` would change what every other
    widget sees. Guarded two ways — a unit test that snapshots each surface the
    real draw path asks for and requires it untouched afterwards, and an
    end-to-end test that runs a **real NVC simulation** of `counter_7seg` on a
    DE10-Lite, in an idle variant and one that drag-paints the switch bank,
    holds and latches buttons, presses a key and hovers a component, then
    requires both a warm-cache frame to match a cold-cache one *and* every
    shared surface to be pristine. Both checks are needed: a mutation reapplied
    identically on the cold pass cancels out of the frame comparison.
  - The keys under test are **discovered from the draw path, not predicted** —
    the first version of the guard assumed labels render at font size 12 when
    the board draws them at 13, inspected an entry no draw had ever touched, and
    let a deliberately corrupting mutation pass. Both guards are now verified
    against `fill` and `set_alpha` mutants.

- **The LED halo is drawn by one shared helper** (`_draw_glow`). `LED.draw` and
  `RGBLED.draw` carried byte-identical copies of the translucent-surface blit —
  the same duplication that let the SVG renderer drift from the raster one. Pure
  refactor: verified **pixel-identical across all 285 boards** with mono LEDs,
  RGB pucks and 7-segment digits all driven to varied levels.
  - The helper exists to make the halo's radius policy a one-line change, and it
    is written so that policy **cannot move the LED**: the halo surface is sized
    from its own radius and blitted at `center - radius`, so it is symmetric
    about the LED's center by construction and can only grow and shrink
    concentrically. The body, ring and label take their geometry from `rect`
    alone and never read the level.
  - New `tests/test_led_glow.py` pins that end to end — a mono LED's and an RGB
    puck's ring-and-label bounding box must be identical at every brightness,
    and the painted halo must stay concentric and circular across four radii and
    three brightnesses. Verified against three mutants: a level-dependent body
    radius, an off-center halo blit, and the duplication creeping back.

- **Session-file isolation is now suite-wide** (`tests/conftest.py`). Test
  modules have redirected `SESSION_FILE` since U5, but only the ones building a
  controller or dialog. U47 made that insufficient: with the `led_pwm`
  preference read inside `resolve_duty_mode()`, any test generating a wrapper
  would otherwise resolve its duty mode from the developer's real
  `~/.fpga_simulator/session.json`.

## [0.22.0] - 2026-09-04

### Added

- **`--screenshots DIR` on the benchmark path** — the visual half of the board
  smoke-test ([#129](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/129)).
  `uv run fpga-sim --benchmark 5 --board DE10LitePlatform --vhdl hdl/counter_7seg.vhd
  --screenshots /tmp/shots` now saves the frames it renders as PNGs, so a new
  board + design can be checked by eye — active-low inversion, LED colors and
  banks, 7-seg digit layout, RGB mixing — and not only by `PASS=1`.
  - These are frames from the **product's own renderer**: `--benchmark` without
    `--no-ui` already drove the real `SimulationScreen` under the dummy video
    driver, so the stills show true duty-cycle brightness, RGB color mixing and
    scan-display multiplexing rather than a second renderer's binary
    approximation of them. No new rendering path was added.
  - Capture is gated, not per-frame: a shot when the board's appearance changes
    (brightness quantized to 16 steps for this purpose, so a persistence-of-vision
    fade yields a handful of stills instead of one per frame, no sooner than
    0.25 s apart), plus one a second while nothing changes so a frozen design
    still leaves a trail, capped at 240 files. Frames before the simulator
    connects — the "Starting …" splash — are skipped.
  - **Filenames carry simulated time**, so they double as waveform markers:
    `shot_0007_sim8123456ns.png` is the frame drawn from the state at 8,123,456 ns
    of *simulated* time, which is the domain a VCD/FST dump is indexed in — paste
    it into GTKWave and every signal is as that PNG shows. Wall-clock time would
    have been misleading here, since the simulator runs far slower than the
    hardware (five seconds of yours is roughly twenty milliseconds of the
    design's). The name and the pixels come from the same child state message, so
    they describe one instant; the closing `[screenshots] N PNGs in …` line states
    the run's wall→simulated ratio. Note that a PNG shows LED *duty over the window
    ending* at that timestamp (the U9 engine measures duty rather than sampling it),
    further eased ~100 ms for persistence of vision — so a signal stable across a
    window reads back exactly, while one toggling faster than the window should be
    compared against its duty rather than its value at a single nanosecond.

- **Preview switch and latch state carries into the simulation** (U45). The
  switches you flip and the buttons you latch on the preview screen are now what
  the design sees on its **first clock edge**, so a reset or a mode select can be
  staged before pressing Start instead of raced afterwards. Previously the
  preview and the simulation built two separate boards and everything set on the
  first was silently discarded — a long-standing wart that v0.21.0's latching
  made markedly more surprising, since latching is a deliberate, visible, sticky
  act and "I latched reset, hit Start, and nothing was latched" reads as a bug.
  - It is carried in **both** directions and across every screen boundary: back
    out of a run into the preview, and through a trip to the file picker (the
    preview's board is rebuilt on every entry, so this was lost there too).
    Choosing a **different board** resets it — switch and button indices mean
    nothing across boards.
  - **Live mouse and keyboard holds are deliberately not carried.** They belong
    to a gesture that is over by the time the screen changes; only the latch is
    state the user meant to leave behind.

### Changed

- **Benchmark-only flags now say when they do nothing.** `--board`, `--vhdl`,
  `--no-ui` and `--screenshots` are meaningful only with `--benchmark`, and
  without it all four were accepted and silently ignored — a flag the user
  deliberately typed did nothing and said nothing. They now print
  `ignoring …: only meaningful with --benchmark` and **continue**, so no
  currently-working invocation changes behavior. The one genuinely contradictory
  combination — `--benchmark --screenshots --no-ui`, asking to capture rendered
  frames while suppressing rendering — exits 2 with a one-line reason.

### Fixed

- **A stale `sim_wrapper.vhd` can no longer be re-run after its inputs change**
  ([#386](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/386)).
  `SessionState.needs_reanalysis()` decided a work dir was fresh by comparing
  **the simulator engine and path only**, but the work dir's validity depends on
  everything `_generate_wrapper()` consumes: the toplevel, the board, the
  board-native match, whether the design declares `seg` / `NUM_RGB_LEDS`, and
  the U9 duty mode and integrator algorithm. Every new wrapper-affecting input
  was one more thing somebody had to remember to add there — a trap by
  construction rather than a fact about the problem.
  - It now **compares the artifact, not the inputs**: the wrapper is re-rendered
    from today's inputs and diffed against the one in the work dir, which is
    exact for any input including ones nobody has invented yet, and cannot drift
    because the thing compared is the thing used. The simulator check stays
    alongside it — a compiled work dir is backend-specific even when the VHDL is
    identical.
  - Latent until now: with no in-session way to change the duty mode, the gap
    was unreachable, and the board input is separately covered by `on_back()`
    clearing the analysis on the route to the selector. It becomes reachable the
    moment a Settings row can change a wrapper input mid-session
    ([#385](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/385)),
    where the symptom would have been a setting that silently does nothing.
  - `_generate_wrapper()` is now a thin writer over a pure `_render_wrapper()`,
    so the same text can be produced without clobbering the work dir being
    checked. Anything unreadable — a missing wrapper, a deleted design file, a
    vanished work dir — reports stale, failing toward re-analysis.

### Internal

- **The tree is now checked for US spelling**
  ([#387](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/387)).
  CONTRIBUTING has required US English since the project started with nothing
  enforcing it, so 24 British spellings had accumulated across 20 files — all
  prose in comments, docstrings and docs, no identifier and no behavior. Nine
  were one word in `cpu_ram.vhd.tmpl` copied into the eight generated
  embedded-core designs, fixed at the template and regenerated. The new
  `tests/test_us_spelling.py` sweeps every tracked file; it is suite-level
  rather than a pre-commit hook because hooks see only staged files, its word
  list is exact words rather than prefixes (`analysis` / `analyses` are correct
  US English), and its exemptions are registered as line text rather than whole
  files — blanket-skipping `CONTRIBUTING.md` for its own counterexamples would
  have hidden a real violation further down the same file.

## [0.21.0] - 2026-08-25

### Added

- **Switch banks can be set in one sweep** (U44 phase 5). Press on a switch and
  drag across the row: the sweep **paints** rather than toggles — the switch you
  press on decides the value, and every switch the drag crosses is *set to* it.
  Toggle-on-enter was rejected deliberately: from a mixed pattern it yields the
  complement, so no gesture could ever reach "all on" and the user would be back
  to clicking individually, which is the pain point the gesture exists to
  remove. Painting is predictable from any starting state, self-recovering (after
  one sweep the bank is uniform, so any restart inverts it), and the more
  faithful analogy — a pen run along a DIP bank pushes every switch the same way.
  A single click is unchanged, and a drag that began on a button or on empty
  board paints nothing.
  - The **motion segment** is hit-tested, not the cursor point. Switches sit on
    a pitch far wider than they are — 64 px wide on a 123 px pitch at 1024x700,
    a 59 px gap — so any motion event whose delta exceeds the pitch would skip a
    switch outright on a fast flick: intermittent, invisible, and blamed on the
    feature. `rect.clipline` tests the whole segment, and `event.rel` supplies
    the previous position for free.
  - The whole sweep still reaches the design as **one atomic message per frame**,
    so the DUT never observes a half-painted switch vector.
- **Buttons can now be held from the keyboard** (U44 phase 4) — `0`-`9` then
  `A`/`B`/`C`, plus the numpad. Key *d* presses the button at *index* d, so `0`
  is the first button, matching the `btn(0)` VHDL contract and the 0-based
  labels the board draws. This is the capability the arc exists for: a keyboard
  has N-key rollover, so several buttons go down at once and release in any
  order, and two keys pressed in the same frame reach the design in **one atomic
  update** — something a single mouse cursor can never express. Hex covers the
  whole fleet exactly: the maximum is 13 buttons, and only 6 of 285 boards
  exceed 10.
  - The digit tier binds by **scancode** (physical position) because the digit
    row is *shifted* on AZERTY and Czech layouts, where a key-code binding would
    lose it entirely; the letter tier binds by **key code**, because pygame
    exposes no scancode → current-keycap lookup, so a scancode-bound letter
    could not be badged accurately (on AZERTY the physical `A` is labeled `Q`).
    Splitting the tiers is the only way every badge matches the key under the
    user's fingers.
  - A key's target is resolved once at key-down and **looked up** at key-up,
    never recomputed — SDL reports modifier state at event time, so releasing a
    modifier before the key would otherwise resolve to a different button and
    leak the real hold forever.
  - `KSCAN_1` and `KSCAN_KP_1` both press button 0, so a button can be held by
    two keys at once and releasing one does not release it.
  - Ctrl / Alt / AltGr chords deliberately do **not** press buttons (AltGr
    synthesizes `LCTRL+RALT` on Windows and X11). Shift is allowed, since the
    digit tier binds by position.
- **Bound buttons show their key on their face.** Not decoration: on five boards
  in the fleet the drawn labels are *duplicated* — the Sword renders `BTN0`
  three times — so the badge is the only thing that says which key drives which
  button. It is dropped on a button too small to render it legibly, gated by an
  explicit glyph-height floor so *which* badges appear depends on the design
  rather than on the host's installed fonts; the hover tooltip always carries
  the key, so a dropped badge is never the only channel.
- **A latched button now carries a padlock icon** in its top-right corner
  (U44), replacing the inset ring as the primary non-color cue. The ring said
  *different*; the padlock says *locked*, which is the actual state. It is
  Kenney's CC0 `locked` icon — chosen over the runner-up down-arrow because an
  arrow reads as a *direction label* on the d-pad boards (the 13-button ULX3S
  has `UP0`/`DOWN0`/`LEFT0`/`RIGHT0`), which is exactly where an on-widget
  marker matters most. The corner placement leaves the button's center free for
  the key badges arriving with the keyboard map. New `fpga_sim.ui.icons` keeps
  the icon *source* swappable behind one function, recolors the monochrome
  asset per theme through its alpha mask, and caches by `(name, size, color)`.
  **Every failure path returns `None` rather than raising** — a missing or
  corrupt asset, or a button too small for the glyph to read as one, silently
  falls back to the inset ring, so a decorative asset is never load-bearing.
- **Right-click a button to latch it down** (U44 phase 3) — the way to hold a
  reset or an enable while working the rest of the board, hands-free. Modeless
  by design: there is no sticky mode to remember, render, or explain, and it
  does not fight the keyboard for a modifier. Button 3 was entirely unhandled
  before this, so it costs nothing elsewhere. A latch is just another hold
  source, so it composes freely with live ones — hold a button with the mouse
  *and* latch it, let the mouse go, and it stays down. `R` clears latches along
  with everything else, and they survive the help overlay, a pause, and a
  resize. Latched buttons draw in their own theme color (`push_latched`) **with
  an inset ring**, so "locked down" stays legible in a screenshot, in the
  reduced high-contrast palette, and to a viewer who cannot separate the two
  hues.
- **Hover tooltips on switches and buttons now name the vector bit they drive**
  (`btn(3)` / `sw(11)`), and a button's tooltip carries its latch state and the
  right-click hint. The bit is not cosmetic: on five boards in the fleet the
  *drawn label* is not the index — the Sword renders three different buttons all
  labeled `BTN0` — so the tooltip is the one place the on-screen widget and the
  VHDL index can be lined up. The gesture row is also the discoverability
  mechanism for latching, put where a confused user is already looking.

### Changed

- **Switch and button changes now reach the simulator as one atomic message per
  frame** rather than one per widget callback (U44 phase 2). Within a single
  child drain the two are equivalent — the drain has no `await` in it, so N
  assignments to `dut.btn` produce exactly one simulator write of the last value
  either way — but they are *not* equivalent at the drain boundary: two of a
  frame's sends straddling a drain leave the DUT holding a spurious intermediate
  for a whole simulation step, up to ~9,600 clock cycles, which is ample for an
  edge detector to latch a transition that never happened. This was reachable
  rather than theoretical: `R` on an 18-switch board fired one callback per
  changed widget and so sent **18** full-state messages in a single frame, where
  it now sends one. Per-edge console logging is unchanged.
- **Buttons are now held by a *set* of sources rather than a single boolean**
  (U44 phase 1). A button is down whenever at least one source holds it —
  `"mouse:1"`, later a key or a latch — so releasing one source never disturbs
  another, and a mouse-up releases only the button that mouse button actually
  pressed. Previously *any* mouse-up released *every* button, because
  `Button.handle_release()` carried no identity at all. Holds are keyed by
  widget index, never by rect or position, so a resize mid-gesture keeps them.
  The callback still fires only on the pressed edge, so a button held by three
  sources reports exactly one release; `.pressed` remains assignable and stays
  deliberately silent for the callers that drive the widget and the DUT
  themselves. `R` continues to clear everything.
- **A click on the preview footer's chrome no longer discards the rest of that
  frame's events.** The six chrome handlers returned out of the whole event
  loop; they now continue to the next event. Invisible today, but it becomes a
  stuck-button path as soon as a release event can be the one dropped.
- One user-visible change falls out of the above: pressing a button, dragging
  onto a *different* button, and releasing there now releases the button the
  press landed on, and never presses the one under the cursor. That is both the
  standard UI convention and what real hardware does.
- **The GUI now depends on `pygame-ce` rather than upstream `pygame`.** Both
  provide the same `import pygame`, and no application code changed; the swap is
  about maintenance. Upstream's last release is 2.6.1 (2024-09-29), with 14
  commits in the twelve months since, and it ships no wheels past `cp313`.
  pygame-ce 2.5.8 (2026-08-09) ships `cp310`–`cp315` and bundles **SDL 2.32.10**
  in place of **SDL 2.28.4**. (The two version lines are independent — 2.5.8 is
  not "older" than 2.6.1, and a `pygame-ce>=2.6` pin is unsatisfiable.)
  Verified: the full suite passes on pygame-ce (2134 tests, including the 121
  GHDL/NVC ones), `mypy .` stays clean under `strict = true` against pygame-ce's
  stubs, and a headless 10 s benchmark is unchanged (62.2 → 62.1 fps, draw share
  6.1 % → 6.3 %, sim rate within the ±3 % run-to-run variance). Rendering is
  effectively identical: the board-selector screen is **byte-identical**, and a
  board preview differs by 0.16–0.18 % of pixels — a ≤1-pixel placement shift
  inside the FPGA-chip block plus ~140 pixels at the 7-segment digits,
  indistinguishable at 100 % zoom. Tested in isolation, glyph rasterization,
  font metrics, draw primitives, alpha compositing, float-coordinate blitting
  and the computed layout geometry are each byte-identical between the two, so
  the residue was not attributed further; repeat renders within one flavor are
  bit-exact, so it is a real difference rather than run-to-run noise. Every job
  in the CI matrix resolves to a real wheel with no sdist build, confirmed by
  cross-installing for Linux x86_64/aarch64, macOS arm64 (`universal2`) and
  Windows x86_64 on Python 3.10/3.12/3.13.
- **Two pygame-ce behavior differences are worth knowing** even though neither
  affects existing code. Every `WINDOW*` event constant and `USEREVENT` is
  numbered one lower than upstream — `WINDOWFOCUSLOST` is `32785`, and `32786`
  now means `WINDOWCLOSE` — so these must always be referenced by symbol, never
  by integer; and `pygame.key.get_focused()` returns `True` under the dummy
  video driver where upstream returned `False`. The repo already uses the
  symbols and never calls `get_focused()`; both facts are recorded in the U44
  multi-input plan's measured-facts table.
- **One cosmetic difference in the U38 RGB debug view, on machines without
  Consolas** (most Linux boxes, and every CI runner, where
  `SysFont("consolas")` silently falls back to pygame's bundled
  `freesansbold.ttf`). The tight bounding height of `"100%"` at font size 9 is
  5 px under upstream pygame and **4 px** under pygame-ce — exactly the budget
  an 8 px-tall duty bar allows — so the tiny `%` readout now renders inside
  those bars where it previously did not. `_pct_font_size` is behaving as
  designed (it fits the font actually in use); whether a 4 px glyph is worth
  showing was left as a separate judgement, and is resolved by the legibility
  floor under **Fixed** below. This surfaced as a real
  CI failure: `test_debug_view_rgbled_draws_linear_length_bars` probes the fill
  near the bar's right edge, which is where that label sits. The test claimed to
  defend against platform font variance by passing a large `font`, but that
  argument never gated the `%` text; it now pins `_pct_font_size` off so the
  probes measure pure bar geometry on any machine. The full suite was re-run
  with fontconfig seeing **no** system fonts, reproducing the CI environment:
  2134 passed, and that test was the only one carrying the assumption.
- **Upgrading an existing environment:** `uv sync` swaps the two atomically and
  needs nothing special. With `pip`, uninstall `pygame` *before* installing
  `pygame-ce` — installing over it appears to succeed (both register, `pip
  check` stays clean) but silently overwrites files, and a later `pip uninstall
  pygame` then deletes files pygame-ce owns, breaking `import pygame`. A new
  guard, `tests/test_pygame_distribution.py`, fails loudly if both are ever
  installed at once. See [docs/install.md](docs/install.md#pygame-ce).

### Fixed

- **A held key can no longer be stranded down by a modal or by focus loss**
  (U44 phase 4). Every blocking dialog runs its own `event.get()` loop handling
  only QUIT/RESIZE/KEYDOWN/MOUSEBUTTONDOWN, so a KEYUP during one was simply
  discarded — pressing F1 while holding `1` left `BTN1` down, and the help modal
  then *unpauses* the child, so the design ran on with a phantom button held.
  Live holds are now dropped when a modal opens (and the release reaches the
  child **before** it resumes) and on `WINDOWFOCUSLOST` for Alt-Tab. Latches are
  deliberate state and survive both.
- **A press on the simulation overlay's chrome no longer also reaches the board
  widget underneath it** (U44 phase 3). `_pump_events()` passed every event to
  the board *before* hit-testing `[Stop]` / `[PAUSE]` / the toolbar, so a click
  on chrome hit both. Harmless while every board gesture was a momentary press;
  with right-click latching it would leave a button latched down underneath the
  chrome, invisible and unclearable. Only *presses* are filtered — a release
  must still reach the board wherever the cursor ended up, or pressing a button
  and dragging onto `[Stop]` before letting go would strand it down.
- **Fast button taps are no longer silently swallowed on CPU-limited designs**
  ([#353](https://github.com/Machai-Kydoimos/fpga-board-sim/issues/353), U44
  phase 2). The headless child drained every pending input message and assigned
  `dut.sw` / `dut.btn` for each with no `await` between them, so cocotb collapsed
  the whole batch to the last value written and the intermediate states never
  reached the simulator. Usually invisible — one loop iteration is 16.667 ms at
  *every* speed setting, and no human generates two edges inside one frame — but
  when the requested step hits the cycle cap the loop is CPU-limited and a single
  iteration can take hundreds of milliseconds. A press and its release then
  landed in the same drain, collapsed to `btn = 0`, and **the design never saw
  the press**: tapping `btn(0)` to roll the die in `mx65_dice_7seg` did nothing,
  intermittently. The child now buffers drained input and applies **at most one
  state per loop iteration**, so every distinct value gets at least one
  `await Timer` of exposure — turning the input stream from a sampled level into
  a sequence of edges, which is what a button actually is. Consecutive duplicate
  states are dropped on push (the host sends full state, so an unchanged state
  carries no edge) and the backlog is hard-capped at 16, discarding the oldest:
  past that, the DUT trailing the board by many seconds is a worse artifact than
  the dropped edges. The queue is pure logic in `fpga_sim/sim_input.py` —
  cocotb-free and pygame-free, unit-tested with no simulator installed, following
  the `sim_duty.py` precedent — and is proven end to end against GHDL and NVC by
  a burst of eight taps sent in one batch, counted by the new `sim/input_probe.vhd`
  edge-latching fixture.
- **Input taken while the connect spinner is still up is now delivered** once the
  child arrives, instead of being dropped. The board already drew the switch on,
  so discarding the message left the display claiming a state the DUT had never
  been told about.
- **A duty readout is no longer drawn when it would be too small to read.**
  `_pct_font_size` fitted the largest `"100%"` that fit a bar or LED circle with
  no lower bound, so a very short bar got a 4 px-tall readout — legible only as
  specks. Worse, *which* side of that line a given bar fell on depended on the
  machine's fonts rather than on the design: `_get_font` is
  `SysFont("consolas")`, absent from every CI runner and most Linux boxes, and
  the bundled fallback's tight height for `"100%"` at the size-9 floor is 5 px
  under upstream pygame but 4 px under pygame-ce. A candidate size must now also
  clear `_PCT_MIN_GLYPH_H` (5 px), which makes the outcome identical on every
  font. The effect is confined to a narrow band — measured on an Arty A7-100 RGB
  debug view, windows around 640×460 and 700×500 (bar text budgets of 4 and 5 px)
  drop their readout, while 800×560 and larger render pixel-identically, as do
  560×420 and smaller, which never showed one.
- **The board count quoted in the docs is correct again, and can no longer
  drift silently.** Adding one board (the DE4, #345) aged **eight** separate
  numbers across the README, the user guide, and the design-writing guide, and
  the stale figures survived four weeks because prose has no compiler. The
  counts are corrected (285 boards, 266 of them carrying a `port_conventions`
  block) and `tests/test_docs_board_counts.py` now derives both numbers from
  `discover_boards()` and checks every sentence that quotes them. It is a suite
  test rather than a pre-commit hook on purpose: hooks only ever see *staged*
  files, so a board added in one commit and a doc read in another would slip
  straight past one. Rewording a checked sentence fails the test too — the
  rewriter has to re-register it rather than quietly drop it out of the guard —
  and a second sweep catches any new three-digit board count nobody registered.
  Historical text (the changelog, the delivered-roadmap log, completed plan
  documents) is deliberately out of scope: those numbers were true when written.

### Security

- **The README and user guide now warn that simulating a design executes
  it.** A `.vhd` file is compiled and run with the invoking user's
  privileges: file read/write via `std.textio` on every backend, and
  arbitrary native code via `VHPIDIRECT` foreign declarations on the
  native-code backends (NVC and GHDL's LLVM/JIT/GCC variants). Upstream NVC
  closed the 2026-07-04 disclosure as intended behavior (2026-07-30), so
  documented awareness — treat a downloaded design like a downloaded
  script — is the interim mitigation ahead of the planned sandboxed run
  mode (roadmap D16, queued as the trust release). (#358)

## [0.20.0] - 2026-07-28

### Fixed

- **Every text read and write now names its encoding (323 call sites).**
  Without an explicit `encoding=`, Python uses the *locale* default — UTF-8 on
  Linux and macOS, **cp1252 on Windows** — so the same file decoded to
  different text depending on the platform. The failure mode is worse than a
  crash: cp1252 has a mapping for nearly every byte, so a UTF-8 em-dash
  silently became `â€"` and the run stayed green. Only five bytes (`0x81`,
  `0x8D`, `0x8F`, `0x90`, `0x9D`) raise at all, which is why this had surfaced
  exactly once — a `UnicodeDecodeError` on Windows CI while the registry schema
  work above was landing — and been fixed as a one-off each time. It was latent
  across the whole repo, including live paths: `system_spec.py` read
  `systems/*.toml` (three carry a `§`), `sim_bridge.check_vhdl_contract` read
  user VHDL, and `sync_port_conventions.py` read and rewrote board JSONs.
  It also covered 67 `subprocess.run(..., text=True)` calls, which decode a
  child process's output the same locale-dependent way — so a GHDL or NVC
  diagnostic containing a non-ASCII character read differently on Windows.
  Those pass `errors="replace"` as well, so a stray byte in third-party tool
  output degrades to a replacement character instead of raising mid-simulation.
  Two complementary guards now keep it closed, because neither suffices alone:
  - **ruff `PLW1514`** (`unspecified-encoding`) catches new sites statically —
    but only where it can prove the receiver is a `Path`. It found 11 of the
    323. It sees `_WRAPPER_TEMPLATE: Path = …` and misses
    `SESSION_FILE = Path.home() / …`; every `tmp_path / "x"` in the test suite
    is invisible to it, and it does not inspect `subprocess` at all.
  - **`EncodingWarning` as a test-suite error**, enabled by
    `PYTHONWARNDEFAULTENCODING=1` on CI's 12-way OS/Python matrix, covers every
    site a test actually executes, with no type inference involved. It rides
    the existing test job, so it costs no additional CI time.

  Verified by reverting one fixed site: ruff reported "All checks passed" while
  the runtime guard failed 41 tests. The `subprocess` half of the problem was
  invisible until this landed on CI — Python 3.13 is the first version to warn
  there, so the 3.13 matrix entries failed while 3.10 passed.

- **The registry TOMLs are schema-validated.** The board JSONs have been
  schema-checked since the sync pipeline was built; the registries that *feed*
  it never were. That mattered because every registry field is read with
  `.get()`, so nothing validated a key name and a typo didn't raise — it read
  as absent and quietly changed what a sync run did. `fetchd = true` skips the
  row as unfetched, `status = "verifed"` never verifies, `format = "QFS"` finds
  no parser: the run stays green and simply does less, which is the same
  silent-skip shape #335 closed for dead citations. Four JSON Schemas now cover
  the two registry directories, and `scripts/check_registry_schema.py` enforces
  them plus the cross-field rules a schema can't express — consecutive source
  ranks, unique row names, `files[]` resolving to real board JSONs, and every
  `overlay.toml` / `waves.toml` entry naming a real row. It runs offline in the
  test suite and gates `sync_port_conventions.py` before it reads a field.
  It found two real defects on its first run: two Terasic rows carried a
  duplicate `rank = 2` (a new source had been inserted above a surviving one),
  and nine `ice40-hobbyist` sources stored a fetch-failure reason
  (`not-fetched`, `blocked-403`, `product-page-only`) in `retrieved`, which is
  a date — those reasons moved to `notes`, where `fetched = false` already
  belonged alongside them.

- **Plain-LED designs no longer blur on NVC (#256).** The `COUNTER_BITS` floor
  for generic-contract designs is now per simulator engine: NVC — whose ~8×
  higher throughput after the U34 single-window speedup made a plain `blinky`
  blink at a blurry ~17–42 Hz — gets a 20-bit floor (+3 bits ≈ ÷8), landing it
  at GHDL's watchable ~2–5 Hz. GHDL (every code generator) and the analysis
  path keep the 17-bit floor, and many-digit 7-seg displays still widen past
  either floor. Board-native and embedded-core designs are unaffected (no
  `COUNTER_BITS` override).

- **The board-data drift check no longer cries wolf — or stays quiet when it
  should not (#335, #336).** It compared the pinned *commit* when what it cares
  about is the cited *content*, which broke it in both directions. Too fragile:
  a citation pinned to a branch *tip* was re-pinned by any upstream commit, so
  CI went red against a byte-identical file. Not sensitive enough: a skipped row
  was compared against nothing, so a board whose citation died silently stopped
  being verified — a *deleted* upstream source would have turned the job green
  rather than red. Pins are now resolved to the last commit that touched the
  cited path, a `content_sha256` is what the check compares, and a coverage
  floor fails the run when a block that used to regenerate no longer does.

- **Eight registry citations that had silently rotted (#335).** Each named a
  branch its upstream had renamed. `raw.githubusercontent.com` still serves
  those through GitHub's rename redirect, so the links looked alive in a
  browser while the commits API returned HTTP 422 and the board was skipped —
  under an error message that blamed a rate limit. The message now names the
  rename first.

- **Boards that document their polarity in their port names no longer lose
  banks (#339).** The classifier's exact-base matchers compared the whole name,
  so `SW_N` / `KEY_N` / `DIGIT_N` matched nothing while the regex-based ones
  matched `LED_N` fine — a board was penalized for being explicit. Zeowaa
  classified as clock-plus-LEDs only before this.

- **The port-convention fetch cache is now byte-faithful (#336).** `read_text`
  applies universal newlines, so a cached fetch returned CRLF source with every
  carriage return stripped — different content than the network fetch it stood
  in for. Harmless while only line-oriented parsers consumed it, and caught the
  moment `content_sha256` started recording the fetched bytes.

### Added

- **Two new pre-commit hooks, both covering ground the existing ones could
  not.** `check-encoding` runs the new `scripts/check_encoding.py`, which finds
  implicit-encoding sites by matching on *names* rather than inferred types —
  so it sees the cases ruff `PLW1514` structurally cannot: an uninferable
  receiver like `SESSION_FILE = Path.home() / …`, an unannotated `tmp_path`
  fixture, and `subprocess.run(text=True)`, which `PLW1514` does not inspect at
  all. `check-registry-schema` wires up the existing (already CI-tested)
  `scripts/check_registry_schema.py`. That one closed a plain gap: every hook
  in the config was scoped to `python`/`pyi`/`markdown`, so editing a registry
  TOML ran **no hook whatsoever** and a one-character typo like `fetchd = true`
  — which never raises, because every registry field is read with `.get()` —
  waited for a full CI round-trip. Both are ~0.2 s; the whole hook suite is
  1.2 s on the full tree.

  `check_encoding.py` is also enforced repo-wide by
  `tests/test_check_encoding.py::test_repo_is_clean`, because CI runs the lint
  tools directly rather than through pre-commit — a hook alone would be
  bypassable with `--no-verify` or by simply not installing hooks.

- **Terasic DE4 board.** Stratix IV GX (`EP4SGX230KF40C2`; the `EP4SGX530`
  variant has an identical pinout), hand-authored into `boards/custom/` from the
  vendor System CD: 8 active-low LEDs, 4 buttons, a 2-digit 7-segment display
  with decimal points, and **12 switches across two banks of opposite
  polarity** — 4 slide switches (active high) plus an 8-position DIP switch
  (active low). It is the fleet's first board with mixed-polarity switch banks;
  per-component `inverted` describes them, and the generic contract still
  presents all 12 normalized. Board-native designs are supported through the
  golden top's own port names (`OSC_50_BANK2` / `LED` / `BUTTON` / `SLIDE_SW` /
  `SEG0_D`+`SEG1_D`, with the `SEG*_DP` scalars left open as on the DE0); only
  the slide-switch bank is declarable board-native, so the DIP switches sit
  above it on the boundary and are reachable only under the generic contract.
  Two documentation traps are recorded and pinned by tests: the manual's
  Table 2-4 gives `BUTTON3 = PIN_AH8` but **five** independent Terasic projects
  on the CD all assign `PIN_AG8` (the build-verified QSFs win), and the manual's
  "schematic signal name" for the clock is `OSC_50_B2` while the actual HDL port
  is `OSC_50_BANK2`.

- **Four more Terasic boards are natively targetable.** DE10-Nano, SoCKit,
  VEEK-MT-SoCKit and Atum A3 Nano previously carried only framework-derived
  conventions (the generic litex/amaranth port names); their vendor System CDs
  settle the canonical ones, so each now ships a `port_conventions.terasic`
  block verified pin-for-pin against the CD golden tops — `LED`/`SW`/`KEY`
  with clocks `FPGA_CLK1_50`, `OSC_50_B3B` and `CLOCK0_50` respectively. Two
  traps are now pinned by tests: DE10-Nano's clock is **not** the `CLOCK_50`
  every other DE board uses (a design written to `CLOCK_50` is a near-miss
  there, by design), and the "Nano" boards' LEDs are named `LED`, not `LEDR`.
  Atum A3 Nano's LEDs are active-low, extending the Agilex-family pattern from
  DE23-Lite and DE25-Standard.

- **Cited LED colors for three more board files.** DE10-Nano is green ("8 green
  user LEDs" — and since its canonical name is `LED`, not `LEDR`, the color is
  not encoded in the name at all), covering both its amaranth and litex files;
  the litex DE2-115's 18 LEDs are red, being pin-for-pin `LEDR[0..17]` per the
  manual's Table 4-3. SoCKit, VEEK-MT-SoCKit and Atum A3 Nano state no user-LED
  color anywhere, so under verify-or-omit they stay uncolored — with that
  negative result recorded so it is not re-searched.

- **macOS and Linux-arm64 CI.** The test matrix now runs on macOS (Apple
  Silicon) and `ubuntu-24.04-arm` alongside Ubuntu + Windows, and three new
  macOS simulator jobs exercise the full cocotb pipeline: pinned GHDL 6.0.0
  `macos15-aarch64` release binaries (LLVM + LLVM-JIT — GHDL ships no mcode
  for Apple Silicon) and NVC via Homebrew. No source changes were needed —
  cocotb's mac wheels use the same `libcocotbvpi_ghdl.so` / `libcocotbvhpi_nvc.so`
  plugin names the code already loads, and `find_libpython` resolves the
  `.dylib`. The Linux-arm64 entries also prove the cocotb sdist build (no
  aarch64 wheel upstream). Retires the README's "macOS is supported but not
  CI-tested" caveat.

- **Zeowaa EP4CE6 board (#340).** A 12-LED / 8-switch / 4-button board with an
  8-digit multiplexed display, hand-authored into `boards/custom/` and verified
  against two independent constraint files that agree on every pin. Both the
  generic contract and a board-native design using the board's own port names
  (`CLK` / `KEY_N` / `SW_N` / `LED_N` / `ABCDEFGH_N` / `DIGIT_N`) run on it. The
  two sources disagree only on index *direction* for three banks — a labeling
  convention, not a physical fact — which is recorded in the board's own
  convention description rather than hidden.

- **Board-native support for the RZ-EasyFPGA A2.2 (#338).** Both board JSONs
  gained a canonical `port_conventions` block, including the `SEG`/`DIG` scan
  7-segment display they previously had no convention for at all. The vendor
  QSF packs the reset button into the user-key vector as `KEY[4]`, so the
  classified width (5) exceeded the board's 4 buttons and the whole file was
  being skipped; that `KEY[4]` is the reset is settled by the manufacturer's
  schematic and corroborated by four other sources, including upstream litex,
  which already models that pin as `rst_n`.

### Changed

- **The Terasic port-convention registry is now backed by the vendor CDs.** All
  10 fleet Terasic boards' port names, resource counts and polarity were audited
  against their vendor System CDs / Resource Packages. No factual errors were
  found — every value in the board JSONs already matched — so this is a citation
  upgrade, not a data change: seven rows go `candidate` → `verified` with a
  vendor-official rank-1 source, and polarity (previously uncited family-wide —
  every source row read `active_low = "not visible in this source"`) now quotes
  each manual verbatim. Two self-referential overlay cites that pointed at
  hand-authored board JSONs were replaced with the manuals' own words, and two
  registry guesses corrected (SoCKit and VEEK-MT-SoCKit use `LED`, not the
  guessed `LEDR`). Two findings are recorded in-file so they are not re-derived
  wrongly: the **DE0-Nano manual contradicts itself** on LED polarity — its
  tutorial chapter says "active low" but is boilerplate lifted from a generic
  Altera tutorial that also says "four development board LEDs" on an 8-LED
  board, while the hardware chapter and pin table say active high (a naive grep
  finds only the wrong one) — and the **DE10-Lite manual uniquely omits the KEY
  polarity sentence** every sibling manual has, with no schematic on its CD, so
  that cite now points at the CD's own default design, which wires the key
  straight to an active-low reset.

- **Idle-frame redraw skipping (U23).** The single-window simulation loop now
  skips the board/panel/overlay redraw and buffer flip on any frame that would
  be pixel-identical to the previous one — no LED / 7-seg / switch / button
  change, no input event, no dwelling tooltip — while still pacing at the fps
  cap. The rendered output is unchanged (a skipped frame leaves the surface
  byte-identical); only redundant redraws are dropped. A static design's draw
  work drops sharply — a headless full-system benchmark skipped ~90% of frames
  at a steady 62 fps, cutting the host draw share from ~3% to ~0.5% — while
  designs that change every frame are unaffected. The `--benchmark` full-system
  report gains a `Drawn` (vs total `Frames`) line.

- **`port_conventions[].source` gained `content_sha256` (#336).** The board
  schema records the SHA-256 of the constraint file each convention was parsed
  from, so provenance identifies the *content* and not merely the commit it was
  read at.

- **CI caches the pinned GHDL installs on every job (#341).** The Linux mcode
  and Windows jobs re-downloaded theirs on each run while the LLVM and macOS
  jobs already cached; all four now share one pattern, keyed on the pinned
  version plus the release asset's sha256. This buys robustness rather than
  wall-clock — the jobs run in parallel — but a warm cache survives a
  GitHub-releases CDN blip.

## [0.19.0] - 2026-07-23

### Added

- **Board-native scan displays (U22).** Designs written to a multiplexed
  display's *physical* interface — Basys 3's shared `seg[6:0]`/`dp`/`an[3:0]`,
  the Nexys 4 / 4 DDR / A7 family's `CA..CG`/`DP`/`AN[7:0]` scalars — now run
  board-native: the native wrapper demultiplexes the scan combinationally
  (unlatched), so Full duty mode renders each digit at its honest 1/N scan
  brightness and a stopped scan shows its one lit digit. The display role is
  matched-when-declared (a display-less native design runs with dark digits,
  unlocking clk+LED native demos on every scan-display board), and a partially
  declared scan interface is a near-miss naming the missing ports. Reference
  examples `hdl/native/nexys4ddr_scan.vhd` + `basys3_scan.vhd` (fast scan +
  mid-bit content); cocotb duty suites measure the 1/8 / 1/4 brightness, dp
  gating, and lamp test under GHDL and NVC.

- **GHDL performance profile report (U25)** at `docs/u25_ghdl_perf_profile.md`.
  Headline finding: GHDL's `configure` **default is a debug build**
  (`enable_checks=true` — asserting unoptimized runtime, `-O0` AOT ieee
  libraries), while NVC builds `-O2` by default, so published cross-simulator
  ratios were optimized-NVC vs debug-GHDL. A same-commit `--disable-checks`
  A/B recovers **+40–70% on the GHDL LLVM backend** (mcode +2–9%); the
  residual NVC edge is per-operator `numeric_std` library-call structure, and
  the cocotb VPI boundary measures negligible. The install guide's simulator
  table now carries the corrected ratios and its from-source build snippets
  pass `--disable-checks`.

### Changed

- **Brightness curve raised: perceptual gamma 2.2 → 3.0** (LEDs, RGB pucks,
  and 7-segment digits alike; measured duties in tooltips/stats/logs stay
  exact). Picked from a visual A/B during the U22 scan review: at γ=3.0 —
  approximating Stevens' cube-root brightness law — an 8-way-scanned
  display's 1/8-duty digits render at half blend, clearly legible while
  still visibly dimmer than full drive, matching the real-hardware
  impression. Low-duty PWM LEDs get the same modest lift.
- **GHDL analysis/elaboration now passes `-O2`.** Measured +8–12% simulation
  speed on the GHDL LLVM (AOT) backend for design-bound workloads (mx65 CPU
  +12%, counter_7seg +11%, blinky +8%; library-bound designs unchanged), a
  verified no-op on mcode and LLVM-JIT, and negligible analyze/elaborate cost
  (`docs/u25_ghdl_perf_profile.md`). NVC keeps its own default (`-O2`; `-O3`
  measured zero-to-negative).

### Fixed

- **Digilent 7-seg convention classification (U22 Phase D).** The Nexys 4 DDR
  family's shared `CA..CG` segment scalars were mislabeled `individual` (7
  shared lines as 7 "digit ports" — falsely full-matching nonsense designs and
  blocking the U38 sibling transplant with a 7-vs-8 digit-count refusal),
  Basys 3 / Nexys 4's shared segment bus was `packed_vector`, and Sword's
  serial `sseg_*` shift interface was `individual`. All are now honest:
  `scan` (with `digit_enable` + the new schema `dp` field, RM-cited active-low
  polarity) and `serial`; the sibling transplant now propagates the Nexys/Basys
  blocks to their amaranth/litex JSONs.
- **Embedded-core walker no longer goes dark on >16-LED boards** (#309). The
  generated `cpu_io`'s LED output is a 16-bit register pair, but the config
  register reported the full board LED count — on a board like the DE2-115
  (27 LED channels) the walking firmware bounced across positions the
  register cannot light, vanishing for 11 steps of every sweep. The config
  register now reports the reachable count (`minimum(NUM_LEDS, 16)`), so the
  walker sweeps exactly the LEDs it can drive on every board. All eight
  generated designs regenerated; firmware unchanged.

## [0.18.0] - 2026-07-22

### Added

- **Debug duty-bar view (U38).** A global render mode that shows every LED's
  measured duty as **bar length** instead of luminance: an RGB LED becomes
  three stacked R/G/B bars (with a % readout when the bar is tall enough) and
  a mono LED gains a thin bar under its circle. Length reads to a percent
  where brightness cannot — sharpest paired with pause, which holds the exact
  measured duty: pause, hit **D**, read the numbers. Toggle via the new
  Settings row ("Duty bars") or the in-sim `D` hotkey; the choice persists
  across sessions. Realistic rendering stays the default, and tooltips show
  duties in both modes.
- **Board-data drift CI tripwire (U38).** A new CI job re-syncs every
  generated board source at its recorded upstream pin and requires the result
  to be byte-identical to the committed files — a parser changed without a
  re-sync, or a hand-edit to a generated file, now fails the build instead of
  accumulating silently. The job chains the port-convention and LED-color
  registry checks, so one step covers every board-data invariant
  (`scripts/check_board_drift.py`).
- **Board-native designs can drive RGB LEDs by their real names (U38,
  Digilent).** Digilent conventions now carry a `leds_rgb` bank listing the
  Master XDC's channel scalars in (r,g,b) order per site — Arty's
  `led0_r`…`led3_b`, the original Nexys 4's `RGB1_Red`…`RGB2_Blue` — and a
  board-native design declaring the whole bank gets each scalar packed onto
  its boundary RGB channel. Polarity is cited per board from the reference
  manual's tri-color prose (Wayback-fetched, verify-or-omit): every board is
  transistor-inverted active-high except the common-anode Cmod A7/S7
  (active-low); the third-party Sword has no RM and gets no bank. The LED
  match floor is now clk + (mono LEDs **or** the RGB bank), which makes the
  RGB-only Cora Z7 / Eclypse Z7 natively targetable for the first time. New
  reference example `hdl/native/arty_rgb.vhd` (color wheel + `btn(0)` lamp
  test, per-channel duty capped at 50% per the RM's brightness advice).
- **RGB LEDs render as color-mixing pucks (U37, renderer half).** Each 3-pin
  RGB LED now draws as a single puck whose color is the per-channel γ-encoded
  mix of its three measured duty cycles — three phase-offset PWM compares
  sweep the full palette, (1,1,1) washes to white like the real part, and an
  off puck stays the theme's dark neutral. Hovering shows all three channel
  duties. The new `hdl/rgb_rainbow.vhd` example drives every site through
  switch-selected modes (rainbow rotate / static hue / RGB-cube scan / white
  breathe; any button forces full white), with a headless cocotb duty suite
  (`sim/test_rgb.py`) proving the channel relationships under GHDL and NVC.
  The preview status line now counts banks ("16 LEDs + 2 RGB"), and RGB item
  labels are compact (`RGB0`), fixing the label crowding.
- **RGB LEDs as boundary channels (U37, data + contract half).** Each 3-pin
  `rgb_led` component now contributes three bits to the `led` vector — mono
  LEDs first (JSON order), then `(r, g, b)` per RGB site — so a design can
  drive every physical LED channel. A new optional generic aims at them: declare
  `NUM_RGB_LEDS : natural := 0` and the simulator sets it to the board's RGB
  LED count at launch (`MONO = NUM_LEDS - 3*NUM_RGB_LEDS`;
  `led(MONO + 3*i + 0/1/2)` is site i's red/green/blue). The contract checker
  explains the channel math on width mismatches and rejects a `positive`
  declaration (boards without RGB LEDs pass 0). Until the RGB puck renderer
  lands, an RGB LED's widget lights at its brightest channel.
- **Nexys 4 / Nexys 4 DDR reclassified + cited green.** Their six flattened RGB
  channel entries (`LED16_R`-style, and the original Nexys 4's `RGB1_Red`
  naming family) are now two proper 3-pin `rgb_led` components, and the sixteen
  mono LEDs join the cited-green Digilent registry (Basic-I/O figure via the
  Wayback Machine) — resolving the deferral noted in the 0.17.0 cycle. The
  boundary stays 22 bits wide throughout.
- **Five new boards from the upstream re-sync (U37 groundwork).** All three
  board sources re-synced at upstream HEAD: Icepi Zero (amaranth), three
  Antmicro DDR5 test/tester boards and the CologneChip GMM-7550 module (litex),
  bringing the catalog to 283 boards. Nexys 4 / Nexys 4 DDR's six flattened RGB
  channel entries now carry their red/green/blue heuristic colors (their data
  predated the color pipeline).
- **Cited green LED colors for the Digilent family (U36, color registry).**
  Twenty board definitions across thirteen Digilent boards — Arty A7/S7/Z7,
  Basys 3, Cmod A7/S7, Genesys 2, Genesys ZU, Nexys A7, Nexys Video, USB104 A7,
  and Zybo/Zybo Z7 — now render their user LEDs in green (the physical color)
  instead of the theme default. Digilent does not encode the color in the LED
  name and states it in prose for only some boards, so each color is cited from
  that board's Reference Manual: a "Green LEDs" section or "four green LEDs" line
  where the text states it, otherwise the RM's GPIO / Basic-I/O schematic figure,
  which draws each user LED as a green diode symbol (all verified active-high).
  Sources were fetched via the Wayback Machine, since `digilent.com` is behind a
  Cloudflare challenge. `nexys_4` / `nexys_4_ddr` (whose two RGB LEDs are still
  flattened into the mono LED bank) and the RGB-only Cora Z7 / Eclypse Z7 are
  deferred to the RGB work; the non-Digilent "Sword" board has no citable source
  and keeps the theme fallback.

### Changed

- **`NUM_LEDS` grows on the 67 boards with RGB LEDs** (e.g. Arty A7 8 → 16),
  since it now counts boundary channels rather than components. An existing
  generic-contract design keeps working everywhere — RGB channels are ordinary
  anonymous `led` bits to it, so e.g. a walking counter now marches through the
  RGB channels too. This also restores the visible LED count on the three
  amaranth trio boards (UPduino v1, iCESugar, iCE40-UP5K-B-EVN) that dropped
  when their scalar trios were reclassified in the 0.17.0 cycle.

### Fixed

- **A native Digilent design now loads on every selector entry of the same
  physical board (U38).** The board list shows some boards more than once —
  "Arty A7-100" from both the digilent-xdc and amaranth sources, litex's
  "Digilent Arty" — but only the digilent-xdc entries carried the canonical
  convention, so a board-native file near-missed on the siblings with a
  confusing generic-contract error. The registry now transplants each
  digilent-xdc board's canonical block (including `leds_rgb`) onto its
  sibling files, commit-pinned provenance attached, with every target gated
  by its own resource-width cross-check; framework-derived polarity on those
  boards reconciles against the cited data.
- **Digilent conventions no longer advertise ports the boards don't have
  (U38).** The Nexys-family mono `leds` mapping claimed width 22 (16 real
  LEDs plus the six leaked RGB channel scalars), so a correct native
  `LED[15:0]` design was rejected as a near-miss; it is 16 now, with the
  channels in the new `leds_rgb` bank. Named-button boards (Basys 3, Nexys
  family, Nexys Video) advertised a `btn[n:0]` / `btnCpuReset[5:0]` vector
  that exists on no board — they now map the five directionals as the real
  `btnC`/`btnU`/`btnD`/`btnL`/`btnR` scalar ports. The CPU-reset pushbutton
  is deliberately outside that bank (it is active-low where the directionals
  are active-high; a native design declares it with a default) and its
  component is now named `button_reset`, numbered after the directional
  cluster, and marked inverted — matching amaranth's data for the same board.
- **No more time-zero metavalue warnings.** Every simulation start printed a
  burst of `NUMERIC_STD` "metavalue detected" warnings while cocotb's first
  switch/button deposits landed (loudest on designs whose logic wakes every
  clock, like `rgb_rainbow`). The wrapper's input ports now carry all-zero
  defaults, and both simulators suppress IEEE assertion noise **at time zero
  only** (GHDL `--asserts=disable-at-0`, NVC `--ieee-warnings=off-at-0`) — a
  design that produces metavalues after t=0 still warns normally.
- **Board-native polarity hints now tell the truth.** Three
  framework-convention fixes: the KCU116/ZCU216 button banks are no longer
  marked active-low (their `user_btn_n` is the *North* member of a directional
  c/n/s/w/e cluster, misread by the `_n` suffix rule); a bank whose ports
  disagree on polarity (GMM-7550's active-high `led_green` + active-low
  `led_red_n`, Nexys4-DDR's active-low reset button amid five active-high
  directionals) is no longer advertised at all, since the single `active_low`
  flag cannot represent it; and stale hint banks that the hardened litex
  classifier no longer stands behind (`rf_switches` RF path controls, the
  Siglent scope's `btn_frontpanel` SPI link, a scalar claim on the 3-wide
  `user_led2`) are dropped from the affected boards.
- **Re-syncs no longer churn sync stamps.** A board unchanged apart from its
  `source.sync_commit`/`sync_timestamp` keeps its on-disk bytes (and
  `_sync_metadata.json` follows the same rule), so a no-op re-sync is a zero
  diff and an upstream pin bump is a data-only diff — the same fix the
  port-convention registry got in 0.17.0, applied to the board files
  themselves.

## [0.17.0] - 2026-07-21

### Added

- **Exact PWM duty-cycle measurement (U9, engine half).** A PWM-driven LED has no
  meaningful instantaneous value, so sampling it once per frame reported whichever
  side of the pulse the sample happened to land on — the reason PWM designs looked
  broken. Duty is now *measured*: the generated `sim_wrapper` integrates every
  LED and 7-segment channel's on-time in VHDL, and the headless child differences
  two snapshots into the window's exact duty cycle, streamed as `led_duty` /
  `seg_duty`. No sampling, no aliasing, and no Python callbacks on the hot path.
  Verified against a fixture with known duty cycles under both GHDL and NVC, and
  exact past the 2.147 s mark where a naive `now / 1 ns` would overflow VHDL's
  32-bit INTEGER. Nothing renders differently yet — that is the U9b half.
- Measurement is a per-run policy via `FPGA_SIM_DUTY`: `full` (default), or
  `color` / `off`, which splice no integrator at all and emit a wrapper
  byte-identical to the pre-U9 one, so not measuring stays genuinely free.
  `FPGA_SIM_DUTY_ALGO` selects the integrator (`fix_ns_1p`, the default, or
  `fix_ns_pc`); both export the same accumulator contract and measure identically.
- **LED color and bank data model (U36, data half).** Board definitions can now
  record each LED's color, and the loader groups a board's LEDs into named banks
  (e.g. DE2-115's 18 red `LEDR` + 9 green `LEDG`). Colors are populated at sync
  time from LED-name heuristics (`led_r` → red, `led_g` → green, `led_o` → orange,
  the active-low `_n` marker ignored) via a new `color` field in the board schema;
  a board whose color is known only from a datasheet stays unset (theme fallback)
  until the cited color registry lands. A scalar `led_r`/`led_g`/`led_b` trio on a
  few boards (UPduino v1, iCESugar, iCE40-UP5K-B-EVN) is now recognized as the one
  RGB LED it is. Nothing renders differently yet — bank-clustered layout and
  per-LED color are the U36 rendering half.
- **Cited LED colors for the Terasic DE-series (U36, color registry).** Ten
  boards whose LEDs are physically colored but not named for it now render in
  color: DE0-CV, DE10-Lite, DE1-SoC, DE10-Standard, DE23-Lite and DE25-Standard
  (red), DE0 and DE0-Nano (green), and the two-color DE2-115 and VEEK-MT2 (18 red
  `LEDR` + 9 green `LEDG`). Each color is quoted from that board's own Terasic
  User Manual and recorded in a new cited registry (`docs/led_color_sources/`,
  mirroring the port-convention registry) — the `LEDR`/`LEDG` naming is a Terasic
  idiom, not a cross-vendor rule (DE0 is green), so no color is inferred from the
  port name. Colors are re-stamped on every board sync and by a standalone
  `scripts/sync_led_colors.py`, so a re-sync can't drop them, and a cited color
  outranks the LED-name heuristic. Boards with no verified source keep the theme
  default.

### Changed

- **LEDs and 7-segment digits now render at their measured brightness (U9).**
  A PWM-driven LED shows a real fade instead of snapping between fully lit and
  dark, and a display digit switching faster than the eye shows the honest dim
  blur it would produce on hardware — where a single sampled snapshot used to
  show whichever side of the pulse it landed on. Brightness follows a perceptual
  (gamma 2.2) ramp, so a 10%-duty LED reads as clearly lit rather than
  near-black, and the glow halo now takes the LED's own color at an alpha that
  tracks brightness instead of a fixed red. A wall-clock persistence-of-vision
  filter (τ = 0.1 s) smooths the display only; the duty itself stays exact.
  Hovering an LED shows its duty (`Duty 73.2%`) when it is not plainly on or off.
  **[PAUSE] holds brightness** rather than changing it: while paused the
  simulation step shrinks to 1 ns, so measuring across it would average over less
  than a clock period and snap every channel to 0% or 100% — pause is an
  observation control and must not alter what the board shows. A channel with
  no PWM level to hold — held duty exactly off or on — instead follows the live
  input, so a combinational switch → LED still responds under pause, while a
  mid-PWM channel keeps its exact measured level.
- **`hdl/blinky_pwm.vhd` re-tapped so its breathing is actually visible.** The
  envelope now comes from four bits lower in the counter, putting a full breath
  at ~8 wall-seconds on GHDL-mcode and ~1 on NVC, instead of the ~2 minutes the
  old tap needed at the simulator's sub-real-time throughput.
- **LED banks and per-LED colors now render (U36).** A board's LEDs group into
  labeled banks — DE2-115 shows its `LEDR` and `LEDG` as two separate labeled
  rows rather than one undifferentiated block — and each LED draws in its own
  color wherever the board records one (Black Ice's discrete blue/green/orange/red
  LEDs), tinting its dark lens to match and falling back to the theme color where
  unknown; RGB LEDs cluster on their own. The one-line board summary reflects the
  banks too (`18+9 LEDs`, `4 LEDs + 4 RGB`). The cited color registry that fills
  in colors the LED name doesn't encode is the separate Added entry above.

## [0.16.0] - 2026-07-18

### Added

- **Pick any installed simulator from the preview screen (U35b).** The
  `[SIM:…]` toggle now cycles every discovered simulator by its short label
  (`SIM: GHDL`, `SIM: GHDL-LLVM`, `SIM: GHDL-JIT`, `SIM: NVC`), and the choice
  is honored end-to-end: analysis, elaboration, and the simulation run all use
  the selected install's binary, and it persists across restarts (a new
  `simulator_path` session key, re-probed on launch with a safe fall-back to the
  PATH default if the binary has moved). Switching between two GHDL code
  generators re-analyzes automatically, since their compiled artifacts differ.
  `--sim` gains matching spellings — `ghdl-mcode` / `ghdl-llvm` / `ghdl-jit`
  select a code generator, and an absolute path selects a specific binary — via
  one resolver shared by the CLI and the launcher. The `--benchmark` header, the
  in-sim info strip, and the session log all record the backend label and path.

- **Simulator discovery + registration (U35a).** The app now recognizes every
  installed simulator as a distinct, truthfully-labeled choice — not just the
  `ghdl`/`nvc` engines but each GHDL code generator (mcode / LLVM / LLVM-JIT),
  which differ several-fold in speed. Two new headless CLI flags surface and
  manage them:
  - `fpga-sim --list-sims` prints every discovered/registered simulator with
    its label, backend, `--version` banner, and path.
  - `fpga-sim --add-sim PATH` registers a simulator binary in a non-standard
    location (probes it, then persists it to the session's new
    `extra_simulators` list); the `FPGA_SIM_EXTRA_SIMS` env var
    (`os.pathsep`-separated) adds paths for one-off runs.

  Discovery scans PATH (`ghdl`, `nvc`, and the `ghdl-mcode` / `ghdl-llvm` /
  `ghdl-llvm-jit` distro names), sibling-prefix installs under
  `/usr/local/ghdl-*`, and the registered extras, de-duplicating by real path.
  This layer is additive: the default launcher flow is unchanged until the
  selection UI lands (U35b).

### Fixed

- **GHDL's compiled backends (LLVM/GCC) now reject invalid designs at load
  time, like mcode does.** Those backends compile the wrapper without evaluating
  array bounds, so a width mismatch that mcode/llvm-jit catch during the
  validation step slipped through and only failed once the design ran. Analysis
  now runs the compiled `sim_wrapper` executable for zero simulated time to
  surface the `bound check failure` at load time, mapping it back to the
  offending port so the user gets the same actionable hint (e.g. "declare `led`
  with `NUM_LEDS`") on every backend.
- **GHDL top-level generics are now passed where GHDL documents them — after
  the unit name.** `run_cmd` emitted `-gNAME=VALUE` before the toplevel;
  mcode and llvm-jit tolerate that position, but the compiled llvm/gcc
  driver **silently ignores it**, so every AOT run simulated with default
  generics (25 MHz virtual clock instead of the board clock, default
  `COUNTER_BITS`/`NUM_*`). This also corrects the earlier compiled-backend
  benchmark readings, which the slow default clock had inflated ~2–4x.
- **No redundant virtual-clock deposit at simulation start.** The simulation
  screen used to re-send the wrapper's own default `clk_half_ns` when the child
  connected. That write is how a measured ~4x slowdown reached GHDL's LLVM
  backend: a VPI deposit on `clk_half_ns` — even with the value it already
  holds — permanently drops the compiled backend off its fast path, and the
  clock generator reads that signal every half-period. The screen now seeds its
  change-tracker from the wrapper's `CLK_HALF_NS_INIT` generic and sends `clk`
  only when the panel's value actually differs (first use of [-]/[+] still
  syncs, at the documented cost on compiled backends).
- **GHDL's compiled backends (LLVM/GCC) now work as drop-in `ghdl` binaries.**
  Simulation prep elaborates for GHDL too (previously NVC-only — mcode's `-r`
  re-elaborates in memory, but a compiled backend's `-r` runs the executable
  that `-e` emits), and both elaboration calls now run in the analysis workdir,
  so that executable lands where `-r` looks for it instead of littering the
  launcher's working directory. mcode / llvm-jit behavior is unchanged (their
  in-memory elaboration makes the extra `-e` a cheap structural re-check).
  Measured on GHDL 7.0.0-dev after the generics fix below: the LLVM backend runs
  blinky ~2.8× faster than mcode (0.012x vs 0.0043x real-time in
  `--benchmark --no-ui`).

### Internal

- **U35 closeout.** New non-required CI job runs the full + slow suites against a
  matrix of GHDL's compiled code generators (`ghdl-llvm` AOT + `ghdl-llvm-jit`,
  pinned `6.0.0-ubuntu24.04` release assets). `docs/install.md` gains a "Choosing
  a simulator" section (relative-speed table, which-to-install guidance, and the
  LLVM-backend build recipe); `docs/user_guide.md` echoes the `SIM:` toggle and
  `--list-sims` / `--add-sim`.
- Post-U34 audit cleanup: retired stale pre-single-window references — roadmap
  cards and file index re-pointed (`launch_simulation` → `start_simulation`, UI
  cards moved off the now-headless `sim_testbench` onto `ui/simulation_screen.py`,
  D16's display-in-sandbox and session-log open issues marked resolved-by-U34,
  benchmark baseline refreshed to the v0.15.0 series), removed the dead legacy
  `SimPanel.update()` (single-window uses `set_remote`), and fixed leftover
  "mirrors sim_testbench.py" comments from the U34 rename.

## [0.15.0] - 2026-07-17

### Added

- **Single-window simulation (U34).** The launcher now keeps its window open for the
  whole session: starting a simulation brings the previewed board alive in place while
  a headless GHDL/NVC child streams signal state over an IPC link — no second window is
  opened or closed. Closing the window (X) quits the app; **ESC** or **[■ Stop]**
  returns to the launcher screens. Measured throughput improves (GHDL +16–26%, NVC
  ×4.3) at a steady ~62 fps host UI.
- **`fpga-sim --benchmark --no-ui`.** A new benchmark mode that runs the simulator
  alone (headless child, no pygame) and reports its steps / sim rate / timer%,
  isolating simulator throughput from UI cost. The default `--benchmark` now measures
  the whole app — the real simulation screen rendering headless — so the number stays
  comparable to the historical baseline series.

### Changed

- **Stats panel G/D/I split.** With the simulator now in its own process, **G**
  (simulator step) is a share of the simulator's own loop while **D**raw / **I**dle are
  host-frame shares — so the three no longer necessarily total 100%.

### Fixed

- **No layout jump when a simulation starts (U34).** The board now stays exactly in
  place as the preview transitions to the running simulation: the simulation screen
  reserves the same bottom strip the preview's footer used (its own overlays live
  there), instead of letting the components spread into the freed space. The
  transition is pixel-stable at any window size, reduced or full screen.
- **Steady stats panel readout during simulation (U34).** The **Clk/frame** and
  **Eff. rate** figures no longer flicker between a real value and `0.0`. The headless
  simulator streams its progress in throttled bursts, so most host frames had no fresh
  sample and the per-frame delta read zero; throughput is now measured against
  wall-clock time between the samples that actually advance and smoothed, so the
  numbers are readable.
- **README / onboarding accuracy.** The "Try it" walkthrough now shows the correct
  order — **Load VHDL File** (pick the design) *then* **Start Simulation**, which is
  greyed until a file is loaded — instead of implying the reverse. Also names GTKWave /
  Surfer as the waveform viewers, notes that `fpga-sim` needs a graphical display (with
  the headless `pytest` / `--benchmark` alternatives), and corrects CONTRIBUTING's claim
  that `uv sync` installs runtime dependencies only (`uv` includes the `dev` group by
  default).

### Internal

- **Single-window architecture (U34).** Simulation runs as a headless GHDL/NVC + cocotb
  child (`sim/sim_testbench.py`, pygame-free) that streams state to the launcher over a
  new `sim_link` IPC transport (authenticated localhost socket);
  `sim_bridge.start_simulation()` returns a `SimChild` handle and `finish_waveform()`
  runs the post-run waveform tail. The old pygame-in-child testbench, the blocking
  `launch_simulation()`, and the `SimExit` exit-intent file channel are removed;
  `SimExit` now lives in `fpga_sim/ui/results.py`.
  See [`docs/architecture.md`](docs/architecture.md).

## [0.14.0] - 2026-07-16

### Added

- **Auto-derived board-native conventions for litex & amaranth boards (U32).**
  The litex and amaranth board syncs now emit a framework-derived
  `port_conventions` block for **241 of their 246 boards**, so a VHDL design
  written to a board's framework-native port names — litex `clk100` /
  `user_led` / `user_sw` / `user_btn`, amaranth `clk100` / `led` / `switch` /
  `button` — runs **board-native** on that board (unmodified, no `NUM_*`
  generics), extending the U21 experience previously limited to a few
  hand-authored Terasic boards to nearly the whole litex/amaranth fleet. The
  blocks are marked `framework-derived`; a vendor-authoritative convention
  added for a board later coexists with and takes precedence over the derived
  one. Boards whose LED bank is narrower than their full LED count (e.g. an Arty
  whose RGB LEDs sit alongside `user_led`) light the bank and leave the rest
  dark. A committed litex Arty example (`hdl/native/arty_litex.vhd`) simulates
  on both GHDL and NVC.
- **Board-native coverage for two more Digilent boards (U33).** The Digilent
  XDC parser now recognizes clock sections titled by frequency or `System` /
  `PL` (`100MHz Clock`, `12 MHz System Clock`, `PL System Clock`) and LED
  sections named `N LEDs`, not only the exact `Clock signal` / `LEDs` strings —
  while still rejecting a mezzanine/transceiver reference clock (an FMC card's
  GTP/MGT clock, not the FPGA fabric's). Regenerated from the same pinned
  upstream, this recovers the clock — and, for Cmod S7-25, four user LEDs the
  old parser silently dropped — that let **USB104 A7-100T** and **Cmod S7-25**
  run board-native. Three Zynq boards (Cora Z7-07S / Z7-10, Eclypse Z7) regain
  their clock but stay non-native pending RGB-LED-bank handling (#229).
- **Vendor-canonical board-native conventions for 4 more boards (U33 Wave 2).**
  Alchitry Au, Sipeed Tang Nano 9K, Icepi Zero, and Trellisboard gain
  vendor-canonical `port_conventions` — their real constraint-file port names
  (e.g. Tang Nano's Gowin `led` / `sys_clk` rather than the litex framework
  names) — so a design hand-written to a board's own names runs board-native on
  it. Populated from each board's official-repo constraint file via
  `scripts/sync_port_conventions.py`; Tang Nano 9K's active-low LEDs carry a
  cited polarity overlay, and the canonical blocks take precedence over the
  framework-derived ones (U32). Supporting fixes: the sync scripts'
  `resolve_commit_sha` now sends `GITHUB_TOKEN` / `GH_TOKEN` when set (the
  unauthenticated GitHub API rate limit was silently degrading pinned source
  URLs to branch URLs mid-wave), and two stale registry source URLs were
  repointed from a renamed `master` branch to `main` (#231).
- **Board-native partial conventions + Sipeed Tang Nano 20K (U33 Wave 3).** The
  port-convention generator's width cross-check now accepts a source bank
  *narrower* than the board — a board whose own constraint file wires up only
  some of its LEDs/buttons is a legitimate partial convention the native
  wrapper already adapts (zero-extending a short LED bank, feeding the low bits
  of a short input bank, exactly as it does for U32's framework banks); only a
  source *wider* than the board (claiming resources the board doesn't model)
  stays a mismatch. Populates **Sipeed Tang Nano 20K** — its source `leds[6]`
  covers the 6 plain LEDs and the board's 7th is an RGB — active-low via a
  cited overlay (#233).
- **OLED / 7-segment pins no longer counted as user LEDs (U33 Wave 4).** The litex
  and amaranth board parsers classified a resource as a user LED with a bare
  `"led" in name` substring test, which wrongly swept in `oled*` (OLED display
  buses) and `segled_*` (7-segment display lines) — both merely *contain* "led" —
  inflating the LED bank on seven boards. LED classification now requires "led" at a
  token boundary (start, or after `_`/`-`/a digit), so `m2led` (the M.2 status LED)
  and `led0` still count while `oled` and `segled` do not. Regenerated from the same
  pinned upstream, this corrects the user-LED count on **Genesys2** (amaranth +
  litex), **Kintex7-BaseC**, **Nexys Video**, and **ULX3S** (each had one phantom
  OLED "LED"), and on **Nexys4** (34→18) and **Numato Mimas A7** (20→8) — whose
  `segled_*` pins are now modeled as their real multiplexed 7-segment displays (8
  and 4 digits, common-anode active-low, matching the golden Nexys4-DDR model)
  rather than phantom LEDs. Buttons and switches are unaffected fleet-wide and no
  legitimate LED is dropped (#235).
- **Vendor-canonical conventions for Litefury & Nitefury II (U33 Wave 4).** The two RHS
  Research PCIe FPGA cards gain vendor-canonical `port_conventions` — `clk = pcie_clkin_p`,
  `leds = LED_A1`..`LED_A4` — a clk+LED *partial* interface (no switches/buttons, which the
  U31 native wrapper ties off) populated from their official sample-project XDC. Their LEDs
  are **active-low**, cited to the vendor's own sample HDL (`CodeBlinker.v`'s
  `localparam LED_ON = 1'b0`), which also revealed the amaranth-boards platform models these
  LEDs active-high — incorrect per the vendor's own blinker. ICEBreaker Bitsy, the other
  candidate considered, is intentionally left on its (correct) framework convention: its
  canonical bank would classify to the RGB breakout rather than the red+green primary (#237).
- **Port-convention source registry.** New maintainer-facing registry at
  `docs/port_convention_sources/` — one TOML per board family holding ranked,
  fetch-verified pointers to each board's canonical constraint/pin file (QSF,
  XDC, UCF, PCF, LPF, PDC, CST, CCF, …), with extracted port names, license
  notes, and honest `none-found` records. Covers the full board fleet across
  19 family files; `digilent.toml` is auto-generated from the existing sync
  pipeline's pinned upstream. Groundwork for **U21** (board-native VHDL): every
  future `port_conventions` block in `boards/*/*.json` traces to an
  authoritative source, and better sources later mean editing one registry row.
  The simulator does not read these files at runtime (#198)
- **U21 schema groundwork (Phase A0).** Extended `boards/schema/board.schema.json`
  ahead of the board-native VHDL convention matcher: `seg_port_mapping.style`
  gains `per_segment_scalars` / `scan` / `serial` alongside the existing
  `packed_vector` / `individual`; `scan` boards get a typed `digit_enable`
  strobe; `port_convention` gains a `source` provenance stamp
  (`url`/`retrieved`/`registry_board`) and a `naming`
  (`canonical`/`project-derived`) flag for data the upcoming A3 generator will
  populate from the port-convention registry; the already-used `leds_green`
  key (Terasic-style secondary LED bank) is now a typed `port_mapping` instead
  of an ad-hoc extra key. Schema-only — no board JSON changes; all 278 boards
  still validate (U21 arc, issue #200)
- **U21 re-sync preservation guard (Phase A1).** `scripts/sync_common.py`'s
  shared `write_outputs()` now folds `port_conventions` / `peripherals`
  forward from whatever board JSON is already on disk before writing, so
  re-running an upstream sync can never silently wipe hand-authored or
  U21-populated convention data. `port_conventions` merges per top-level
  sub-key (new overlays old): `sync_digilent_xdc.py`'s generated `digilent`
  key always wins, every other convention key survives untouched; a parser
  that generates no conventions at all (amaranth, litex) contributes an empty
  overlay, so existing data passes through unchanged. The merged result — not
  just the freshly generated content — is what gets schema-validated, so a
  corrupted on-disk block is caught rather than folded in silently. Boards
  with nothing to preserve are written byte-identical to today's output (no
  re-serialization), verified against a real amaranth-boards sync (79 boards,
  diff limited to the expected `sync_commit`/`sync_timestamp` refresh) and a
  real digilent-xdc sync with a hand-added sibling convention (survived
  intact). An existing board file that isn't valid JSON, or whose top level
  isn't an object, now fails with a clear error naming the file instead of a
  raw traceback (U21 arc, issue #201)
- **U21 constraint-dialect parsers (Phase A2).** New `scripts/port_convention_parsers/`
  package: one pure `parse(text) -> PortTable` module per constraint dialect
  (QSF, XDC, UCF, PCF, LPF, CST, CCF, BoardStore XML), plus a shared,
  dialect-agnostic `classify()` that buckets the parsed ports into a
  `port_convention`-shaped dict (clk/leds/switches/buttons/seven_seg) by
  name-shape alone — bracket-indexed vector widths, Digilent's
  compass-direction named buttons, and three 7-seg structures (per-digit,
  per-segment-scalars, shared-segment + digit-enable ⇒ scan) are all detected
  without any dialect-specific knowledge. Every gotcha the #198 registry
  research found in the wild is encoded as a fixture taken from a real,
  fetch-verified source: quoted vs. bare `PACKAGE_PIN` values in the same XDC
  file (Numato Mimas A7), Digilent's fully-commented master XDC convention,
  UCF's bracket/paren/angle-bracket vector syntax, PCF's `-nowarn` flag and
  `_N` active-low naming convention, LPF's `FREQUENCY PORT` clock statement,
  and BoardStore XML's valid-but-unusual `name ="X"` spacing. A golden test
  parses the real Digilent Basys3 master XDC and reproduces
  `boards/digilent-xdc/basys_3.json`'s existing clk/leds/switches/buttons
  convention — and, now that A0 added the `scan` style, correctly
  reclassifies its 7-segment display from the on-disk `packed_vector` to
  `scan` (a shared `seg` vector plus an `an` digit-enable, a distinction the
  pre-A0 `digilent_parser.py` had no schema support to express). Parsers are
  pure and network-free (U21 arc, issue #202)
- **U21 port_conventions generator + overlay (Phase A3).** New
  `scripts/sync_port_conventions.py`: turns a `docs/port_convention_sources/`
  registry row into a board JSON's `port_conventions.<maker-slug>` block —
  resolve the rank-1 source URL to a commit-pinned raw URL, fetch it (new
  `sync_common.fetch_url()`, with an on-disk cache), parse + classify it with
  A2's pipeline, layer any `overlay.toml` override on top, cross-check widths
  against that board's own already-known resource counts, and shallow-merge
  the result into every board JSON the row's `files` lists — independently
  per target file, since one registry row can point at more than one board
  JSON for the same physical board (discovered live: DE2-115's litex-derived
  file never captured its `LEDG` bank, so it now cleanly skips there while
  the hand-authored `custom/de2_115.json` still gets populated). A board only
  reaches a write if registry `status == "verified"`, its rank-1 source is
  `vendor-official`/`official-repo`, and it's listed in new
  `docs/port_convention_sources/waves.toml` (Wave 1's teaching-priority
  boards populated now; Wave 2 deliberately left for its own population
  phase rather than risk a mistranscribed name); `--board <name>` bypasses
  that trust gate for targeted testing/curation, never the width
  cross-check. New `docs/port_convention_sources/overlay.toml` holds cited
  facts no constraint file states (the canonical clock on a multi-clock
  board, signal polarity) — proven against two real, fetched Terasic
  sources: DE10-Standard and DE2-115 both reproduce Rick's existing
  hand-authored `boards/custom/` blocks field-for-field once overlaid, and a
  forced run against Digilent's Basys 3 reproduces `sync_digilent_xdc.py`'s
  output the same way A2's golden test already established.
  `classify()` gains `leds_green` detection (Terasic's secondary LED bank,
  e.g. DE2-115's `LEDG`), matched narrowly enough that it can never win the
  primary `leds` slot regardless of relative bank size (U21 arc, issue #203)
- **`port_mapping.names` (U21 schema follow-up).** `boards/schema/board.schema.json`'s
  `port_mapping` (used for `leds`/`switches`/`buttons`) gains an optional `names`
  array, symmetric with `seg_port_mapping`'s existing one. Closes a gap A2 found and
  deliberately left open (flagged in its PR body rather than reopening A0's
  already-merged schema unilaterally): boards whose LEDs/switches/buttons are
  distinct un-bracketed scalars sharing a common prefix (Nandland Go's
  `o_LED_1`..`o_LED_4`, a Wave-1 board) previously got no convention for that
  resource at all, since inventing a shared vector port name would describe
  something no real design declares. `classify()` now populates `names` for
  that shape instead of declining — real port names, not a fabrication —
  while two genuinely unrelated scalar names with no common prefix (GateMate's
  `FPGA_LED`/`JTAG_LED`) still correctly yield nothing (U21 arc)
- **`sync_port_conventions.py` trusts `boards/custom/` targets (U21 arc, pre-A4-Wave-1
  refinement).** The generator's row gate now skips its `kind` check (but not
  `status`/wave-membership) for any registry row whose `files[]` includes a
  `boards/custom/` target — that directory is where a human has already verified
  a board's port names against real vendor documentation, which is a stronger
  trust signal than the registry's `kind` field (a hosting-location fact, not an
  accuracy one). Confirmed empirically: DE10-Standard and DE2-115 now pass the
  real gate rather than needing `--board` to force them through, and A3's
  hand-authored regression test was updated to prove exactly that (U21 arc)
- **U21 `port_conventions` population — Wave 1 (Phase A4).** Three Terasic teaching boards —
  DE0-CV, DE1-SoC, DE0-Nano — gain generated `port_conventions.terasic` blocks (canonical
  `CLOCK_50` / `LEDR`|`LED` / `SW` / `KEY` / `HEX0..5` names, cited signal polarity, and
  commit-pinned source stamps). To reach them, `sync_port_conventions.py`'s row gate gains a
  second cited `kind` bypass alongside A3's `boards/custom/` one: a rank-1 registry source may
  be vouched `naming = "canonical"` with a `naming_cite`, because `kind` labels where a
  constraint file is *hosted*, not whether its port names are the vendor's canonical ones —
  Terasic's teaching-board QSFs in the wild are community-hosted course files that nonetheless
  use the manual's names. The vouch is per-source, requires a citation (uncited claims are
  ignored, fail-safe), and is still width-cross-checked against each board JSON. The remaining
  Wave-1 candidates (DE0, DE10-Lite, DE10-Nano, Nandland Go, RZ-EasyFPGA, Runber) stay listed
  but are held back with recorded reasons (see `docs/port_convention_sources/waves.toml` and the
  arc plan). Data-only for the runtime — conventions stay inert until Part B (U21 arc, issue #204)
- **U21 board-native conventions threaded into the runtime (Phase B1).** `BoardDef` now carries a
  `port_conventions` mapping: the runtime loader reads it from each board JSON (previously dropped
  as an unknown key), and `to_json`/`from_json` round-trip it, so a board's board-native VHDL port
  conventions ride along to the simulation subprocess via `FPGA_SIM_BOARD_JSON` (consumed
  launcher-side by the upcoming matcher/wrapper, so the subprocess carries them harmlessly).
  Threaded as the schema-shaped dict — a typed view is deferred to the matcher phase; a board with
  no conventions gets an empty mapping. Inert data until the convention matcher (B2) consumes it
  (U21 arc, issue #205)
- **U21 board-native convention matcher (Phase B2).** `check_vhdl_contract` now returns a frozen
  `ContractResult(ok, message, match)` instead of an `(ok, message)` tuple, and a new pure
  `match_convention()` recognizes a VHDL file that uses a board's *native* port names + fixed
  widths (e.g. DE10-Standard's `CLOCK_50` / `SW` / `KEY` / `LEDR` / `HEX0..5`) against the
  selected board's `port_conventions`. When a design fails the generic contract it is now checked
  against the board's conventions: a full match is reported with a precise message (naming the
  board and its native ports) and the `ConventionMatch` carried on the result, and a near-miss
  (≥2 roles matched) names the convention and lists what's missing/mis-sized. Detection only —
  `ok` stays False, because *running* a native design needs the B3 wrapper; accepting it before
  that exists would trade a clear contract rejection for a cryptic elaboration crash. Generic
  designs are entirely unaffected. Scope: the `individual` 7-seg style (the only one in canonical
  board data), optional secondary LED banks (`leds_green`), and scalar-port banks;
  `packed_vector` / `scan` / `serial` decline to the generic path / U22. Inert until the native
  wrapper (B3) turns it on (U21 arc, issue #206)
- **U21 DE10-Lite board-native rescue (A4 System-CD follow-up).** DE10-Lite now ships a canonical
  `port_conventions.terasic` block, so a board-native DE10-Lite design (`MAX10_CLK1_50` / `SW` /
  `KEY` / `LEDR` / `HEX0..5`) is recognized by the B2 matcher. Its verified community source uses
  vendor-canonical names for most ports but renames `LEDR`→`LED` and the clock→`Clk`;
  `scripts/sync_port_conventions.py`'s `apply_overlay` gains a cited resource-`name` override
  (alongside the existing `clk` / `active_low` overrides) that restores both to canonical, verified
  against the official Terasic DE10-Lite System CD v2.2.0 golden top (cite-not-copy: the fact plus a
  versioned file citation live in `overlay.toml`, never the copyrighted QSF). A third row-gate
  bypass, `_overlay_supplies_cited_canonical_names`, admits such a board — parallel to the
  `boards/custom/` and `naming = "canonical"` bypasses, all encoding that `kind` is a hosting-location
  label, not a port-name-accuracy one. Data-only for the board fleet; DE0 (needs an A2 `HEXn_D`/`_DP`
  classifier extension) and the candidate boards DE23-Lite / DE25-Standard / VEEK-MT2 remain for later
  System-CD-wave PRs (U21 arc)
- **U21 DE0 board-native rescue + split-DP 7-seg classifier (A4 System-CD follow-up).** DE0 (the
  original Cyclone III board, distinct from DE0-CV) now ships a canonical `port_conventions.terasic`
  block, so a board-native DE0 design (`CLOCK_50` / `SW` / `BUTTON` / `LEDG` / `HEX0_D`..`HEX3_D`) is
  recognized by the B2 matcher. Two additive `classify.py` fixes: (1) a split per-digit 7-seg branch
  reads `<prefix><n>_D[6:0]` segment vectors + companion `<prefix><n>_DP` scalars (an older Terasic
  style) as `individual` over the segment ports (the `_DP` decimal points are recognized but
  unmodeled — 7-bit, as on the bare-`HEXn` boards); (2) a green-only LED bank (DE0's `LEDG`, with no
  red `LEDR`) now populates the primary `leds` slot instead of `leds_green` (which stays reserved for
  a *secondary* green bank alongside a red one, e.g. DE2-115). DE0's names are vendor-canonical
  verbatim (golden-top-confirmed), so it takes the standard cited naming vouch plus a `clk` overlay
  (classify() otherwise mis-picks `GPIO0_CLKIN`). cite-not-copy. Data-only for the board fleet
  (U21 arc)
- **U21 board-native VHDL runs (Phase B3a — core).** A design written to a board's *own* port
  names and fixed widths (no `NUM_*` generics) now simulates unmodified: `check_vhdl_contract`
  returns `ok=True` for a full native match, and `_generate_wrapper` emits a *native* `sim_wrapper`
  that instantiates the design by its native names and adapts them to the simulator's
  `clk/sw/btn/led/seg` boundary — inverting active-low LEDs (`led <= not led_uut`) and buttons
  (`key_uut <= not btn`), and packing an `individual`-style 7-seg per digit into the display byte
  (decimal point off). The native wrapper carries the same entity/generics/top-ports/clock process
  as the generic one (so the run mechanics and the cocotb testbench are untouched) but bakes the
  board widths as its generic *defaults*, so the analysis-time default-generic elaboration lines up
  with the native fixed widths — no launch-path changes. The `ConventionMatch` from the contract
  check threads through `SessionState` → `analyze_vhdl` / `launch_simulation` → the wrapper, and a
  board-native run also exports `FPGA_SIM_NATIVE_CONVENTION` for the upcoming badge/session-log
  (B3b). Three example designs land under `hdl/native/` (DE10-Standard with active-high `LEDR`, DE0
  with split-DP `HEXn_D` + green `LEDG` + `BUTTON`, DE25-Standard with active-low `LEDR`), each
  analyzed end-to-end under **GHDL and NVC**; a standalone NVC run proves the active-low-LED
  inversion (`led == not ledr`). The auto-written GTKWave save file for a native run now preselects
  the design's *own* signals (`sim_wrapper.uut.<native>`) plus the board-logical `led`/`seg` so the
  inversion is visible, instead of the contract names. **Cross-board safety:** loading a native
  file against the wrong board either near-misses (different port names — e.g. a DE10-Standard file
  on a DE25 board differs on the clock name) or matches an electrically identical board; a
  data-invariant regression test asserts no cross-board full match ever silently flips polarity.
  Generic designs are entirely unaffected (U21 arc, issue #207)
- **U21 board-native run affordances (Phase B3b — UX).** When a board-native design runs, the
  simulator now says so. The top-left info strip tags the mode right after the filename —
  `(native: terasic)` in an accent color (a restrained visual "pop") for a native run, `(generic)`
  in the normal color otherwise — and the same tag appears in the window title. Pressing **S**
  (stats panel) shows a compact `board-native · active-low: LED, KEY, HEX` note in the INFO zone,
  spelling out which roles the board drives active-low (the detail behind the wrapper's polarity
  inversion); it's a single small-font line tucked below the existing rows, so the fixed-height
  panel doesn't grow and the board keeps its size. The analysis spinner reads "Analyzing
  board-native …" and the per-session log (`~/.fpga_simulator/sessions/`) gains `mode`
  (`generic`/`native`) and `convention` (the maker slug) fields. All of this is driven by the
  `FPGA_SIM_NATIVE_CONVENTION` metadata B3a already exports — no new detection logic (U21 arc,
  issue #207)
- **U21 board-native VHDL docs + arc closeout (Phase B4).** Documented the shipped feature and
  closed out the arc. `CLAUDE.md` gains a "Board-native designs" subsection — the
  simulates-the-*selected*-board / board-supplies-polarity / wrong-board-near-miss contract, plus
  the no-`COUNTER_BITS` "frozen-divider" gotcha (native designs tap mid counter bits so motion
  stays visible at sim speed) — and an `hdl/native/` file-table row. The roadmap U21 card is
  condensed to a shipped ✅ stub with the full record moved to `docs/roadmap_delivered.md`; the arc
  plan's status ledger and closeout checklist are completed and a lessons-learned section appended;
  and `docs/port_convention_sources/README.md` now documents how the A3 generator consumes the
  registry. Three follow-ups parked to the Icebox: global cross-board convention *ambiguity*
  detection (**P15**), Surfer waveform signal *preselection* (**P16**), and a board-native
  frozen-divider warning heuristic (**P17**). Docs only — no code change. Completes **U21** (U21
  arc, closes #207 and #208)
- **Board-native partial-interface support (U31).** A board-native design no longer has to declare
  the full clk + LEDs + switches + buttons interface — the matcher now requires only the roles the
  selected board's `port_conventions` block declares (clk + LEDs at minimum, switches/buttons
  matched only when the convention names them), generalizing the existing "7-seg required only when
  the board has a display" rule. So a design for a **switch-less** or **button-less** board (most
  FPGA boards have no switches) now simulates unmodified. The generated native wrapper ties off an
  absent input bank — the `sw`/`btn` boundary ports stay so the cocotb testbench is untouched, but
  are floored to one dummy bit and left unconnected to the design, mirroring the generic path's
  `NUM_* = max(1, count)` — and leaves absent output banks dark. A design that declares an *input*
  the convention lacks stays an honest near-miss (it would otherwise be an unbound port), while an
  extra *output* is left `open` (as the DE0 example already does for its decimal-point pins).
  Behavior on today's full-interface conventions is unchanged; this is the coverage lever that lets
  board-native mode reach the bulk of the fleet once the litex/amaranth conventions land (U32).
  `ConventionMatch.switches`/`.buttons` are now optional (#223, #226)

### Changed

- **Documentation restructure: three new focused guides under `docs/`.** Installation,
  day-to-day usage, and architecture now live in [`docs/install.md`](docs/install.md),
  [`docs/user_guide.md`](docs/user_guide.md), and [`docs/architecture.md`](docs/architecture.md)
  instead of one long README. `docs/install.md` collects the full GHDL/NVC install matrix
  (including from-source builds and the Windows/MSYS2 troubleshooting); `docs/user_guide.md`
  documents every screen and control plus the previously-undocumented board-native run cues
  (the "Board-native (maker)" analysis label, the stats-panel active-low note, and the
  session-log `mode`/`convention` fields), with the session/waveform settings broken into
  real subsections; `docs/architecture.md` absorbs the README's "How It Works" and
  CONTRIBUTING's "Architecture overview" and adds a "How board-native works" internals
  section. The README still carries its existing sections in this release (#242).
- **README rewritten around the new docs, plus a VHDL author's guide (`docs/writing_designs.md`).**
  The README is now a focused newcomer path — install one-liners, a step-by-step demo, a compilable
  entity snippet, a board-native example, and a features/docs index — that links the detailed guides
  rather than inlining everything. `docs/writing_designs.md` is the full design reference: the generic
  and 7-segment contracts, the `COUNTER_BITS` runtime override and clock semantics, the single-file
  embedded-CPU systems, and board-native designs documented properly (vendor-canonical vs
  framework-derived names, polarity, partial interfaces, and the near-miss message for a wrong-board
  file) (#243).
- **Boards whose only LEDs have no single declarable port no longer advertise a board-native
  convention (U32).** An RGB/RGBW LED exposes separate red/green/blue(/white) pins — there is no one
  `std_logic` port to drive — so a framework-derived `rgb_led` vector was fiction. Fifteen such boards
  (e.g. OrangeCrab, upduino_v3, quickfeather, the ECPIX-5 boards, Cora Z7, and a couple whose `led`
  resource is itself multi-pin) now ship no framework convention rather than a port that can't be
  wired. A board still runs board-native on its plain LEDs when it has any alongside the RGB ones;
  only boards with *nothing but* multi-pin LEDs are affected. Framework-derived board-native coverage
  is now **258/278** boards (#241).

### Fixed

- **Board-native mode accepts a one-LED board's natural scalar port (U21).** A design for a
  single-LED board (e.g. a TinyFPGA BX with just `led`) can now declare it as `led : out std_logic`
  — the natural spelling — instead of being forced to write `std_logic_vector(0 downto 0)`. A
  width-1 convention bank matches either form; the generated wrapper associates the scalar per
  element, and the `.gtkw` preselection uses the unranged signal path GHDL/NVC actually emit for a
  scalar. Previously the scalar spelling fell through to the misleading generic-contract "missing
  clk/sw/btn" error (#240).
- **Board-native mode allows extra input ports that carry a default (U21).** An input the board's
  convention doesn't map — e.g. `UART_RX : in std_logic := '1'` — no longer makes a design a
  near-miss when it has a default value, matching the generic contract's long-standing rule and the
  VHDL LRM (an unassociated `in` with a default is legal in both GHDL and NVC). A *default-less*
  unmapped input is still an honest near-miss, since it would otherwise be an unbound port (#240).
- **Clearer board-native near-miss message (U21).** A design that only partially matches a board's
  native interface now names the specific convention it is close to and points at `hdl/blinky.vhd`,
  dropping stale wording that implied the feature was unshipped. A `names[]` convention member
  declared as a vector (rather than a scalar) is now reported as a clean near-miss instead of failing
  later with a cryptic elaboration error (#240).
- **Board-native LED/switch/button polarity is now consistent between a board's vendor and
  framework conventions (U32).** For a board carrying both a cited vendor-canonical convention and
  an auto-derived framework one, the framework block's active-low/active-high polarity now defers to
  the canonical block when they describe the same bank — the physical truth wins, applied by the sync
  tooling so it survives re-syncs. This corrects four boards where they disagreed: DE0-CV (LEDR are
  active-high; the upstream amaranth `invert=True` is an apparent bug), Litefury and Nitefury II
  (LEDs active-low, per the vendor blinky), and Sipeed Tang Nano 9K (LEDs active-low) (#241).
- **OLED / 7-seg-backing pins are no longer miscounted as user LEDs in the constraint-file
  convention parser (U33).** The `classify` step used a bare `led` substring test, so `oled*` and
  `segled*` ports could inflate or hijack a board's LED bank; it now matches `led` only at a token
  boundary (`m2led` and `led0` still count), mirroring the hardening already in the litex/amaranth
  parsers. No shipped canonical block changes (#241).

## [0.13.0] - 2026-07-11

### Added

- **Waveform capture (U10).** The Settings dialog gains a **Waveform** row that
  cycles **off / VCD / FST**. When enabled, the simulation dumps a native
  waveform (GHDL `--vcd`/`--fst`; NVC `--wave` + `--format`) to a timestamped
  `~/.fpga_simulator/waveforms/<design>_<timestamp>.<ext>` — overridable with
  `FPGA_SIM_WAVEFORM_DIR` to keep captures in your own project tree — ready to
  open in GTKWave; successive runs accumulate so you can compare iterations. The file's path is printed when the
  run ends. Capture is a simulator run-command flag (independent of the cocotb
  interface) and is off by default, so the standard run and benchmarks are
  unaffected. Refines the reserved `waveform_enabled` session key into the
  tri-state `waveform` (#186, #187)
- **Auto GTKWave save file (U28).** When waveform capture is on, each run also
  writes a matching `<design>_<timestamp>.gtkw` beside the dump, so
  `gtkwave <file>.gtkw` opens preloaded with the top-level ports —
  clk / sw / btn / led (plus seg on 7-seg boards) — instead of an empty signal
  tree. The save file names its dump, so it loads the trace on its own; a
  crashed/empty run writes none (#189, #192)
- **Waveform env vars + auto-open (U29).** `FPGA_SIM_WAVEFORM=off|vcd|fst`
  enables capture without the Settings dialog (headless / CI). A new Settings
  **Auto-open** toggle — or `FPGA_SIM_WAVEFORM_OPEN=1` — launches a viewer on the
  dump after a run: the command comes from `FPGA_SIM_WAVEFORM_VIEWER`, a template
  with `{dump}` / `{gtkw}` placeholders (default `gtkwave {gtkw}`; `surfer {dump}`
  or a wrapper script work too), falling back to the OS default handler when the
  program isn't on `PATH`. The platform opener moved to a new
  `fpga_sim.platform_open` module, shared with the error dialog's [View Example]
  (#190, #193)
- **Waveform "include memories" depth (U30).** A new Settings **Memories** toggle
  — or `FPGA_SIM_WAVEFORM_MEMORIES=1` (env wins, for headless / CI) — captures
  nested arrays and memories in the waveform, so the embedded-core designs'
  RAM/ROM/registers appear in the trace instead of just the top-level ports. This
  drives NVC's `--dump-arrays`, which NVC needs because it omits nested arrays by
  default in every format (VCD and FST). GHDL's FST/GHW writers already include
  them, so the toggle is a no-op under GHDL — with the caveat that GHDL's VCD
  writer omits memories (with or without a flag), so choose FST to inspect one.
  Off by default, since arrays add significant dump size (#191, #196)

### Fixed

- **Settings gear icon.** The gear trigger in the board-preview header is now
  drawn as a proper cog — a body disc ringed by eight identical trapezoidal
  teeth with a see-through hub — instead of eight radial spokes whose diagonal
  tips rendered as jagged diamonds rather than teeth. The glyph is supersampled
  for clean anti-aliased edges and cached (#194)

## [0.12.0] - 2026-07-08

### Added

- **Component hover tooltips (U3).** Hovering an LED, switch, or button for
  ~400 ms shows a small tooltip with its net name, pin(s), and direction;
  moving the cursor away dismisses it. Works in both the board preview and the
  running simulation, and follows the active theme (#172, #184)
- **In-simulation navigation toolbar (U7).** The running simulation gains three
  buttons at the bottom-left — **[Back to Boards]**, **[Change VHDL]**, and
  **[Reload VHDL]** — so it is no longer a dead end reachable only by ESC.
  **[Reload VHDL]** re-validates and re-analyzes the current file (pick up edits
  you just made in your editor) and restarts the simulation without returning to
  the launcher; **[Change VHDL]** opens the file picker; **[Back to Boards]**
  returns to the selector. The buttons follow the active theme. Pressing
  **F1** or **?** during a simulation now opens the help overlay too (#175)
- **Error messages with contextual hints (U4).** The pre-simulation contract
  check now parses the design's toplevel entity and explains violations in
  terms of the selected board — e.g. *"Port 'led' is a fixed 16 bits wide,
  but DE10-Lite has 10 LEDs. The simulator sets NUM_LEDS=10 for this board —
  declare the port as `led : out std_logic_vector(NUM_LEDS - 1 downto 0)`"*.
  It also catches wrong port directions (which GHDL/NVC accept silently,
  yielding dead LEDs), missing required generics (previously a console-only
  warning followed by a cryptic `sim_wrapper.vhd` error), extra ports or
  generics without defaults, and `seg`-without-`NUM_SEGS` on 7-seg boards.
  GHDL/NVC analysis errors gain appended `Hint:` lines for the common
  failure modes, quoting the board's real resource counts. Error dialogs
  gain a **[View Example]** button (`V` key) that opens the
  board-appropriate bundled example design (#173, #181)
- **Theme system (U6).** Three selectable UI themes: the default **PCB Green**,
  **Dark** (graphite PCB, slate-blue accents), and **High Contrast** (pure
  black surfaces, white text and borders, yellow accents, saturated component
  states). The Settings dialog's Theme row — shipped disabled in 0.11.0 — is
  now enabled and applies the choice live; the persisted theme is restored at
  startup and carried into the simulation subprocess via `FPGA_SIM_THEME`.
  `generate-board-images` gains a `--theme` option. The default theme is
  pixel-identical to 0.11.0 (all 278 board PNGs byte-for-byte) (#174, #178)
- **Theme-aware board-image batch runs.** `generate-board-images --theme` now
  accepts a comma-separated list or `all` — a single theme keeps the flat
  output layout (byte-identical to before), several themes render into
  per-theme subdirectories with stable basenames — and a new `--list-themes`
  flag prints the selectable themes with their Settings-dialog labels (#179)

## [0.11.0] - 2026-07-06

### Added

- **Settings dialog + extended session persistence (U5).** A gear button in
  the board preview header opens a new Settings overlay (`ui/settings_dialog.py`)
  with three rows: the UI theme (cycles `THEME_NAMES`; disabled until U6 adds
  alternates), the remembered sim-speed with a [Reset], and the new
  recent-files list with a [Clear]. The session file now also persists the
  window size (restored at startup), the speed slider (seeded into the sim
  via `FPGA_SIM_SPEED` and written back at sim exit; benchmark/test runs
  never touch it), a `theme` name, reserved `metrics_enabled` /
  `waveform_enabled` toggles (for U19/U10), and `recent[]` — the last 10
  (board, VHDL) pairs for U18's picker section. All session writers now
  merge into the file instead of rewriting it, and the launcher saves on
  every board / simulator / VHDL change and at quit — not only at simulation
  launch — so a browsed-but-unrun file and its directory survive a restart
  (#124, #169)

### Changed

- **`main()`'s 264-line screen loop extracted into a `ScreenController` (D6b).**
  New `src/fpga_sim/controller.py` holds a `SessionState` dataclass (the VHDL /
  work-dir / simulator tuple plus the persisted selector preferences) and a
  `ScreenController` whose public transition methods (`on_board_selected`,
  `on_vhdl_loaded`, `on_simulate`, `on_back`) form an explicit state machine,
  dispatched by a `match` on the D6a `ScreenResult` enum; `__main__.main()` is
  now a thin driver and `_build_generics` moved to `controller.build_generics`.
  No behavior change; 33 new tests (#123, #168)

## [0.10.0] - 2026-07-03

### Added

- **README badge row + CI matrix note.** The README now shows a project-info
  badge trio (license, latest release, Python 3.10+) alongside the existing
  CI badge and a new tooling trio (ruff, mypy, uv), plus a one-line "tested
  on" summary of the CI matrix (Ubuntu + Windows × Python 3.10/3.12/3.13,
  plus GHDL/NVC simulator jobs) in place of per-OS badges, which GitHub
  Actions cannot express per-job (#159)
- **Embedded-core generated designs now carry their firmware source.** Above
  the ROM constant, every generated `hdl/*.vhd` embeds its firmware assembly
  listing verbatim as a `--` comment block, so the single file shows both the
  machine code and the program that produced it. `scripts/gen_embedded_core.py`
  also gains a `--prescaler-bits` generation-time override for the
  `PRESCALER_BITS` generic default (e.g. for a temporary faster-stepping
  capture build), and all 8 committed designs are regenerated (#161)
- **New capture scenarios + assets: `cpu_walk` and `dice`.** `sim/capture_frames.py`'s
  interactive-storyboard machinery is generalized into a `_Storyboard` base
  class shared by the snake, embedded-CPU walking-counter, and dice-roller
  demos. `scripts/capture_demo.py` gains `--prescaler-bits`, `--vhdl-label`,
  and `--png` (save a still frame instead of assembling a GIF). New assets:
  an interactive `mx65_walking_counter_demo.gif` for the README, an
  `mx65_dice_7seg.gif`, and an `mx65_hello_7seg.png`, all embedded in the
  guide/README (#162)
- **Annotated waveform for guide §15.** New `scripts/capture_waveform.py`
  simulates `mx65_hello_7seg` against an inline testbench, hand-parses the
  resulting VCD, and renders `docs/assets/mx65_hello_waveform.png` in a
  GTKWave-like visual idiom (black background, green traces, hexagonal bus
  lanes) with five annotations — POR release, reset-vector fetch, first
  opcode, the LED-on store, and the terminal spin loop — all located
  programmatically from the trace. Also (re)writes
  `docs/assets/mx65_hello_7seg.gtkw` so `gtkwave <vcd> <that file>` opens the
  identical view in real GTKWave (#163)

### Changed

- **README doc references are now links.** The `docs/embedded_core_system_guide.md`
  and `docs/embedded_core_improvement_plan.md` mentions in the README's
  embedded-CPU section are clickable relative links instead of plain
  backticked text (#159)
- **Embedded-core guide navigation.** `docs/embedded_core_system_guide.md` gains
  a table of contents, and all 61 `§N` cross-references and ~37 repo-file
  mentions are now clickable anchor/relative links; the misaligned §3 ASCII
  diagram is corrected (#160)
- **Fixed temporally-aliased embedded-CPU GIFs and the `demo.gif` loop seam.**
  The walking-counter GIFs were captured against a temporary
  `--prescaler-bits 14` variant build instead of the committed design's
  default, so the visible step rate is now readable (~6.4 steps/s) instead of
  aliased (~4 steps/frame). `demo.gif`'s storyboard now restores both `SW0`
  and `BTN0` at the end, so its loop seam is continuous in rate and
  direction. The three digit-count GIFs are renamed
  `cpu_walk_{2,4,6}digit.gif` → `mx65_walking_counter_{2,4,6}digit.gif` (#162)

## [0.9.0] - 2026-07-02

### Added

- **Embedded CPU core systems (6502 + Z80).** A design can now be a single
  self-contained `.vhd` that embeds a soft CPU core plus ROM, RAM, and a
  memory-mapped (or Z80 port-mapped) IO subsystem, with checked-in **firmware**
  producing the behavior instead of hand-written RTL. Six committed designs
  prove the skeleton is core-agnostic: the same walking counter runs on a 6502
  (vendored **mx65**) and a Z80 (vendored **T80**) across an interrupt ×
  IO-transport matrix — polled, fixed-vector IRQ, and Z80 IM 2 vectored;
  memory-mapped and Z80 port IO. The firmware reads the board's resource
  counts from IO config registers, so one design fits any board (proven across
  2/4/6-digit 7-seg boards). Each design is generated by
  `scripts/gen_embedded_core.py` from a vendored core + a `systems/*.toml`
  spec + an assembled firmware `.bin`; firmware sources are checked in as
  first-class docs (6502 `.s` for ca65/ld65, Z80 `.asm` for z88dk z80asm)
  alongside their binaries. All six pass a shared cocotb behavioral suite
  under both GHDL and NVC, and `docs/embedded_core_system_guide.md` documents
  the full architecture (#135)
- **Newcomer on-ramp: `hdl/mx65_hello_7seg.vhd`.** The smallest possible
  embedded-core design — a ~20-line 6502 firmware that lights LED 0, shows
  "0" on digit 0, and holds — committed as a runnable copy-and-start template
  (same memory map and generics as the walking counter). The README gains an
  "Embedded CPU systems" section and the guide a five-step "your first
  change" quickstart, so the feature is discoverable from the front door
  (#150)
- **Custom peripherals: `peripherals` spec axis + `hdl/mx65_dice_7seg.vhd`.**
  The generator's IO template gains four anchor points where a spec-selected
  peripheral splices in its own signals, read-mux arm, and clocked logic
  (empty by default — all pre-existing designs regenerate byte-identical).
  The worked example is a free-running 8-bit LFSR at `$E008`: each `btn(0)`
  press rolls a die, showing 1–6 on digit 0 and in binary on the LEDs. It is
  also the first design with deliberately different ROM (2 KB) and RAM (1 KB)
  sizes, proving the decoupled memory map at runtime (#152)
- **`hdl/stopwatch_7seg.vhd` — hand-written interactive stopwatch.** `btn(0)`
  starts/stops, `btn(1)` resets (without changing the running state), each
  active switch doubles the count rate, and `led(0)` shows the running state.
  Written in `counter_7seg.vhd`'s commented teaching style as the RTL half of
  the repo's "same behavior, hardware vs software" teaching pair with the
  embedded-core designs (#154)
- **Embedded-core maintainer tooling.** New `scripts/regen_embedded_cores.py`
  checks every committed generated design against its spec
  (`OK`/`DIFFERS`/`MISSING`, nonzero exit on drift), regenerates drifted files
  with `--write`, and reassembles every firmware with its pinned dev-time
  toolchain via `--assemble` — never writing a `.bin`; that stays a deliberate
  manual act. Reassembly-guard tests prove each checked-in binary reproduces
  from its source with both toolchains. `systems/*.toml` specs are now
  validated eagerly — memory-map rules (power-of-two sizes, base alignment,
  overlap, in-range placement), unknown-key rejection at every level, and a
  ROM-fit check — so a wrong spec fails at the generator with a clear message
  naming the offending region or key instead of a confusing late VHDL error.
  `gen_embedded_core.py`'s `--cpu`/`--rom`/`--out` are now inferred from
  `--system` (explicit flags still override) (#142, #144)
- Board-sync scripts now validate every generated board against
  `boards/schema/board.schema.json` before writing. Validation happens in the
  shared `write_outputs()` chokepoint, so all sources (and any future one) are
  covered; an invalid board aborts the sync with no partial output, and
  `--dry-run` doubles as a schema check. Catches parser regressions at
  generation time instead of later in the test suite.

### Changed

- Tightened the board JSON schema: the board object and the `clock_object`,
  `component`, `seven_seg`, and `source` definitions now set
  `additionalProperties: false`, so a misspelled field (e.g. `default_clk_hz`
  for `default_clock_hz`) is rejected instead of silently ignored. All 278
  boards already conform. The explicitly future-facing sections — `peripherals`
  (intentionally free-form) and the `port_conventions` subtree (shape still
  settling) — remain open.

### Fixed

- **Switch-driven speed-up in four bundled demo designs quadrupled the rate
  instead of doubling it.** `walking_counter_7seg.vhd`, `blinky_walking.vhd`,
  `blinky_counter.vhd`, and `snake_7seg.vhd` all computed the switch-driven
  step-index as `base - n * 2` (`n` = active-switch count), which halves the
  step period *twice* per switch — every header/inline comment in these files
  says "doubles" (#133). Changed to `base - n` so the code matches its own
  docs. `sim/capture_frames.py`, which mirrors `snake_7seg`'s timing in Python
  to pace the README demo-GIF capture, was updated to match or it would have
  desynced from the corrected hardware.

## [0.8.0] - 2026-06-26

### Added

- **Analysis spinner.** Loading a VHDL file (and re-checking it before a run)
  used to freeze the window for several seconds while the simulator analyzed
  and elaborated the design, with no feedback. There is now a centered
  "Analyzing &lt;file&gt;…" overlay with a rotating spinner that animates while
  the work runs on a background thread, so the app stays responsive and clearly
  shows it is busy. The overlay disappears when analysis succeeds or fails.

### Changed

- **Simulator backends now share one base class (internal refactor).**
  `_SimBackend` became an abstract base class instead of a `Protocol`: the four
  discovery helpers (`find` / `available` / `lib_dir` / `sim_bin_lib`) are
  defined once on the ABC as classmethods keyed on each backend's `NAME`, so
  `_GHDLBackend` / `_NVCBackend` now override only `NAME` plus the four
  per-simulator command builders. Removes ~19 lines of duplicated code in
  `sim_bridge.py` and clears the way for a future third backend. No behavior
  change.
- **Launcher screens return typed results instead of strings (internal
  refactor).** `FPGABoard.run()` and `ErrorDialog.run()` previously returned
  bare strings (`"simulate"` / `"load_vhdl"` / `"back"` / `"quit"`, and
  `"retry"` / `"back"`); they now return `ScreenResult` / `DialogResult` enums
  (new `fpga_sim/ui/results.py`), so the main loop dispatches on members that
  mypy type-checks rather than typo-prone literals. Groundwork for the
  forthcoming `ScreenController` extraction. No behavior change.

### Fixed

- **NVC no longer aborts on large designs with a cryptic out-of-memory error.**
  NVC's global heap defaults to 16 MB, which deep / many-instance designs
  exhausted mid-elaboration (`** Fatal: (init): out of memory … increase with
  the -H option`). The NVC backend now passes `-H 512m` on elaboration and run,
  raising the cap — it is a ceiling the heap grows into on demand, not an
  up-front reservation, so small designs are unaffected (measured peak RSS for
  a trivial design is within ~1 MB of the default). In testing this lifted the
  practical ceiling several-fold (a synthetic 64-hart multi-core that previously
  failed now elaborates cleanly); designs with hundreds of instances may
  additionally need NVC's `-M` design-unit-heap option.

## [0.7.0] - 2026-06-25

### Added

- **Board selector polish:** an always-visible scrollbar when the board list
  overflows the window, and each row now shows its definition **source**
  (litex-boards / amaranth-boards / digilent-xdc / custom) as a dim right-aligned
  tag — previously the source appeared only on names that collide across sources.
- **Visual README** — the project page now opens with two animated GIFs: an
  *interactive* live simulation (`hdl/snake_7seg.vhd` on the DE10-Lite — a faux
  cursor taps BTN0 / BTN1 / SW0 with cause→effect captions over a persistent
  "live VHDL simulation · board · running file" strip, driving the real DUT) and
  the board selector filtering its 278 boards down by component and vendor with a
  cursor clicking each chip. Both are reproducible
  via new maintainer tools `scripts/capture_demo.py` and
  `scripts/capture_selector.py` (shared helpers in `scripts/capture_common.py`;
  cocotb capture testbench in `sim/capture_frames.py`); Pillow was added to the
  `dev` group.
- **6 new boards** synced from upstream (272 → 278 loadable): amaranth Cora
  Z7-07S / Cora Z7-10; litex Adiuvo Forgix, Altera Agilex5e 065B Premium DevKit,
  Brisbanesilicon BRS-100, Trenz TEL0025. Each headless-spot-checked on NVC.
- **Parser unit tests** for litex and digilent (`tests/test_litex_parser.py`,
  `tests/test_digilent_parser.py`), closing the coverage gap on the two
  previously-untested parsers (~70% of the board catalog).

### Changed

- **Decoupled the amaranth-boards sync from the runtime board loader.** The
  mock-exec parser that turns upstream amaranth `.py` board files into
  `BoardDef`s moved out of `src/fpga_sim/board_loader.py` into a dedicated
  `scripts/amaranth_parser.py`, and `scripts/sync_boards.py` was renamed to
  `scripts/sync_amaranth_boards.py` (parallel to `sync_litex_boards.py` /
  `sync_digilent_xdc.py`). `board_loader.py` is now a pure JSON runtime loader
  (804 → 241 lines); generated board JSON is byte-for-byte unchanged.
- **Modularized the litex and digilent sync scripts** (parallel to the amaranth
  split): the parsers moved into dedicated `scripts/litex_parser.py` /
  `scripts/digilent_parser.py`; the `sync_*.py` scripts are now thin
  download/output/CLI wrappers. Generated board JSON is byte-for-byte unchanged.
- **Extracted shared sync scaffolding** into `scripts/sync_common.py` (download,
  ref resolution, filesystem-safe naming, JSON/metadata output) used by all three
  `sync_*.py` scripts; also gives the digilent script the filename-collision dedup
  it previously lacked. Output byte-for-byte unchanged.

### Removed

- Dead pre-JSON discovery fallbacks in `board_loader.py`
  (`_discover_boards_legacy` and the amaranth-boards submodule path),
  unreachable since board definitions moved to JSON.

## [0.6.0] - 2026-06-22

### Added

- **In-app help overlay** — a Help / About modal reachable from every
  launcher screen via **F1**, **?**, or a **(?)** button (board-selector
  header and preview corner). Shows a 4-step workflow, a keyboard-shortcut
  legend (rendered from a single source of truth), and the VHDL
  design-contract summary; dismiss with Esc / F1 / ?, the Close button, or a
  click outside. Resizing the window while it is open re-scales the screen
  beneath on close (U1)
- **Keyboard navigation** in the board selector and VHDL file picker —
  **↑ / ↓** and **Page Up / Page Down** move the highlight and **Enter**
  selects; on the selector, **Enter** also drives the sort dropdown when it is
  open (U13)
- **Board selector filtering & sort** — filter chips (Has LEDs / Switches /
  Buttons / 7-seg, plus per-vendor chips with an "Other" group) that compose
  with the text filter, a sort control with 7 modes (Name, Vendor, LEDs,
  Switches, Buttons, 7-seg, Total), an active-filter count ("N of 272 boards"),
  and session persistence of all filter/sort state (U0)
- **R key** resets all switches off and releases any held buttons; works
  in both the board preview screen and during live simulation. Inputs
  only — the design's internal state (counters, registers) is unaffected
  (U11)
- **Five new boards** in `boards/custom/`: **DE2-115** (Intel Cyclone IV E
  — 27 LEDs, 18 switches, 4 buttons, 8-digit 7-seg), **VEEK-MT2** (the
  DE2-115's EP4CE115 base on the VEEK-MT2 carrier), **DE23-Lite** (Intel
  Agilex 3 — 10 LEDs, 10 switches, 4 buttons, 6-digit 7-seg),
  **DE25-Standard** (Intel Agilex 5, same layout as DE23-Lite), and
  **VEEK-MT-SoCKit** (Intel Cyclone V SX — 4 LEDs, 4 switches, 4 buttons)
- Python 3.13 added to the CI test matrix

### Changed

- Unified the two VHDL wrapper templates (`sim_wrapper_template.vhd` and
  the deleted `sim_wrapper_7seg_template.vhd`) into a single template with
  conditional placeholders that `_generate_wrapper()` splices in when the
  board and design both use 7-seg. Removes ~73 lines and unblocks U21
  (board-native VHDL) and U22 (7-seg physical mux) (D1)
- **Board summary format** in the board selector is now compact:
  `"4 LEDs · 2 BTN · 4 SW · 4-digit 7-seg"` (middle-dot separator,
  abbreviated `BTN`/`SW`) instead of `"4 LEDs, 2 buttons, 4 switches,
  4-digit 7-seg"` (U12)
- Internal: simulator backend identifiers are now typed with a
  `Simulator = Literal["ghdl", "nvc"]` alias (threaded through `sim_bridge`,
  `session_config`, `__main__`, and `FPGABoard`) so mypy rejects typos like
  `_backend("gdhl")`; no behavior change (D9)
- Internal: extracted a shared `ui/widgets/button.py` (`ButtonStyle` +
  `draw_button`) and routed all four open-coded button sites through it — the
  board-preview footer, the error dialog, the simulation-speed panel's clock
  steppers, and the sim Stop/Pause overlay. Removes the per-site styling drift
  (each had hand-rolled hover/border/radius); the clock steppers now show hover
  feedback. No other visual change (D4)
- Tooling: added [rumdl](https://github.com/rvben/rumdl) as a Markdown linter —
  wired into the pre-commit hooks and the CI lint job, configured under
  `[tool.rumdl]` (MD013 line-length and MD036 emphasis-as-heading disabled), and
  applied a one-time `rumdl fmt` pass across the repo's Markdown
- Tooling: ruff and ruff-format now run as local pre-commit hooks (via
  `uv run`), like mypy and rumdl, so they use the `uv.lock`-pinned ruff rather
  than a separate `astral-sh/ruff-pre-commit` `rev:`. Removes silent drift
  between the pre-commit ruff and the version CI / `uv run` use
- Internal: documented `board_loader.py`'s exec-in-mock-namespace strategy
  and added docstrings to the eight mock classes and the resource helpers
  (D11)
- Tooling: the test suite now runs in randomized order via `pytest-randomly`
  to surface inter-test state leakage

### Fixed

- **litex-boards sync** selected the wrong platform class for non-Xilinx
  boards. The corrected re-sync updates ~148 board definitions and adds 16
  more litex boards (Colorlight, OrangeCrab, ButterStick, Logicbone,
  Machdyne, QMTech, etc.). Combined with the five new custom boards above,
  the catalog is now 275 definitions (272 loadable) across four sources
  (#67)

## [0.5.0] - 2026-05-25

### Added

- **litex-boards sync** — `scripts/sync_litex_boards.py` downloads and converts
  board definitions from [litex-hub/litex-boards](https://github.com/litex-hub/litex-boards),
  adding ~147 boards across Xilinx, Intel, Lattice, Gowin, Efinix, and CologneChip
- **Digilent XDC sync** — `scripts/sync_digilent_xdc.py` parses Digilent master XDC
  constraint files from [Digilent/digilent-xdc](https://github.com/Digilent/digilent-xdc),
  adding ~26 boards (Basys 3, Nexys A7, Arty, Zybo, etc.) with auto-generated
  `port_conventions` for future board-native VHDL mode (U21)
- 7-segment display detection in both new sources (multiplexed and non-multiplexed)
- Board count increased from ~80 to ~250 across four sources

### Changed

- Board selector now shows boards from all four sources: `amaranth-boards`,
  `litex-boards`, `digilent-xdc`, and `custom`
- Test `test_arty_a7_found` updated to allow multi-source board matches

## [0.4.0] - 2026-05-25

### Changed

- Migrated board definitions from amaranth-boards git submodule to self-contained
  JSON files in `boards/` — no submodule initialization required
- Board loader discovers JSON sources automatically; each subdirectory under
  `boards/` is an independent source (`amaranth-boards/`, `custom/`, etc.)
- Multiple sources may define the same board; all definitions are shown in the
  board selector with source annotations when names collide
- Session persistence now tracks board source for disambiguation

### Added

- `boards/schema/board.schema.json` — JSON Schema for board definition validation
- `boards/custom/de10_standard.json` — Terasic DE10-Standard (Cyclone V SX SoC,
  10 LEDs, 4 buttons, 10 switches, 6-digit 7-seg); includes `peripherals` and
  `port_conventions` sections for future use
- `scripts/sync_boards.py` — downloads and converts board definitions from the
  amaranth-boards GitHub repository without requiring a local clone
- Support for richer clock format in JSON (objects with name, Hz, pin, is_default)
- `jsonschema` added to dev dependencies for CI validation

### Removed

- `amaranth-boards/` git submodule (replaced by `boards/amaranth-boards/` JSON files)

### Security

- Hardened CI workflow: pinned actions to commit SHAs, added `permissions` blocks,
  restricted token scopes

## [0.3.1] - 2026-05-19

### Changed

- Unified `_NVCBackend.run_cmd` signature with `_GHDLBackend` (`generics` parameter
  added, ignored at runtime since NVC bakes them in at elaboration); introduced
  `_SimBackend` Protocol; removed the two remaining `# type: ignore[call-arg]`
  suppressions from `launch_simulation()` (closes #30)

## [0.3.0] - 2026-05-19

### Added

- 7-segment display support: 8 boards (DE0, DE0-CV, DE1-SoC, DE10-Lite, Nandland-Go,
  Nexys4-DDR, RZ-EasyFPGA-A2/2, StepMXO2); Mercury excluded (display behind extension
  resource list, not in `resources`)
- `SevenSegDef` dataclass: `num_digits`, `has_dp`, `is_multiplexed`, `inverted`,
  `select_inverted`; round-trips through `BoardDef` JSON
- `SevenSeg` pygame widget: amber polygon segments, scales from 24 px to any size
- `FPGABoard` horizontal split layout: FPGA chip (55 %) + 7-seg panel (45 %) in top section
- `FPGABoard.set_seg(index, bits8)` method for cocotb readback
- `sim_wrapper_7seg_template.vhd`: 7-seg wrapper with `NUM_SEGS` generic and `seg` port
- `counter_7seg.vhd`: hex digit counter, all 8 boards
- `snake_7seg.vhd`: single segment crawls figure-8 across all digits; bouncing LED + decimal point
- `walking_counter_7seg.vhd`: bouncing LED with decimal BCD counter on 7-seg digits
- SVG board previews include 7-seg digit outlines (all-OFF ghost segments)
- VHDL contract checker enforces `seg` port presence/absence based on board type

### Changed

- Upgraded ruff 0.15.12 → 0.15.13, mypy 1.20.2 → 2.1.0, pre-commit 4.5.1 → 4.6.0
- amaranth-boards submodule advanced to include Tang Mega 138k Pro Dock

## [0.2.0] - 2026-04-03

### Added

- Windows support: NVC simulator works via MSYS2; auto-detect Python DLL with `cocotb-config` (#52)
- CI: Windows test matrix (pure-Python + GHDL) (#54)
- CI: Linux GHDL and NVC full-suite jobs (#55)

### Changed

- Migrated to `src/` layout (`fpga_sim` package under `src/`) (#56)
- Improved README accuracy: board count, NVC install, VPI/VHPI details (#49)
- Corrected docs: NVC is available on Windows via MSYS2 (#53)

### Fixed

- Bumped Pygments 2.19.2 → 2.20.0 to resolve CVE-2026-4539 (#51)

## [0.1.0] - 2026-03-30

- Initial release

[Unreleased]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.24.0...HEAD
[0.24.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.23.0...v0.24.0
[0.23.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.22.0...v0.23.0
[0.22.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.21.0...v0.22.0
[0.21.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.20.0...v0.21.0
[0.20.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.19.0...v0.20.0
[0.19.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.18.0...v0.19.0
[0.18.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.17.0...v0.18.0
[0.17.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.16.0...v0.17.0
[0.16.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.15.0...v0.16.0
[0.15.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.14.0...v0.15.0
[0.14.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.13.0...v0.14.0
[0.13.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.12.0...v0.13.0
[0.12.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.11.0...v0.12.0
[0.11.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.7.0...v0.8.0
[0.7.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.3.1...v0.4.0
[0.3.1]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Machai-Kydoimos/fpga-board-sim/releases/tag/v0.1.0
