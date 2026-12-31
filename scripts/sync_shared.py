#!/usr/bin/env python3
"""Copy the shared files into each skill that needs them.

A skill can be installed alone, so each one carries its own copy. Edit the files in
shared/, then run: python3 scripts/sync_shared.py
"""
import pathlib
import shutil

import links

ROOT = pathlib.Path(__file__).resolve().parents[1]
FACTS = ["team.md", "facts.csv", "brand-rules.md", "decisions.md"]
NEEDS = {
    "get-to-know-me": {"templates": ["about-me.md", "business.md", "brand-rules.md", "team.md"]},
    "customer": {"templates": ["audience.md"]},
    "growth-blocker": {"templates": ["about-me.md", "business.md", "decisions.md", "lessons.md"]},
    "launch-plan": {"templates": ["launch.md", "facts.csv", "decisions.md"]},
    "learn": {"templates": ["brand-rules.md", "lessons.md", "decisions.md", "facts.csv"]},
    "marketing-setup": {"desk": True, "templates": FACTS + ["jobs.csv"]},
    "claim-check": {"desk": True, "templates": FACTS},
    "fact-change": {"desk": True},
    "coverage-brief": {"desk": True},
    "ai-roadmap": {"desk": True},
    "impact-report": {"desk": True},
}


def pairs():
    for skill, need in NEEDS.items():
        folder = ROOT / "skills" / skill
        if need.get("desk"):
            yield ROOT / "shared/desk.py", folder / "scripts/desk.py"
        for name in need.get("templates", []):
            yield ROOT / "shared/templates" / name, folder / "templates" / name


if __name__ == "__main__":
    for source, target in pairs():
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(source, target)
    for skill in links.LINKS:
        file = ROOT / "skills" / skill / "SKILL.md"
        file.write_text(links.put(skill, file.read_text(encoding="utf-8")), encoding="utf-8")
    print("Shared files copied, links written")
