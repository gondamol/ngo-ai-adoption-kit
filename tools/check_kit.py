"""Consistency checks for the kit. Run: python tools/check_kit.py (exit 1 on any problem).

1. Every section of the Data Protection Act cited anywhere in the kit is quoted
   in kit/07_legal_references.md ("policy s.4" means the policy's own section).
2. The risk register has the expected columns, unique ids, scores from 1 to 5,
   residual risk no higher than inherent risk, and owners who are named roles.
3. Every relative link between kit documents points at a file that exists.
4. The Kiswahili decision guide asks the same number of questions as the English one.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "kit"
REFERENCES = KIT / "07_legal_references.md"
REGISTER = KIT / "02_risk_register.csv"
COLUMNS = [
    "id", "risk", "example", "likelihood", "impact", "controls", "owner",
    "residual_likelihood", "residual_impact", "legal_link",
]  # fmt: skip
ROLES = {
    "Director", "Data Protection Lead", "MEAL lead", "Programme lead", "Safeguarding focal person",
}  # fmt: skip
# "s.49(1)" or "s.25(d)" -> section 49 / 25. Skip the policy's own "policy s.4".
CITATION = re.compile(r"(?<![Pp]olicy )(?<![Pp]olicy  )\bs\.(\d+)")
LINK = re.compile(r"\]\(([^)#:]+\.(?:md|csv))\)")


def act_sections_cited(text: str) -> set[int]:
    return {int(n) for n in CITATION.findall(text)}


def sections_quoted(references: str) -> set[int]:
    return {int(n) for n in re.findall(r"^\| s\.(\d+)", references, flags=re.MULTILINE)}


def check_citations(problems: list[str]) -> None:
    quoted = sections_quoted(REFERENCES.read_text())
    for path in sorted(KIT.glob("*")):
        if path == REFERENCES:
            continue
        for n in sorted(act_sections_cited(path.read_text()) - quoted):
            problems.append(f"{path.name}: cites s.{n}, which is not quoted in {REFERENCES.name}")


def check_register(problems: list[str]) -> list[dict]:
    with REGISTER.open(newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            problems.append(f"{REGISTER.name}: columns {reader.fieldnames} != {COLUMNS}")
            return []
        rows = list(reader)
    ids = [r["id"] for r in rows]
    if len(ids) != len(set(ids)):
        problems.append(f"{REGISTER.name}: duplicate ids")
    for r in rows:
        scores = {}
        for k in ("likelihood", "impact", "residual_likelihood", "residual_impact"):
            try:
                scores[k] = int(r[k])
            except ValueError:
                problems.append(f"{r['id']}: {k} is not a whole number")
                continue
            if not 1 <= scores[k] <= 5:
                problems.append(f"{r['id']}: {k}={scores[k]} is outside 1-5")
        if len(scores) == 4 and (
            scores["residual_likelihood"] * scores["residual_impact"]
            > scores["likelihood"] * scores["impact"]
        ):
            problems.append(f"{r['id']}: residual risk is higher than inherent risk")
        if r["owner"] not in ROLES:
            problems.append(f"{r['id']}: owner '{r['owner']}' is not a named role")
        if not r["controls"].strip():
            problems.append(f"{r['id']}: no controls")
    return rows


def check_links(problems: list[str]) -> None:
    for path in sorted(KIT.glob("*.md")) + [ROOT / "README.md"]:
        for target in LINK.findall(path.read_text()):
            if not (path.parent / target).exists():
                problems.append(f"{path.name}: link to missing file {target}")


def check_translation(problems: list[str]) -> None:
    def questions(name: str) -> int:
        return len(re.findall(r"^\*\*\d\. ", (KIT / name).read_text(), flags=re.MULTILINE))

    en = questions("03_staff_decision_guide.md")
    sw = questions("03b_mwongozo_wa_wafanyakazi_kiswahili.md")
    if en != sw or en == 0:
        problems.append(f"decision guide has {en} questions in English and {sw} in Kiswahili")


def main() -> int:
    problems: list[str] = []
    check_citations(problems)
    rows = check_register(problems)
    check_links(problems)
    check_translation(problems)
    for p in problems:
        print(f"PROBLEM: {p}")
    print(f"{len(rows)} risks, {len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
