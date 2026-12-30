#!/usr/bin/env python3
"""The counting behind the skills. Claude does the reading and the judging.

  python3 scripts/desk.py plan   jobs.csv --hours 40 [--new-country]
  python3 scripts/desk.py find   published/ --old 2 --also "two,deux" --about "countr,pays"
  python3 scripts/desk.py rank   ideas.csv
  python3 scripts/desk.py count  mentions.csv
  python3 scripts/desk.py check  draft.md --memory marketing/ [--today 2026-12-08]
  python3 scripts/desk.py impact impact.csv

Plain Python, nothing to install. Nothing is sent anywhere by this script.
"""
import argparse
import csv
import datetime
import difflib
import io
import pathlib
import re
import sys
import unicodedata


def rows(path, needed):
    """Read a CSV, also one saved by a French or German Excel, with semicolons."""
    try:
        text = pathlib.Path(path).read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise SystemExit(f"{path}: in Excel, save it again as 'CSV UTF-8'")
    first = text.split("\n", 1)[0]
    reader = csv.DictReader(io.StringIO(text), delimiter=";" if first.count(";") > first.count(",") else ",")
    missing = [c for c in needed if c not in (reader.fieldnames or [])]
    if missing:
        raise SystemExit(f"{path}: missing column(s): {', '.join(missing)}")
    return [{k: (v or "").strip() for k, v in r.items() if isinstance(v, (str, type(None))) and k} for r in reader]


# ---- plan -------------------------------------------------------------------

SHARE = 0.25     # share of a job that stays human when AI makes the first version: checking or improving it
KEEP = 3         # jobs one person can really hold alone


def plan(jobs, new_country=False):
    """Who does each marketing job. The same rules run the web page."""
    out = {"you": [], "ai": [], "expert": [], "not now": []}
    for j in jobs:
        hours = float(j["hours_week"]) + (float(j.get("new_country_hours") or 0) if new_country else 0)
        yes = {k: j[k].lower() == "yes" for k in ("needed_now", "only_you", "can_check")}
        if not yes["needed_now"]:
            part = "not now"
        elif yes["only_you"]:
            part = "you"
        elif yes["can_check"]:
            part = "ai"
        else:
            part = "expert"
        out[part].append((j["job"], hours))
    total = lambda part: sum(h for _, h in out[part])
    return {"jobs": out, "before": sum(total(k) for k in out if k != "not now"),
            "yours": total("you") + SHARE * total("ai"),
            "experts": SHARE * total("expert"),
            "too_many": len(out["you"]) > KEEP,
            "first_expert": max(out["expert"], key=lambda x: x[1])[0] if out["expert"] else None}


# ---- rank -------------------------------------------------------------------

def rank(ideas, first_max=3):
    """Score = 2 x value - effort - risk. Risk 5: never. No owner or low score: later."""
    out = {"first": [], "later": [], "never": []}
    scored = []
    for i in ideas:
        v, e, r = (int(i[k]) for k in ("value", "effort", "risk"))
        if not all(1 <= n <= 5 for n in (v, e, r)):
            raise SystemExit(f"{i['idea']}: value, effort and risk go from 1 to 5")
        scored.append((2 * v - e - r, r, i))
    for score, risk, i in sorted(scored, key=lambda s: (-s[0], s[1])):
        if risk == 5:
            out["never"].append((score, i, "risk 5: a mistake harms a person or breaks the law"))
            continue
        why = [] if i["owner"] else ["no owner"]
        if score < 0:
            why.append("not now: effort and risk are higher than the value")
        elif score < 3:
            why.append("too little value for the effort and risk")
        if not why and len(out["first"]) >= first_max:
            why.append(f"{first_max} ideas are already first")
        part = "later" if why else "first"
        if i["measured_before"].lower() != "yes":
            why.append("measure the current time before starting")
        out[part].append((score, i, "; ".join(why)))
    return out


# ---- count ------------------------------------------------------------------

def _plain(text):
    return " ".join(re.findall(r"\w+", text.lower()))


def stories(mentions, alike=0.8):
    """Group copies: same country, and headlines that are nearly the same."""
    groups = []
    for m in mentions:
        key = _plain(m["headline"])
        for g in groups:
            if g["country"] == m["country"] and difflib.SequenceMatcher(None, g["key"], key).ratio() >= alike:
                g["mentions"].append(m)
                break
        else:
            groups.append({"country": m["country"], "key": key, "mentions": [m]})
    return sorted(groups, key=lambda g: -len(g["mentions"]))


# ---- check ------------------------------------------------------------------

# 61,000 or 61.000 or 61 000 (as in French), 4.5, 91%, and digits of any script, such as \u0663\u0661
NUMBER = r"(?:\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?!\d)|\d+(?:[.,\u066b\u066c]\d+)*)(?:\s?[%\u066a])?"


def _nfc(text):
    """One spelling for accents: text copied from a PDF can store 'ô' as two characters."""
    return unicodedata.normalize("NFC", text)


def _num(text):
    """One spelling for each number: '61 000', '61.000' and '61,000' all give '61000'."""
    t = "".join(str(unicodedata.digit(c)) if c.isdigit() else c for c in text)
    t = t.replace("\u066a", "%").replace("\u066b", ".").replace("\u066c", ",")
    return re.sub(r"\s", "", re.sub(r"[.,\s](?=\d{3}(?!\d))", "", t))


def _valid(fact, today):
    """A fact without a readable end date is not approved for today."""
    try:
        return datetime.date.fromisoformat(fact["valid_until"]) >= today
    except ValueError:
        return False


def banned(text, label):
    """After a label such as "We never say:", the words to search, and the parts to read by hand.

    Words in quotes are searched. A list with no quotes at all: its short parts, up to 3 words, are searched."""
    start = r"[>*_\- \t]*"
    m = re.search(r"^" + start + re.escape(label) + r"[*_ \t]*:[*_ \t]*(.*(?:\n(?!" + start
                  + r"[^\W\d_][^:\n]{0,40}:|[> \t]*\n|#).*)*)", text, re.M | re.I)
    body = m.group(1) if m else ""
    parts = [p.strip(" -*>.\t") for p in re.findall(
        r'(?:"[^"\n]*"|\u201c[^\u201d\n]*\u201d|\u00ab[^\u00bb\n]*\u00bb|(?<=\d),(?=\d)|[^,;\u00b7\n])+', body)]
    quoted = any(re.search(r'["\u201c\u00ab]', p) for p in parts)
    words, by_hand = [], []
    for part in filter(None, parts):
        q = re.match(r'["\u201c\u00ab]\s*(.+?)\s*["\u201d\u00bb]', part)
        if q:
            words.append(q.group(1))
        elif not quoted and len(part.split()) <= 3:
            words.append(part)
        else:
            by_hand.append(part)
    return words, by_hand


def _no_list_or_time(line):
    """Leave out '1.' at the start of a line and times such as 18:30: times are listed apart."""
    line = re.sub(r"^(\s*(?:[-*]\s+)?)\d{1,2}[.)](?=\s)", r"\1", line)
    return re.sub(r"(?<!\d)\d{1,2}:\d{2}(?!\d)", "", line)


def check(draft, facts, proof_words, today, never=()):
    """Numbers without an approved fact, facts past their date, words that need proof."""
    known = {}
    for f in facts:
        for n in f["numbers"].split(";"):
            if n.strip():
                known.setdefault(_num(n), []).append(f)
    found = {"no_source": [], "expired": [], "matched": [], "words": [], "never": [], "times": []}
    for number, line in enumerate(_nfc(draft).splitlines(), 1):
        found["times"] += [(m.group(0), number) for m in re.finditer(r"(?<!\d)\d{1,2}:\d{2}(?!\d)", line)]
        for m in re.finditer(NUMBER, _no_list_or_time(line)):
            n, where = _num(m.group(0)), number
            if n not in known:
                found["no_source"].append((m.group(0).strip(), where))
                continue
            live = [f for f in known[n] if _valid(f, today)]
            kind = "matched" if live else "expired"
            found[kind].append((m.group(0).strip(), (live or known[n])[0]))
        for w in proof_words:
            if re.search(r"(?<!\w)" + re.escape(_nfc(w)) + r"(?!\w)", line, re.I):
                found["words"].append((w, number))
        for w in never:
            if re.search(r"(?<!\w)" + re.escape(_nfc(w)) + r"(?!\w)", line, re.I):
                found["never"].append((w, number))
    return found


def proof_words(brand_rules):
    m = re.search(r"^Words that need proof:\s*(.+)$", brand_rules, re.M)
    return [w.strip() for w in m.group(1).split(",") if w.strip()] if m else []


# ---- impact -----------------------------------------------------------------

def impact(workflows):
    """Hours saved, split by where the 'before' figure comes from. Never added together."""
    out = {"measured": [], "estimated": [], "to confirm": [], "not measured": []}
    for w in workflows:
        source, checking = w["before_source"].lower(), w["after_includes_checking"].lower()
        if source not in ("measured", "estimated") or not w["before_minutes"] or not w["after_minutes"] \
                or checking == "no":
            out["not measured"].append((w, None))
            continue
        hours = int(w["runs"]) * (float(w["before_minutes"]) - float(w["after_minutes"])) / 60
        out[source if checking == "yes" else "to confirm"].append((w, hours))
    return out


# ---- find -------------------------------------------------------------------

def find(folder, old, also=(), about=()):
    """Lines with the old value, lines on the subject without it, files with neither, files not read."""
    out = {"value": [], "subject": [], "neither": [], "not read": []}
    old, also, about = _num(old), [_nfc(w) for w in also], [_nfc(w) for w in about]
    for f in sorted(p for p in pathlib.Path(folder).rglob("*") if p.is_file() and not p.name.startswith(".")):
        name, hit = f.relative_to(folder).as_posix(), False
        if f.suffix.lower() not in (".md", ".txt", ".html"):
            out["not read"].append(name)
            continue
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:      # one old file must not stop the whole search
            out["not read"].append(name)
            continue
        for n, line in enumerate(_nfc(text).splitlines(), 1):
            low = line.lower()
            value = any(_num(m.group(0)) == old for m in re.finditer(NUMBER, line)) \
                or any(re.search(r"(?<!\w)" + re.escape(w.lower()) + r"(?!\w)", low) for w in also)
            if value or any(w.lower() in low for w in about):
                out["value" if value else "subject"].append((name, n, line.strip()))
                hit = True
        if not hit:
            out["neither"].append(name)
    return out


# ---- command line -----------------------------------------------------------

def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    p = argparse.ArgumentParser(description="The counting behind the skills.")
    p.add_argument("job", choices=["plan", "find", "rank", "count", "check", "impact"])
    p.add_argument("file")
    p.add_argument("--hours", type=float, default=40, help="plan: hours you have for marketing each week")
    p.add_argument("--new-country", action="store_true", help="plan: add the hours of one more country")
    p.add_argument("--memory", default="marketing")
    p.add_argument("--today", default=datetime.date.today().isoformat())
    p.add_argument("--old", help="find: the old value, such as 2")
    p.add_argument("--also", default="", help="find: the same value in words, separated by commas")
    p.add_argument("--about", default="", help="find: beginnings of words for the subject, separated by commas")
    a = p.parse_args(argv)

    if a.job == "plan":
        r = plan(rows(a.file, ["job", "needed_now", "only_you", "can_check", "hours_week"]), a.new_country)
        print(f"NEEDED NOW: {r['before']:g} hours a week. You have {a.hours:g}")
        for part, title in (("you", "ONLY YOU"), ("ai", "AI MAKES IT, YOU CHECK"),
                            ("expert", "AI MAKES IT, AN EXPERT IMPROVES IT"), ("not now", "NOT NOW")):
            print(f"{title} ({len(r['jobs'][part])})")
            for name, hours in r["jobs"][part]:
                print(f"  {name} · {hours:g} hours")
        print(f"YOUR WEEK AFTER: {r['yours']:g} hours, counting {SHARE:.0%} of each job you check")
        print(f"EXPERTS: {r['experts']:g} hours, counting {SHARE:.0%} of each job they improve")
        if r["yours"] > a.hours:
            print(f"  {r['yours'] - a.hours:g} hours too many: move a job to not now")
        if r["too_many"]:
            print(f"  More than {KEEP} jobs only you can do: choose {KEEP}")
        print(f"FIRST EXPERT TO FIND: {r['first_expert'] or 'nobody, you can check everything'}")

    elif a.job == "find":
        if not a.old:
            p.error("find needs --old")
        if not pathlib.Path(a.file).is_dir():
            p.error(f"{a.file} is not a folder")
        split = lambda t: [w.strip() for w in t.split(",") if w.strip()]
        r = find(a.file, a.old, split(a.also), split(a.about))
        files = {x[0] for part in ("value", "subject") for x in r[part]} | set(r["neither"])
        print(f"{len(files)} texts read")
        for part, title in (("value", f"HAS THE OLD VALUE {a.old}"),
                            ("subject", "ABOUT THE SUBJECT, WITHOUT THAT VALUE: read these too")):
            print(f"{title} ({len(r[part])} lines)")
            for name, n, line in r[part]:
                print(f"  {name}:{n} · {line}")
        print(f"NEITHER ({len(r['neither'])}), open these once: {', '.join(r['neither']) or 'none'}")
        print(f"NOT READ, only .md, .txt and .html saved as UTF-8 are ({len(r['not read'])}): {', '.join(r['not read']) or 'none'}")

    elif a.job == "rank":
        result = rank(rows(a.file, ["idea", "value", "effort", "risk", "owner", "measured_before"]))
        for part in ("first", "later", "never"):
            print(f"{part.upper()} ({len(result[part])})")
            for score, i, note in result[part]:
                print(f"  {i['idea']} · score {score} (value {i['value']}, effort {i['effort']}, risk {i['risk']})"
                      f" · owner: {i['owner'] or 'none'}{' · ' + note if note else ''}")

    elif a.job == "count":
        data = rows(a.file, ["date", "country", "outlet_type", "headline", "summary", "names_us"])
        groups = stories(data)
        print(f"{len(data)} mentions, {len(groups)} stories, {len(data) - len(groups)} copies")
        for g in groups:
            m = g["mentions"][0]
            ours = "yes" if any(x["names_us"].lower() == "yes" for x in g["mentions"]) else "no"
            print(f"  {len(g['mentions'])} x {g['country']} · {m['headline']} · names us: {ours}")
            for other in sorted({x["headline"] for x in g["mentions"]} - {m["headline"]}):
                print(f"      also: {other}")

    elif a.job == "check":
        mem = pathlib.Path(a.memory)
        facts = rows(mem / "facts.csv", ["id", "approved_wording", "numbers", "scope", "valid_until"])
        read = lambda name: (mem / name).read_text(encoding="utf-8") if (mem / name).exists() else ""
        rules, launch = read("brand-rules.md"), read("launch.md")
        words = proof_words(rules)
        ours, theirs = banned(rules, "We never say"), banned(launch, "We will not say")
        never, by_hand = sorted({w.lower() for w in ours[0] + theirs[0]}), ours[1] + theirs[1]
        if not rules:
            print("NO brand-rules.md: words that need proof were not checked")
        r = check(pathlib.Path(a.file).read_text(encoding="utf-8"), facts, words,
                  datetime.date.fromisoformat(a.today), never)
        # Line numbers only: a draft can hold personal details, and they should not be copied around.
        print(f"NO APPROVED SOURCE ({len(r['no_source'])})")
        for n, line in r["no_source"]:
            print(f"  {n} · line {line}")
        print(f"OUT OF DATE ({len(r['expired'])})")
        for n, f in r["expired"]:
            print(f"  {n} · {f['id']} valid until: {f['valid_until'] or 'no date given'}")
        print(f"WORDS THAT NEED PROOF ({len(r['words'])})")
        for w, line in r["words"]:
            print(f"  {w} · line {line}")
        print(f"WORDS YOU DECIDED NOT TO SAY ({len(r['never'])})")
        for w, line in r["never"]:
            print(f"  {w} · line {line}")
        if by_hand:
            print("  not searched, read by hand: " + " · ".join(by_hand))
        print(f"TIMES, not checked ({len(r['times'])})" + (": " if r["times"] else "")
              + " · ".join(f"{t}, line {line}" for t, line in r["times"]))
        print(f"SAME NUMBER AS AN APPROVED FACT ({len(r['matched'])}): not checked yet, read each one in its sentence")
        for n, f in r["matched"]:
            print(f"  {n} · {f['id']}, about {f['scope']}: {f['approved_wording']}")

    else:
        r = impact(rows(a.file, ["workflow", "runs", "before_minutes", "after_minutes", "after_includes_checking",
                                  "before_source", "errors_before", "errors_after", "cost_usd"]))
        for part in ("measured", "estimated", "to confirm", "not measured"):
            total = sum(h for _, h in r[part] if h is not None)
            print(part.upper() + (f": {total:.1f} hours" if part in ("measured", "estimated") else f" ({len(r[part])})"))
            for w, h in r[part]:
                print(f"  {w['workflow']} · {w['runs']} runs" + (f" · {h:.1f} hours" if h is not None else "")
                      + f" · errors {w['errors_before'] or '?'} before, {w['errors_after'] or '?'} after · USD {w['cost_usd'] or '?'}"
                      + (f" · before was {w['before_source']}, ask if checking time is included" if part == "to confirm" else "")
                      + (" · CHECKING TIME NOT INCLUDED" if w["after_includes_checking"].lower() == "no" else ""))
            costs = [float(w["cost_usd"]) for w, _ in r[part] if w["cost_usd"]]
            missing = len(r[part]) - len(costs)
            print("  cost: " + (f"USD {sum(costs):,.0f}" if costs else "not known")
                  + (f", {missing} not known" if costs and missing else ""))


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        raise SystemExit(f"A number or a date is empty or badly written ({e}). "
                         "Use 2.5 for a number and 2027-12-31 for a date")
