"""Every setup-uv step installs a uv whose checksum ships inside the pinned action.

Left to its defaults, setup-uv installs the newest uv it can find, and when that
release is newer than the checksum table bundled in the action it verifies the
archive against the checksum published in the same version manifest the version
came from -- fetched at run time, by default from Astral's mirror, the host that
also serves the archive.  ``version: latest-known`` picks the newest uv whose
checksum the action itself bundles, and ``require-checksums: true`` refuses an
archive whose checksum it does not bundle.  The action is pinned by commit SHA,
so the trust root becomes code this repository reviewed when it took the pin.

``install-docs.yml`` has no setup-uv step, deliberately: it rehearses a
student's install, so it fetches uv the way the install guide tells them to.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

PROJECT = Path(__file__).parent.parent
WORKFLOWS = PROJECT / ".github" / "workflows"


def _setup_uv_steps() -> list[tuple[str, str, dict[str, Any]]]:
    steps: list[tuple[str, str, dict[str, Any]]] = []
    for path in sorted(WORKFLOWS.glob("*.yml")):
        workflow = yaml.safe_load(path.read_text(encoding="utf-8"))
        for job_id, job in workflow.get("jobs", {}).items():
            for step in job.get("steps", []):
                if str(step.get("uses", "")).startswith("astral-sh/setup-uv@"):
                    steps.append((path.name, job_id, step))
    return steps


def test_workflows_install_uv_through_setup_uv():
    """Guards the test below: a renamed action would make it pass vacuously."""
    assert _setup_uv_steps(), "no astral-sh/setup-uv step found in .github/workflows"


def test_every_setup_uv_step_requires_a_bundled_checksum():
    unguarded = [
        f"{name}:{job_id}"
        for name, job_id, step in _setup_uv_steps()
        if str(step.get("with", {}).get("version")) != "latest-known"
        or str(step.get("with", {}).get("require-checksums")).lower() != "true"
    ]
    assert not unguarded, (
        f"{unguarded} would install a uv checked only against a checksum fetched at "
        "run time; give each setup-uv step version: latest-known and require-checksums: true"
    )
