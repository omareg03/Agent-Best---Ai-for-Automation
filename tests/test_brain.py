"""The second brain stays readable: every role exists, links resolve, no secrets, brain-up runs."""
from __future__ import annotations

import re
from pathlib import Path

from scripts import brain_up

ROOT = Path(__file__).resolve().parents[1]
BRAIN_FILES = [ROOT / "AGENTS.md", ROOT / "CLAUDE.md", ROOT / "GEMINI.md", *sorted((ROOT / "brain").rglob("*.md"))]
ROLE_NAMES = {"agent-one", "agent-two", "ultron", "director", "researcher", "scout", "editor", "uploader"}
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
SECRET = re.compile(
    r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AIza[0-9A-Za-z_-]{30,}"
    r"|xox[abp]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|\b\d{8,10}:[A-Za-z0-9_-]{35}\b)"
)


def test_every_role_has_a_file():
    assert set(brain_up.roles()) == ROLE_NAMES


def test_relative_links_resolve():
    broken = []
    for f in BRAIN_FILES:
        for target in LINK.findall(f.read_text(encoding="utf-8")):
            if "://" in target or target.startswith("mailto:"):
                continue
            if not (f.parent / target).resolve().exists():
                broken.append(f"{f.relative_to(ROOT)} -> {target}")
    assert not broken, broken


def test_no_secrets_in_brain():
    hits = [str(f.relative_to(ROOT)) for f in BRAIN_FILES if SECRET.search(f.read_text(encoding="utf-8"))]
    assert not hits, hits


def test_brain_up_runs(capsys):
    assert brain_up.main(["--role", "uploader"]) == 0
    out = capsys.readouterr().out
    assert "Active agent" in out and "ROLE: uploader" in out
