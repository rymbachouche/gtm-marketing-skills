import pathlib
import re
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import links  # noqa: E402
import sync_shared  # noqa: E402

SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))


class Skills(unittest.TestCase):
    def test_each_skill_is_well_formed(self):
        self.assertTrue(SKILLS)
        for f in SKILLS:
            text = f.read_text(encoding="utf-8")
            self.assertEqual(re.search(r"^name: (.+)$", text, re.M).group(1), f.parent.name)
            self.assertLessEqual(len(re.search(r'^description: "(.+)"$', text, re.M).group(1)), 500, f)
            self.assertEqual(text.count("## Before you start"), 1, f)

    def test_every_file_left_is_read_by_another_skill(self):
        self.assertEqual({f.parent.name for f in SKILLS}, set(links.LINKS))
        for skill, (reads, leaves) in links.LINKS.items():
            text = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
            self.assertEqual(text, links.put(skill, text), f"{skill}: run scripts/sync_shared.py")
            self.assertTrue("**Next:**" in text, skill)
            for name in leaves.split():
                if name not in links.COMMON:
                    self.assertTrue(set(links.readers(name, links.LINKS)) - {skill}, f"{skill} leaves {name}, nobody reads it")
            for name in reads.split():
                self.assertTrue(any(name in w.split() for _, w in links.LINKS.values()), f"{skill} reads {name}, nobody leaves it")

    def test_copies_match_shared(self):
        for source, target in sync_shared.pairs():
            self.assertEqual(source.read_bytes(), target.read_bytes(), target)

    def test_every_file_a_skill_names_is_inside_it(self):
        for f in SKILLS:
            text = f.read_text(encoding="utf-8")
            if "scripts/desk.py" in text:
                self.assertTrue((f.parent / "scripts/desk.py").exists(), f)
            if "`templates/`" in text:
                self.assertTrue((f.parent / "templates").is_dir(), f)
            for old in ("memory/", "brain/", "`rules/`", "in this repo"):
                self.assertNotIn(old, text, f"{f}: {old}")

    def test_never_say_list_stops_at_the_next_label_and_times_are_listed(self):
        sys.path.insert(0, str(ROOT / "shared"))
        import datetime
        import desk
        rules = 'We never say: that x is bad, "cheap"\nWe sound: "warm"\n'
        self.assertEqual(desk.banned(rules, "We never say"), (["cheap"], ["that x is bad"]))
        self.assertEqual(desk.banned('> **We will not say:** "a" · «b»\n> **We count:** "c"', "We will not say")[0], ["a", "b"])
        self.assertEqual(desk.banned("We never say:\n- cheap\n- that others are worse than us\n", "We never say"),
                         (["cheap"], ["that others are worse than us"]))
        r = desk.check("Open at 18:30", [], [], datetime.date(2027, 1, 1))
        self.assertEqual((r["times"], r["no_source"]), ([("18:30", 1)], []))

    def test_every_skill_mentioned_exists(self):
        names = {f.parent.name for f in SKILLS}
        listed = set(re.findall(r"\(skills/([\w-]+)/", (ROOT / "README.md").read_text(encoding="utf-8")))
        self.assertEqual(names, listed)

    def test_every_skill_named_in_a_launch_exists(self):
        names = {f.parent.name for f in SKILLS}
        rows = re.findall(r"^\| [\w: ]+ \| ([^|]+) \| no \|$", (ROOT / "shared/templates/launch.md").read_text(encoding="utf-8"), re.M)
        self.assertEqual(len(rows), 9)
        for row in rows:
            for name in row.strip().split(", then "):
                self.assertIn(name, names)

    def test_a_fact_without_a_date_is_flagged(self):
        sys.path.insert(0, str(ROOT / "shared"))
        import datetime
        import desk
        fact = {"id": "F1", "approved_wording": "40 shops", "numbers": "40", "scope": "all", "valid_until": ""}
        result = desk.check("We work with 40 shops.", [fact], [], datetime.date(2027, 1, 1))
        self.assertEqual(len(result["expired"]), 1)

    def test_words_we_decided_not_to_say_are_found(self):
        sys.path.insert(0, str(ROOT / "shared"))
        import datetime
        import desk
        launch = '**We will not say:** "number one" (no proof) \u00b7 "never lose a lesson"\n**We count:** sign-ups\n'
        never = desk.banned(launch, "We will not say")[0]
        self.assertEqual(never, ["number one", "never lose a lesson"])
        self.assertEqual(desk.banned("We never say: cheap, easy\n", "We never say")[0], ["cheap", "easy"])
        self.assertEqual(desk.banned("We never say: \n", "We never say"), ([], []))
        empty = (ROOT / "shared/templates/launch.md").read_text(encoding="utf-8")
        self.assertEqual(desk.banned(empty, "We will not say"), ([], []))
        draft = "1. We are the number one tool.\nThe class at 18:30 is full.\nWe have 5 shops."
        result = desk.check(draft, [], [], datetime.date(2027, 1, 1), never)
        self.assertEqual(result["never"], [("number one", 1)])
        self.assertEqual(result["no_source"], [("5", 3)])

    def test_the_counting_script_runs(self):
        jobs = ROOT / "tests/jobs.csv"
        for skill in ("marketing-setup", "impact-report"):
            r = subprocess.run([sys.executable, str(ROOT / "skills" / skill / "scripts/desk.py"), "plan", str(jobs)],
                               capture_output=True, text=True, encoding="utf-8")
            self.assertIn("NEEDED NOW: 10", r.stdout, r.stderr)


if __name__ == "__main__":
    unittest.main()
