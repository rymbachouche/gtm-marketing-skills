#!/usr/bin/env python3
"""Who reads which file, and who leaves it. One table: these lines in each skill come from here.

Change the table, never the lines in a SKILL.md. Then run: python3 scripts/sync_shared.py
"""
import re

# Every skill already reads these: "Before you start" says so.
COMMON = ["about-me.md", "launch.md", "business.md", "facts.csv", "brand-rules.md", "decisions.md", "lessons.md", "team.md"]

# Every other file, and what the next skill finds in it.
FILES = {
    "audiences/<name>.md": "who the buyer is, their words, who decides",
    "page.md": "the page",
    "post.md": "the post",
    "launch-day.md": "what was planned for the day",
    "handover.md": "where the last chat stopped, and the next step",
    "plan.md": "who does which job",
    "ai-roadmap.md": "which AI ideas go first",
    "ai-impact/<year-month>.md": "what AI changed that month",
}

# skill: (reads, leaves)
LINKS = {
    "get-to-know-me": ("", "about-me.md business.md brand-rules.md team.md"),
    "growth-blocker": ("", "about-me.md business.md lessons.md"),
    "goal-maths": ("", "business.md launch.md decisions.md"),
    "marketing-setup": ("ai-roadmap.md", "plan.md business.md"),
    "go-abroad": ("audiences/<name>.md", "audiences/<name>.md business.md"),
    "customer": ("audiences/<name>.md", "audiences/<name>.md launch.md decisions.md"),
    "message": ("audiences/<name>.md", "launch.md decisions.md"),
    "message-check": ("audiences/<name>.md page.md post.md", ""),
    "claim-check": ("page.md post.md", ""),
    "fact-change": ("page.md post.md", ""),
    "make": ("audiences/<name>.md", "page.md post.md"),
    "expert-review": ("page.md post.md", ""),
    "launch-plan": ("handover.md audiences/<name>.md page.md", "launch.md facts.csv decisions.md"),
    "launch-day": ("page.md post.md", "launch-day.md"),
    "learn": ("audiences/<name>.md launch-day.md",
              "audiences/<name>.md lessons.md brand-rules.md decisions.md launch.md"),
    "coverage-brief": ("", ""),
    "reply": ("page.md", "decisions.md"),
    "critique": ("audiences/<name>.md page.md post.md", "brand-rules.md"),
    "go-live": ("page.md", "decisions.md"),
    "wrap-up": ("handover.md", "handover.md launch.md facts.csv brand-rules.md decisions.md lessons.md"),
    "ai-roadmap": ("plan.md ai-impact/<year-month>.md", "ai-roadmap.md"),
    "impact-report": ("ai-roadmap.md", "ai-impact/<year-month>.md"),
}

START = "**Read only if this job needs it:** "
LEAVE = "**Leaves:** "
CLASH = ("**Two files disagree?** The newest yes wins: look at the dates and `decisions.md`. Say which file is now out of date, "
         "and correct it there once they say yes.")


def readers(name, links):
    return [s for s, (reads, _) in links.items() if name in reads.split()]


def lines(skill, links=LINKS, files=FILES):
    reads, leaves = (x.split() for x in links[skill])
    first = " · ".join(f"`marketing/{r}` ({files[r]})" for r in reads) or "nothing more than the files above"
    out = []
    for name in leaves:
        if name in COMMON:
            continue
        who = [f"`{s}`" for s in readers(name, links) if s != skill]
        out.append(f"`marketing/{name}`, for {', '.join(who) if len(who) < 6 else 'most of the other skills'}")
    common = [f"`{name}`" for name in leaves if name in COMMON]
    if common:
        out.append(f"its lines in {', '.join(common)}, for every skill")
    return f"{START}{first}\n{LEAVE}{' · '.join(out) or 'no file. The answer stays in the chat'}\n{CLASH}\n"


def put(skill, text, links=LINKS, files=FILES):
    """Write the two lines at the end of "Before you start"."""
    text = re.sub(re.escape(START) + r".*\n" + re.escape(LEAVE) + r".*\n" + re.escape(CLASH) + r"\n\n", "", text)
    at = text.index("\n## ", text.index("## Before you start") + 5)
    return f"{text[:at].rstrip()}\n\n{lines(skill, links, files)}{text[at:]}"
