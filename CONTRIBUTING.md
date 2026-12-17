# Contributing

Thank you for contributing to the FPGA Simulator. This document covers
everything a developer needs beyond the user-facing [README](README.md).

---

## Finding something to work on

The backlog uses a lightweight **hybrid** model — a strategy document plus
GitHub issues for the sprint in progress:

1. **Start at the open milestone.** Browse the
   [open issues](https://github.com/Machai-Kydoimos/fpga-board-sim/issues) in the
   current `vX.Y.0`
   [milestone](https://github.com/Machai-Kydoimos/fpga-board-sim/milestones), or
   filter by the
   `good first issue` / `help wanted` / `enhancement` labels. These are the tasks
   queued for the active sprint — pick one that isn't blocked by another.
2. **Read the matching roadmap card for context.** Each issue title carries a
   roadmap ID (e.g. `U5`, `D6b`). Open
   [`docs/improvement_roadmap.md`](docs/improvement_roadmap.md) and find that card
   for the rationale, the files it touches, the effort estimate, the *done-when*
   acceptance criterion, and any ⚠ carried-forward gotchas.
3. **Nothing queued in the milestone?** The roadmap is the source of truth for
   what comes next: read its **Suggested merge order** and **dependency graph**,
   pick the next unblocked item, and open an issue for it (titled by its roadmap
   ID). Completed work is summarized in
   [`docs/roadmap_delivered.md`](docs/roadmap_delivered.md).

The roadmap's **Icebox** holds parked, deferred-on-trigger items — don't start
one unless its listed trigger condition has been met. Found something that isn't
on the roadmap (a bug, a rough edge)? Open an issue, or for a trivial fix go
straight to a PR.

---

## Development setup

```bash
# Clone the repository
git clone https://github.com/Machai-Kydoimos/fpga-board-sim.git
cd fpga-board-sim

# Install runtime + dev dependencies (pytest, ruff, mypy, pre-commit)
uv sync --group dev

# Install the pre-commit hooks (runs ruff, mypy, rumdl, actionlint on every commit)
uv run pre-commit install
```

> **`--group dev` is required, not decorative.** This project sets
> `[tool.uv] default-groups = []`, so plain `uv sync` — what the README tells a
> *student* to run — installs the three runtime dependencies and nothing else.
> Once you have synced as above, `uv run pytest` / `ruff` / `mypy` keep
> working, because `uv run` installs what the default groups need and never
> removes what is already there — but it never *upgrades* the dev tools either,
> since `dev` is not a group it syncs. So run `uv sync --group dev` again after a pull that changes
> `uv.lock`, or a hand-run `uv run ruff` lints with an older version than CI.
> The pre-commit hooks do this for you: each one calls `uv run --group dev`,
> which syncs the dev group before the tool runs.
>
> If you do sync without it, `uv run pytest` fails in a confusing way rather than
> an obvious one — uv falls back to an ephemeral pytest that prints a version
> happily and then cannot import `fpga_sim`. `uv sync --group dev` fixes it.

### Windows notes for contributors

Two supported environments — pick one and use it consistently:

#### Path 1: Native Windows (PowerShell + winget) — recommended for most contributors

- Use **PowerShell 7+** (not Command Prompt; PS 5.1 lacks `&&`).
  Install from [aka.ms/powershell](https://aka.ms/powershell) if needed.
- Install uv with `winget install --id=astral-sh.uv -e` if you haven't already.
- GHDL must be on your `PATH` before running the test suite — see the
  [Troubleshooting section in docs/install.md](docs/install.md#windows-ghdl-not-on-path-after-winget-install).
- NVC is available via `winget install NickGasson.NVC`, but its cocotb VHPI
  integration has **not been verified** on Windows. If NVC is installed,
  NVC-related tests may run instead of skipping — confirm they pass or note
  the gap in your PR. If NVC is absent, those tests skip automatically
  (`SKIPPED (NVC is not installed)`) which is expected and does not block a merge.
- `src/fpga_sim/sim_runner.py` owns all Windows-specific environment setup (PATH, PYTHONHOME, DLL
  discovery). If you add simulator support or change how the subprocess env is built,
  test it on Windows or note the gap in your PR.

#### Path 2: MSYS2 (UCRT64 shell) — best for NVC or a Linux-like dev experience

MSYS2 gives an environment nearly identical to Linux. Follow the
[Windows: MSYS2 alternative](docs/install.md#windows-msys2-alternative) section in
docs/install.md to install MSYS2, GHDL, NVC, uv, and Python inside the UCRT64 shell.

Once set up, all contributor commands below work unchanged (run them in the UCRT64
shell, not PowerShell). `&&` chaining works natively in bash.

> Tools installed in MSYS2 are not visible to PowerShell and vice versa — choose
> one environment for your dev work and don't mix them.

---

## Running quality checks

All of these must pass before a PR is merged. The pre-commit hooks enforce all
of them except pytest automatically; run them manually at any time:

```bash
uv run ruff check .        # linter — must report 0 errors
uv run ruff format --check . # formatter check (ruff format . to auto-fix)
uv run mypy .              # type checker — must report 0 errors
uv run rumdl check --deny-config-warnings .  # Markdown linter (add --fix to auto-fix)
uv run actionlint          # GitHub Actions workflow linter (incl. shellcheck)
uv run python scripts/check_encoding.py $(git ls-files '*.py')   # explicit encoding=
uv run python scripts/check_registry_schema.py                   # registry TOMLs
uv run pytest              # test suite — all fast tests must pass (no display needed)
```

The last three are cheap (~0.2s each) and cover ground the linters do not.
`check_encoding.py` finds implicit-encoding sites ruff can't type-infer (see
[Spelling and text encoding](#spelling-and-text-encoding)), and
`check_registry_schema.py` validates the citation registries — which no
ruff/mypy/rumdl hook touches, since all three are scoped to Python or Markdown
and the registries are TOML.

`actionlint` closes the same kind of gap for `.github/workflows/`, which had no
gate at all for the same reason: every hook is scoped to python/pyi/markdown/toml
and rumdl additionally excludes `.github`, so editing `ci.yml` ran *zero* hooks.
It is Actions-aware rather than a generic YAML linter — it runs shellcheck over
`run:` blocks (the workflow does curl + sha256 verification, tar extraction, and
PATH surgery), validates `uses:` refs, and reports duplicate keys, which are
*valid* YAML that silently keeps the last value.

Running them all at once:

```bash
uv run ruff check . && uv run mypy . && uv run rumdl check --deny-config-warnings . && uv run actionlint && uv run pytest
```

> **Windows / PowerShell 5.1:** `&&` is not supported — upgrade to
> [PowerShell 7+](https://aka.ms/powershell) or run each command separately.
> In MSYS2's bash shell, `&&` works natively.

---

## Code quality standards

### Ruff (linter + formatter)

Configured in `pyproject.toml` under `[tool.ruff]`. Enabled rule sets:

| Set | Rules | Purpose |
|-----|-------|---------|
| `E`, `W` | pycodestyle | Style and whitespace |
| `F` | pyflakes | Undefined names, unused imports |
| `I` | isort | Import ordering |
| `UP` | pyupgrade | Modern Python syntax |
| `N` | pep8-naming | Naming conventions |
| `B` | flake8-bugbear | Common bugs and design issues |
| `ANN` | annotations | Missing type annotations |
| `D` | pydocstyle | Docstring conventions |
| `PLW1514` | pylint | Text I/O without an explicit `encoding` (see [Spelling and text encoding](#spelling-and-text-encoding)) |

`PLW1514` is still a **preview** rule, so `[tool.ruff.lint]` sets
`preview = true` to select it at all. That is paired with
`explicit-preview-rules = true`, which limits preview mode to the preview rules
named in `select` — without it, six unrelated preview rules activate too. Both
live under `[lint]` rather than `[tool.ruff]` so the *formatter* stays on stable
style. Adding another preview rule is therefore just a `select` entry.

**Exemptions** (see `[tool.ruff.lint.per-file-ignores]` for the authoritative list):

- `tests/*` — `ANN` and `D` are relaxed; pytest fixtures and test
  functions do not require annotations or docstrings.
- `sim/sim_testbench.py` — `ANN201` (public return type) is relaxed;
  cocotb's `@cocotb.test()` decorator makes the return type implicit.
- **Every `sim/test_*.py` cocotb module** is `ANN`-relaxed (DUT signals are
  dynamic). When you add a new cocotb test module under `sim/`, add it to the
  per-file-ignores list — and to the mypy override list below — in the same PR.
- A couple of `tests/` parser suites relax `E501`: they embed real
  constraint-file excerpts verbatim, whose line length is a property of the
  source format.

### Mypy (type checker)

Configured in `pyproject.toml` under `[tool.mypy]`. Since D8 (#125) the config
is simply:

```toml
strict = true                    # the full strict flag set
ignore_missing_imports = true    # third-party stubs not required
```

Test modules — `tests.*` plus every `sim/test_*.py` cocotb module, listed by
bare module name in `[[tool.mypy.overrides]]` — are exempt from
`disallow_untyped_defs` / `disallow_untyped_calls`: their functions need not be
annotated. Strict mode still type-checks the *bodies* of those untyped
functions, so test code is not a type-checking blind spot. Consistent with the
ruff exemptions above (and with the same rule: a new `sim/test_*.py` joins the
override list in the PR that adds it).

The `boards/` directory (JSON board definitions) is excluded from both ruff
and mypy; its files are data, not source code.

### rumdl (Markdown linter)

[rumdl](https://github.com/rvben/rumdl) lints and formats the repo's Markdown,
configured in `pyproject.toml` under `[tool.rumdl]`. It respects `.gitignore`,
so untracked files (e.g. `memory/`) are skipped automatically.

Two rules are disabled project-wide:

- **MD013** (line length) — prose, tables, and long links read fine unwrapped,
  and hard-wrapping Markdown hurts diffs without improving rendering.
- **MD036** (emphasis-as-heading) — its autofix rewrites bold/italic lead-ins
  and bylines into real headings, changing document structure and the TOC.

One rule is configured rather than disabled:

- **MD018** (no space after `#` in a heading) runs with `magiclink = true`. By
  default it reads an issue reference such as `#378`, hard-wrapped to the start
  of a line, as a broken heading. Its autofix then turns the line into a real
  heading and strips the line's trailing punctuation. `magiclink` skips
  `#<digits>` references and still reports a real `#Heading` typo.

CI and the pre-commit hook both run rumdl with `--deny-config-warnings`. Without
the flag, a setting rumdl no longer recognizes (say a later release renames
`magiclink`) only prints a `[config warning]` and quietly stops applying. With
it, the run fails. Because `uv.lock` pins rumdl, that can only happen on the PR
that bumps rumdl or edits its configuration.

`rumdl check --fix` (or `rumdl fmt`) auto-corrects the remaining issues — mostly
blank lines around code fences and lists, fenced-block languages, and stray
whitespace.

### Pre-commit hooks track `uv.lock`

All four hooks — `ruff`, `ruff-format`, `mypy`, and `rumdl` — are local hooks
that run `uv run <tool>`, so they use the exact versions pinned in `uv.lock`
(the same ones CI and the manual commands above use). One source of truth for
tool versions; the hooks can never silently drift from CI.

This is deliberate and diverges from Astral's recommended
`astral-sh/ruff-pre-commit` mirror, which pins ruff by a separate hook `rev:`
that Dependabot doesn't track. **Please don't convert the ruff hook back to the
mirror** — it reintroduces a second, drift-prone version pin. Full rationale is
in the comment block atop `.pre-commit-config.yaml`.

### Spelling and text encoding

Three conventions here; only the last one is enforced automatically:

- **English (US)** — the language, not only the spelling. Board data often comes
  from Russian, Chinese, or German primary sources; translate them rather than
  pasting the original in. Board names get Latin transliterations (`Marsohod 3`,
  not `Марсоход 3`). Use `color`, `behavior`, `standardize` — not `colour`,
  `behaviour`, `standardise`.
  - *One deliberate exception:* an `evidence[]` entry in
    `docs/port_convention_sources/` is a **verbatim string matched against the
    fetched source**, so translating one would break verify-or-omit. Keep the
    original there and put the translation in the row's `notes`.
  - Enforced repo-wide by `tests/test_us_spelling.py`, which sweeps every tracked
    file for an exact-word list of British spellings. Exemptions are registered
    as **line text**, not whole files, so a document that quotes one as a
    counterexample (this one) stays covered everywhere else. `CHANGELOG.md` and
    the two citation registries are the only whole-file exemptions.

- **VHDL files must be plain ASCII, or UTF-8 without a BOM**, and free of
  decorative Unicode. Some simulator/toolchain front-ends choke on a byte-order
  mark or stray non-ASCII bytes in HDL source, so the launcher's
  `check_vhdl_encoding()` rejects a BOM or any byte > 127 (reporting the
  offending line) before analysis.

- **Every text read/write in Python passes `encoding="utf-8"`.** Omit it and
  Python uses the *locale* default — UTF-8 on Linux and macOS, but **cp1252 on
  Windows** — so the same file yields different text per platform. cp1252
  decodes almost any byte, so the usual outcome is not a crash but silent
  mojibake: an em-dash becomes `â€"` and the run stays green. Only five bytes
  (`0x81`, `0x8D`, `0x8F`, `0x90`, `0x9D`) raise, which is why this surfaces at
  random. Applies to `open()`, `Path.open()`, `Path.read_text()`, and
  `Path.write_text()`, in tests as much as in shipped code — the suite reads
  real repo data (`boards/schema/board.schema.json`, the registry TOMLs) that
  contains non-ASCII. Use binary mode plus an explicit decode where the payload
  genuinely isn't text; `tomllib` in particular wants `open(path, "rb")`.

  **It applies to `subprocess` too.** `subprocess.run(..., text=True)` decodes
  the child's output with the same locale default, so a GHDL or NVC diagnostic
  containing a non-ASCII character decodes differently on Windows. Those calls
  pass `encoding="utf-8", errors="replace"` — `errors=` deliberately included,
  because a stray byte in third-party tool output should degrade to a
  replacement character, not raise `UnicodeDecodeError` mid-simulation.

  Three checks enforce this, layered because each has a different blind spot:

  | Check | Catches | Blind spot |
  |---|---|---|
  | `ruff` rule `PLW1514` | statically, at every site whose receiver ruff can prove is a `Path` | anything it can't type-infer — an unannotated `tmp_path` fixture, or `SESSION_FILE = Path.home() / …`. Annotating the binding (`X: Path = …`) makes it visible. Does **not** look at `subprocess` at all |
  | `scripts/check_encoding.py` | statically, matching on *names* rather than inferred types, so it covers the two gaps above — including `subprocess` | a call assembled dynamically (`getattr(p, "read_text")()`) |
  | `EncodingWarning`-as-error in the test suite | every site actually executed, no inference needed | code no test exercises; and `subprocess` warnings only exist on Python 3.13+, so a run on 3.11 or 3.12 under-reports |

  `check_encoding.py` runs as a pre-commit hook on changed files, and
  repo-wide from `tests/test_check_encoding.py::test_repo_is_clean` — the
  latter is what enforces it on CI, which runs the lint tools directly rather
  than through pre-commit.

  The runtime half only emits warnings when `PYTHONWARNDEFAULTENCODING=1` is
  set, which CI's test matrix does. To reproduce a CI failure locally:

  ```bash
  PYTHONWARNDEFAULTENCODING=1 uv run pytest
  ```

### Live documents and historical records

The repository holds two kinds of document, and they follow opposite rules.
**[`docs/README.md`](docs/README.md), the docs map, says which is which.** Its
Plans table marks every plan **LIVE**, **executed → vX.Y** or **superseded**.
Go by that table, not by the file: a plan's own status header can be missing or
out of date, and is left as written.

- **Live documents describe the project as it is today, and change with it.**
  Update them in the same PR as the change they describe. They are `README.md`,
  this file, `CLAUDE.md`, the reference docs in `docs/` (install, user guide,
  first design, troubleshooting, writing designs, architecture, …), the
  roadmap — above all its *Current focus* — and the status of every LIVE plan,
  in the plan itself and in the map's table.
- **Historical records say what was true when they were written, and are not
  edited to match today.** They are executed and superseded plans,
  `docs/embedded_core_build_notes.md`, `docs/u25_ghdl_perf_profile.md`,
  `docs/experiments/`, and the released sections of `CHANGELOG.md`.
  `docs/roadmap_delivered.md` and the CHANGELOG are **append-only**: new entries
  land as work ships, and existing ones are never rewritten.
- **A sweep leaves records alone.** A rename, a version-floor change or a count
  refresh that hits a historical record skips it. The one exception is an edit
  CI forces, such as a new lint rule failing on an old line. Two guards already
  follow this split: `tests/test_us_spelling.py` exempts `CHANGELOG.md`, and
  `tests/test_docs_board_counts.py` checks only documents that describe the
  product as it is today.

---

## Type annotation conventions

### Annotating new code

All new functions and methods in source modules must be fully annotated.
The pre-commit hook enforces this via mypy.

### pygame and cocotb boundaries

pygame's type stubs are incomplete. Where mypy cannot verify a type
across a pygame call, use `cast()` rather than `# type: ignore`:

```python
from typing import cast

surface = cast(pygame.Surface, board.screen.copy())
```

cocotb DUT signal attributes (`dut.sw`, `dut.btn`, `dut.led`, `dut.clk_half_ns`)
are resolved dynamically at simulation time. All DUT attribute accesses
carry `# type: ignore[attr-defined]` — this is correct, not a workaround:

```python
dut.clk_half_ns.value = new_half  # type: ignore[attr-defined]
led_val = int(dut.led.value)  # type: ignore[attr-defined]
```

Do not remove these ignores; they will cause mypy errors.

### Backend dispatch design (`sim_backends.py`)

`_GHDLBackend` and `_NVCBackend` subclass the `_SimBackend` ABC. The four
discovery helpers (`find`, `available`, `lib_dir`, `sim_bin_lib`) live once on the
ABC as classmethods keyed on each backend's `NAME`; the subclasses override only
`NAME` plus the per-simulator command builders, whose `elaborate_cmd` and `run_cmd`
signatures are fully unified:

- `elaborate_cmd(toplevel, generics, work_dir)` — GHDL ignores generics (applies at
  run time via `-r`); NVC bakes them into the elaboration artifact.
- `run_cmd(toplevel, generics, plugin_lib, work_dir)` — GHDL injects `-gKEY=VALUE`
  flags; NVC ignores generics (already applied during elaboration).

`_backend()` returns `type[_SimBackend]`. Because every backend shares the ABC's
method signatures, mypy resolves all call sites in `start_simulation()` without
any `# type: ignore` suppressions.

**Why GHDL uses VPI and NVC uses VHPI.** cocotb talks to each simulator through a
different interface because of what each implements: GHDL ships a *complete* VPI
(its VHPI is only partial), so cocotb is loaded with `--vpi=…ghdl.so` on
`ghdl -r`; NVC ships a comprehensive VHPI and no VPI at all, so cocotb is loaded
with `--load=…nvc.so`. This is also why generics apply at different stages — GHDL
takes `-gKEY=VALUE` at run time, while NVC bakes them into the elaboration
artifact (the `elaborate_cmd` / `run_cmd` split above).

---

## Test suite notes

See the **Running Tests** section in the README for platform-specific
setup. A few things that matter for contributors:

- **No display needed.** All tests use `SDL_VIDEODRIVER=dummy` so they
  run headlessly in CI and on servers.

- **Randomized order (`pytest-randomly`).** Tests run in a random order
  each session — the seed is printed as `Using --randomly-seed=N` — which
  guards against hidden inter-test coupling (global state leaking across
  modules). To reproduce a failure, re-run with that exact seed:
  `uv run pytest -p randomly --randomly-seed=N`; to force the old
  deterministic collection order, use `uv run pytest -p no:randomly`. A
  test that only fails under some seeds is a real ordering bug — fix the
  shared state, don't pin the seed. (Concretely: never give a test module
  its own pygame `init`/`quit` fixture — use the shared session
  `headless_pygame` in `tests/conftest.py`. A mid-session `pygame.quit()`
  invalidates the cached fonts other modules render with.)

- **Session-file isolation.** `save_session()` / `update_session()` /
  `push_recent()` write the real `~/.fpga_simulator/session.json`. Any test
  that constructs a `ScreenController` or `SettingsDialog` — or otherwise
  triggers a session write — must redirect the target first, or the test run
  clobbers the developer's own saved session:

  ```python
  monkeypatch.setattr("fpga_sim.session_config.SESSION_FILE", tmp_path / "session.json")
  ```

  `tests/test_controller.py` and `tests/test_settings_dialog.py` do this with
  an autouse fixture; follow that pattern in new test modules.

- **`sim/test_*.py` are headless cocotb suites** (about ten modules: blinky,
  counter_7seg, the embedded-CPU designs, the duty engine, RGB, the native
  scan displays, …), each driven end-to-end by a pytest runner in `tests/`
  and requiring GHDL or NVC. The catalog lives in `CLAUDE.md`'s file table.

- **`tests/` has an `__init__.py`**; `sim/` does not. This matters if
  you add a mypy override — use `"tests.*"` for `tests/` and the bare
  module name (e.g. `"test_blinky"`) for `sim/` files.

- The fast test suite (`-m "not slow"`) must pass with zero failures
  before merge.

---

## Smoke-testing a board

To confirm a board JSON + VHDL design compiles, elaborates, and runs end-to-end
(wrapper generation → simulator analysis → elaboration → cocotb readback) without
opening the GUI, use the built-in **headless benchmark**:

```bash
# LED-only board:
uv run fpga-sim --benchmark 5 --board ArtyA7_35Platform --vhdl hdl/blinky.vhd

# 7-segment board:
uv run fpga-sim --benchmark 5 --board DE10LitePlatform --vhdl hdl/counter_7seg.vhd
```

It runs the real pipeline headlessly (`SDL_VIDEODRIVER=dummy`) for the given
number of seconds and prints a board / VHDL / simulator summary and a performance
report; a clean exit with `PASS=1 FAIL=0` means the combination builds and runs.
`--board` takes a board's class name or display name (e.g. `ArtyA7_35Platform`), or
its file as `<source>/<file>` (e.g. `digilent-xdc/arty_a7-35`); omit it to use the
first discovered board. Names are shared across sources — Amaranth and Digilent both
ship an Arty A7-35 — so a name opens the first match in load order, names the others
on stderr, and the `Board:` line of the report says which file ran. When the source
matters, as in a smoke test or a screenshot, name the file: a run on the other
source's board says nothing about the one you meant. `--vhdl` defaults to
`hdl/blinky.vhd`, and `--sim`
picks the backend — an engine (`ghdl`/`nvc`), a specific GHDL code generator
(`ghdl-mcode`/`ghdl-llvm`/`ghdl-jit`), or an absolute binary path. Discover and
register installs with `--list-sims` / `--add-sim PATH` (see the install guide's
"Choosing a simulator").

For a *visual* check, add `--screenshots DIR` and the same run also saves the
frames it renders as PNGs — so you can eyeball that the board actually lights up
correctly (active-low inversion, LED colors and banks, 7-seg digit layout, RGB
mixing):

```bash
uv run fpga-sim --benchmark 5 --board DE10LitePlatform \
                --vhdl hdl/counter_7seg.vhd --screenshots /tmp/de10-shots
```

These are frames from the **product's own renderer** — `--benchmark` (without
`--no-ui`) drives the real `SimulationScreen` under the dummy video driver — so
what you see is what a user sees, including true duty-cycle brightness. Frames
are saved when the board's appearance changes (brightness quantized coarsely, so
a fade yields a handful of stills rather than one per frame), plus one a second
while nothing changes so a frozen design still leaves a trail. A run is capped at
240 files; the closing `[screenshots] N PNGs in …` line reports the count, any
drops, and the wall→simulated time ratio for the run, and a `manifest.json`
lands beside the PNGs with the measurement behind each one (see below).

**Filenames carry simulated time, not wall time:** `shot_0007_sim8123456ns.png`
is the frame drawn from the state at **8,123,456 ns of simulated time**. The
simulator runs far slower than the hardware would — five seconds of your time is
roughly twenty *milliseconds* of the design's — so wall time would only say how
long you had been waiting. Simulated time is the domain a waveform dump is
indexed in, which makes the filename a marker you can use directly:

```bash
# capture stills and a matching trace in one run
FPGA_SIM_WAVEFORM=fst uv run fpga-sim --benchmark 5 --board Basys3 \
                --vhdl hdl/native/basys3_scan.vhd --screenshots /tmp/shots
# then in GTKWave, jump to the instant a PNG shows: Edit -> Set Marker -> 8123456 ns
```

**A PNG is not an instantaneous sample of its timestamp.** It shows the LED
*duty over the window ending there* — which is the point of the U9 engine — and
that is further eased ~100 ms for persistence of vision. Measured over 72
(frame, LED) samples of `blinky` on an Arty: pixel brightness correlates
**r = +0.02** with the instantaneous `led` bit at the named time, and **r = +0.70**
with the duty over the preceding window. So a signal *stable* across a window — a
switch, a button, a settled digit, a slow blinker — reads back exactly, while one
toggling faster than the window (PWM, a scan display, a fast counter) does not.

**So don't infer the window — read it.** Every capture run writes a
`manifest.json` beside the PNGs (issue #388) giving, per shot, the window the
duty was measured over, that duty per channel, and the level actually displayed —
plus a legend saying what every array index is, on the board and in your VHDL.
[**docs/screenshot_manifest.md**](docs/screenshot_manifest.md) is the reference;
the short version:

```json
{
  "file": "shot_0005_sim7292960ns.png",
  "sim_ns": 7292960,
  "window_ns": [6909120, 7292960],
  "marker": { "time": "7292960 ns", "ticks": 7292960000000 },
  "window": { "time": ["6909120 ns", "7292960 ns"] },
  "led": {
    "duty":  [0.0, 0.0, 0.0, 0.0, 0.0, 1.0,    0.0,    1.0,   0.2189, 0.7811],
    "level": [0.0, 0.0, 0.0, 0.0, 0.0, 0.9223, 0.0753, 0.708, 0.3236, 0.5262]
  }
}
```

Read that pair and the caveat stops being abstract: LED 5 measured a full 100%
duty but was drawn at 92%, still easing up, and **LED 6 measured 0% yet was still
lit at 8%**, easing down from the window before. Compare a trace against
`window_ns` and `duty`; `level` is only there to explain the pixel.

The `marker` and `window` blocks each carry two dialects, because the viewers
disagree about units. The dump's own timescale is **not** ns — both backends write
`$timescale 1 fs`, read from the dump rather than assumed — so a bare number means
femtoseconds. GTKWave parses `7292960 ns` (as does Surfer's own command prompt);
Surfer's `-C` parses before the waveform loads and needs the unitless tick count.
`channels` explains the array indices — on an RGB board they are *channels*, three
per site, not LEDs. See [docs/screenshot_manifest.md](docs/screenshot_manifest.md).

Waveform capture is off unless you enable it — see the user guide's Waveform
capture section, or `FPGA_SIM_WAVEFORM=fst` as above.

`--screenshots` requires `--benchmark` and cannot be combined with `--no-ui`
(which draws nothing to capture). For the README/user-guide **GIFs** — a
different job, with scripted interaction — use `scripts/capture_demo.py`.

---

## Contributing board data

Three of the four `boards/` sources are **machine-written** by the sync scripts
(`amaranth-boards/`, `litex-boards/`, `digilent-xdc/`), and the **Board-data
drift** CI job re-generates them at their recorded upstream pins on every PR —
so a hand edit to a generated JSON will be flagged (and would be silently
reverted by the next re-sync anyway). Route each kind of change through its
pipeline instead:

> **The registries under `docs/` are schema-validated too.** Both
> `docs/port_convention_sources/` and `docs/led_color_sources/` have JSON
> Schemas beside them, enforced by `scripts/check_registry_schema.py` — which
> runs offline in the test suite and gates `sync_port_conventions.py`. Every
> registry field is read with `.get()`, so nothing validates a key *name* at
> load time and a typo doesn't raise: `fetchd = true` reads as not-fetched and
> silently skips the row. The schemas are `additionalProperties: false` to make
> that loud, which means **adding a new field means updating the schema in the
> same PR**. Run it directly for a fast answer while editing:
>
> ```bash
> uv run python scripts/check_registry_schema.py
> ```

- **A new board** → add a JSON file under `boards/custom/` following
  `boards/schema/board.schema.json`. Never fork a generated board into
  `custom/` to tweak it — that leaves an un-removable, auto-regenerated
  duplicate.
- **An LED color** → add a cited entry (fetched vendor source, verify-or-omit)
  to the registry in `docs/led_color_sources/*.toml` and run
  `uv run python scripts/sync_led_colors.py`. The name heuristic
  (`led_r` → red) is automatic; the registry is for colors the name doesn't
  encode.
- **A board-native port convention** (vendor-canonical names, polarity, 7-seg
  style) → add or fix the canonical `port_conventions.<vendor>` block **in
  place** on the existing board JSON, or go through the registry
  (`docs/port_convention_sources/*.toml` + `overlay.toml`) — the re-sync
  merge preserves canonical blocks per sub-key. Polarity and display styles
  are **cited data** (reference-manual prose, schematics); follow the
  verify-or-omit convention visible throughout the registries. Keep source
  `rank`s consecutive from 1: replacing a rank-1 source without renumbering the
  ones below it is the easy mistake, and the validator fails on it.
- **A parser/classifier fix** (the generated data is *wrong*) → fix the parser
  under `scripts/`, re-sync at the recorded pin
  (`uv run python scripts/sync_digilent_xdc.py --ref <pinned sha>` etc.; no token
  needed, see [reading upstream files](#reading-upstream-files)), and commit the
  code + regenerated JSONs together; the drift job proves the pair is consistent.

Whichever route it takes, a change to board data or to how designs match boards
regenerates the design × board impact matrix in the same PR, with
`uv run python scripts/gen_board_design_matrix.py` (`tests/test_board_design_matrix.py`
fails until you do), and the diff of `tests/fixtures/board_design_matrix.json` is that
change's impact evidence: which designs gained or lost a board, and which native
banks or generics moved.

### Reading upstream files

The syncs **read** upstream files and never execute them. Amaranth's and LiteX's
board definitions are Python, so `scripts/upstream_reader.py` parses each one and
interprets just the Python board files use, calling into real Python only for the
parsers' own mock classes and a short list of side-effect-free builtins. A file it
cannot read is reported on stderr (`skipped <file>: …`) and is never run. Digilent's
XDC files and the constraint files the port-convention registry cites are plain
text. So every sync, and the drift check that re-runs them all, is safe to run on
your machine.

The source syncs need no token at a pinned commit. One step does:
`sync_port_conventions.py` resolves a pin for every cited file through the GitHub
API, more requests than the 60 an hour allowed without a token, and a rate-limited
pin reads as false drift. Give it the token `gh` already holds; only this project's
code sees it:

```bash
GITHUB_TOKEN="$(gh auth token)" uv run python scripts/check_board_drift.py
```

**Never add an `exec`, `eval`, `compile`, `__import__` or `importlib` call under
`scripts/`** (`tests/test_no_upstream_exec.py` fails on one): if the reader cannot
read something upstream wrote, teach it the construct, or let the file be reported.

### Board identity, the ledger and the accept-list

Every synced board records its identity in its file's `source` block (the upstream
file, the platform class, and for LiteX the constructor's version arguments), and **a
board file keeps its name forever**. The cited registries key boards by file path, and
recent runs by class name, so never rename a generated board file or change its
`class_name`. A board that is new upstream is named after its upstream file, not its
display name, and each version a LiteX file lists gets a file of its own, named after
the upstream file and the version (`digilent_arty_variant-a7-100.json`). When upstream
renames a file and exactly one new board has the same FPGA, clocks and I/O, the existing
file follows it: it keeps its name and reads the renamed file from then on.

Each sync prints a ledger, and writes it into the source's `_sync_metadata.json`. It
records one outcome per upstream file (`boards: …`, `skipped: not_a_board`,
`skipped: no_simulatable_io`, or `error: <type>: <name>`), plus warnings such as
`io_fallback`. A PR's diff therefore shows every change in what a sync could read.

A sync **stops, and writes nothing**, rather than guess:

- when our parser fails on an upstream file whose boards are already on disk (going on
  would orphan boards upstream still has);
- when a file still parses but no longer yields a board we have, or yields it with no
  LEDs, switches or buttons. A renamed upstream class and our own misreading look the
  same, so a person has to look.

If the cause is upstream's (decision 2: we never correct upstream data), record it in
`scripts/board_sync_accepted.toml` (the file explains the fields; link the upstream
issue) and re-run: the board is then marked orphaned, or left untouched for an accepted
error. If the cause is ours, fix the parser instead. An entry that stops matching fails
the sync, so remove it once upstream fixes the file. A board whose upstream file is
deleted is marked orphaned automatically: it stays on disk, frozen, so designs written
for it keep running.

`docs/architecture.md` covers the sync pipeline's structure;
`docs/plans/u21_board_native_vhdl_plan.md` and `docs/plans/u22_7seg_scan_plan.md` are the
deep references for conventions.

---

## Regenerating the documentation assets

The README and embedded-core guide embed GIFs/PNGs captured live from the
running simulator (headless, `SDL_VIDEODRIVER=dummy`) — none are hand-drawn or
post-processed. To regenerate them:

```bash
# Board selector filtering GIF
uv run python scripts/capture_selector.py

# README hero GIF (interactive snake_7seg storyboard)
uv run python scripts/capture_demo.py

# Embedded-CPU walking-counter GIFs need a temporary faster-stepping variant
# build first (--prescaler-bits 14), so the CPU free-runs while the display
# steps at a viewable rate (see the guide's "Timing & throughput" section):
uv run python scripts/gen_embedded_core.py --system systems/mx65_walking_counter_7seg.toml \
    --prescaler-bits 14 --out /tmp/variant.vhd

uv run python scripts/capture_demo.py --scenario plain --sim nvc --vhdl /tmp/variant.vhd \
    --vhdl-label hdl/mx65_walking_counter_7seg.vhd --step-ns 336000 --frames 144 \
    --board step_mxo2 --out docs/assets/mx65_walking_counter_2digit.gif
# ...repeat with --board de0 / de10_lite for the 4-digit / 6-digit GIFs

uv run python scripts/capture_demo.py --scenario cpu_walk --sim nvc --vhdl /tmp/variant.vhd \
    --vhdl-label hdl/mx65_walking_counter_7seg.vhd --prescaler-bits 14 --step-ns 336000 \
    --board de10_lite --out docs/assets/mx65_walking_counter_demo.gif

# Dice-roller GIF and hello-design PNG use the committed designs directly --
# ticks only gate button sampling, so no variant build is needed:
uv run python scripts/capture_demo.py --scenario dice --sim nvc \
    --vhdl hdl/mx65_dice_7seg.vhd --step-ns 336000 --board de10_lite \
    --out docs/assets/mx65_dice_7seg.gif

uv run python scripts/capture_demo.py --scenario plain --sim nvc \
    --vhdl hdl/mx65_hello_7seg.vhd --step-ns 336000 --frames 12 --png \
    --board de10_lite --out docs/assets/mx65_hello_7seg.png
```

**Visually review every regenerated GIF/PNG before committing** (loop-seam
continuity, readable step rate, strip/caption text): these are captured live,
so a logic change anywhere in the pipeline can subtly change what they show.

---

## CI pipeline

Every push and pull request runs the following jobs:

| Job | Runner | Simulators installed | Pytest filter |
|-----|--------|----------------------|---------------|
| Lint & type-check | ubuntu-latest | none | n/a |
| Test (matrix) | ubuntu + windows + macos (Apple Silicon) + ubuntu-24.04-arm × py3.11 + py3.12 + py3.13 + py3.14 | none | `-m "not slow"` |
| Test Linux + GHDL | ubuntu-24.04 | GHDL mcode tarball from GitHub Releases (pinned v6.0.0) | full suite |
| Test Linux + GHDL-LLVM / GHDL-LLVM-JIT | ubuntu-24.04 | the official `ghdl-llvm` / `ghdl-llvm-jit` release assets (sha256-pinned) | full + slow suites |
| Test Linux + NVC | ubuntu-latest | `nickg/setup-nvc` action | full suite |
| Test Windows + GHDL | windows-latest | GHDL zip from GitHub Releases | full suite |
| Test macOS + GHDL-LLVM / GHDL-LLVM-JIT | macos-15 (Apple Silicon) | the official `macos15-aarch64` release assets (sha256-pinned; GHDL ships no mcode for arm64) | full suite |
| Test macOS + NVC | macos-latest | `nickg/setup-nvc` action (Homebrew) | full suite |
| Board-data drift | ubuntu-latest | none (network + `GITHUB_TOKEN`) | n/a — re-syncs every generated `boards/` source at its recorded pin and requires zero diff, then chains `sync_port_conventions --check` + `sync_led_colors --check` |

### The install-docs tripwire (`install-docs.yml`, weekly)

`ci.yml` installs every simulator from a version-pinned release asset with a
checked sha256, because a required check must not go red when a package index
has a bad afternoon. That is right for a gate and useless as a rehearsal: it
proves the pinned zip works, never that `winget install ghdl.ghdl.ucrt64.mcode`
still resolves to anything.

`.github/workflows/install-docs.yml` asks the other question. It runs the
commands a reader actually types — README.md's quick start and
`docs/install.md`'s per-OS matrix — verbatim on Linux, macOS and Windows, and
ends where the docs end, at `uv run pytest`. It runs weekly, on
`workflow_dispatch`, and on PRs that touch the install docs themselves.

**It must never become a required check.** It fails for reasons a contributor
did not cause and cannot fix in their PR — a Homebrew formula renamed, a winget
manifest withdrawn, an apt mirror behind — and that is exactly the signal it
exists to raise. When it goes red, the fix is usually a documentation edit.

`tests/test_install_docs_workflow.py` keeps the two honest in the direction that
rots: every command the workflow runs *as documentation* must still appear in
the document it came from. Change a command in `docs/install.md` and the test
fails until the workflow follows. It deliberately does not check the reverse —
the docs carry per-distro and from-source paths no hosted runner can rehearse.

A hosted runner is not a messy student machine: no prior Python, no Store
Python, no half-installed MSYS2, no display, no group policy. The
troubleshooting half of `docs/install.md` stays a human job.

### The `slow` marker

Tests that invoke a real simulator subprocess are marked `@pytest.mark.slow`
(about a dozen files — `test_ghdl.py`, `test_nvc.py`, `test_simulation.py`,
`test_vhdl_validation.py`, the native-design and cocotb-suite runners, and so
on; grep for the marker for the current list). The pure-Python matrix jobs
skip them with `-m "not slow"`.

The `ghdl` and `nvc` fixtures both call `pytest.skip()` when the
respective binary is absent, so running the full suite locally without one
or both simulators is safe — those tests are skipped, not failed.

### Required checks (branch protection)

A PR cannot be merged until these seven checks all pass:

- `Lint & type-check`
- `Test (ubuntu-latest, Python 3.11)`
- `Test (ubuntu-latest, Python 3.12)`
- `Test (ubuntu-latest, Python 3.13)`
- `Test (windows-latest, Python 3.11)`
- `Test (windows-latest, Python 3.12)`
- `Test (windows-latest, Python 3.13)`

The simulator-specific jobs (Linux + GHDL / GHDL-LLVM / GHDL-LLVM-JIT / NVC,
Windows + GHDL, macOS + GHDL-LLVM / GHDL-LLVM-JIT / NVC), the macOS and
ubuntu-24.04-arm test-matrix entries, and the Board-data drift job are not
required checks — they surface regressions but do not block merge on their
own. If you touch
the simulator modules (`sim_backends.py`, `wrapper.py`, `sim_runner.py`, …), confirm the simulator jobs are green
before merging; if you touch anything under `boards/`, `scripts/*parser*`, the
sync scripts, or the convention/color registries, confirm Board-data drift is
green.

### Gotchas

- **`mypy` is whole-repo.** The `Lint & type-check` job runs `mypy .` across
  `src/`, `tests/`, `sim/`, and `scripts/` — not just `src/`. A type change has
  to keep the tests and scripts clean too. It runs on **Python 3.12**, and that
  matters even though mypy's *target* is pinned to 3.11 in `pyproject.toml`:
  mypy checks against the packages its environment has installed, and those
  depend on the interpreter — while the floor was 3.10, `tomli` was installed
  only below 3.11, so a 3.10 `.venv` passed where CI failed (#421). To run
  CI's check without touching your `.venv`:
  `UV_PROJECT_ENVIRONMENT=/tmp/venv312 uv run --python 3.12 --group dev mypy .`
- **Don't `paths-ignore` the required jobs.** The workflows aren't path-filtered,
  so even a docs-only PR runs and *satisfies* the required checks. If you skip
  them with `paths-ignore`, the required check never reports and the PR can't
  merge without an admin override — leave them running (they're fast on no-op
  diffs).
- **Branch protection requires an up-to-date branch.** If `main` advanced after
  you opened the PR, update the branch or GitHub blocks the merge.
- **CodeQL is GitHub default-setup** (no workflow file in the repo); a neutral or
  "skipping" CodeQL result on a docs/no-op PR is expected, not a failure.
- **Dependabot.** A *rebase* of a Dependabot PR doesn't re-trigger CI — close and
  reopen to force a fresh run — and Dependabot won't propose a *downgrade*, so a
  bad pin must be fixed by hand.

---

## Releasing

### Version scheme

This project follows [Semantic Versioning](https://semver.org):

| Bump | When |
|------|------|
| `PATCH` (0.x.**y**) | Bug fixes, security patches, documentation-only changes |
| `MINOR` (0.**x**.0) | New features or meaningful refactors; backward-compatible |
| `MAJOR` (**x**.0.0) | Breaking changes to the public interface or VHDL design contract |

### When to cut a release

- **MINOR (`0.x.0`)** — at the end of each roadmap sub-sprint, *or* when
  `[Unreleased]` has accumulated ~3–5 user-visible changes, whichever comes
  first. Always cut at a green-suite, no-open-PR boundary.
- **PATCH (`0.x.y`)** — promptly for any shipped bug or security fix a user
  would hit; don't wait for the next minor.
- **Avoid "release gravity."** Don't let `[Unreleased]` grow past roughly one
  sprint of work — small, frequent releases keep the changelog reviewable and
  the tag history meaningful.
- **Changelog entries land with the PR, not at release time.** A PR that
  changes anything user-visible (feature, fix, behavior change) adds its own
  `[Unreleased]` entry in that same PR; multi-PR arcs add entries per PR or as
  an explicit arc-close step. Docs-only changes, dependency bumps, and
  internal churn superseded before it ever ships need no entry. This keeps
  the "~3–5 user-visible changes" trigger above readable at a glance and
  makes release-checklist step 2 a pure move instead of after-the-fact
  authorship.

### Release checklist

**Pre-flight** — before cutting the branch, confirm the generated artifacts and
board data are in sync with their sources. Both commands only report drift; neither
writes:

```bash
GITHUB_TOKEN="$(gh auth token)" \
uv run python scripts/check_board_drift.py    # boards/ vs pinned upstreams; chains
                                              # sync_port_conventions --check +
                                              # sync_led_colors --check
uv run python scripts/regen_embedded_cores.py # embedded-core files vs specs (check only)
```

(The token matters: unauthenticated GitHub API rate limits read as false drift. See
[reading upstream files](#reading-upstream-files).)

Investigate and resolve any reported drift before proceeding — with one known
benign class: pure *retrieved-date / source-pin churn* from an upstream repo
moving is cosmetic, committed separately, and not a release blocker.

1. **Create a release branch** from `main`:

   ```bash
   git checkout main && git pull
   git checkout -b release/vX.Y.Z
   ```

2. **Update `CHANGELOG.md`** — move items from `[Unreleased]` into a new
   `[X.Y.Z] - YYYY-MM-DD` section and update the comparison links at the
   bottom of the file.

3. **Bump the version** in `pyproject.toml`, then **re-lock**:

   ```toml
   version = "X.Y.Z"
   ```

   ```bash
   uv lock   # uv.lock records the project's own version — skip this and the
             # next `uv sync`/CI run dirties the tree (the v0.15.0 lesson)
   ```

4. **Commit, push, and open a PR** targeting `main`:

   ```bash
   git add CHANGELOG.md pyproject.toml uv.lock
   git commit -m "chore: bump version to X.Y.Z and update CHANGELOG"
   git push -u origin release/vX.Y.Z
   gh pr create --title "chore: release vX.Y.Z"
   ```

5. **After the PR is merged**, tag the merge commit and push the tag:

   ```bash
   git checkout main && git pull
   git tag -a vX.Y.Z -m "Release vX.Y.Z"
   git push origin vX.Y.Z
   ```

6. **Create a GitHub Release** from the tag. Keep the body **short**: a few
   headline highlights as one-liners, then a link to the `[X.Y.Z]` section of
   `CHANGELOG.md` for the details — don't paste the whole section.

---

## Architecture overview

The architecture reference now lives in
[docs/architecture.md](docs/architecture.md) — the single-window process model (U34),
project layout, board loading, the pygame UI, the simulation pipeline, the simulator
backends, and how board-native VHDL is matched and adapted. It also carries the
contributor notes that used to sit here: `SimExit` sim → launcher signaling,
`SimPanel` scaling, hover overlays, the sync-script parsers, and session-state
ownership.
