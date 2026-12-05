"""Build the printable kit: dist/*.docx and dist/*.pdf from the markdown in kit/.

    python tools/build.py            # needs pandoc; PDFs also need LibreOffice (soffice)

Outputs:
  dist/GPAK_AI_adoption_kit.docx / .pdf   the whole kit in one document
  dist/staff_decision_guide.pdf           the decision guide, English then Kiswahili, to print
  kit/02_risk_register.md                 the register as a table, sorted by inherent risk
"""

from __future__ import annotations

import csv
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "kit"
DIST = ROOT / "dist"
ORDER = [
    "01_ai_use_policy.md",
    "02_risk_register.md",
    "03_staff_decision_guide.md",
    "03b_mwongozo_wa_wafanyakazi_kiswahili.md",
    "04_evaluation_template.md",
    "05_dpia_screening.md",
    "06_approved_uses_register.md",
    "07_legal_references.md",
]


def level(score: int) -> str:
    return "High" if score >= 15 else "Medium" if score >= 8 else "Low"


def register_markdown() -> str:
    with (KIT / "02_risk_register.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["score"] = int(r["likelihood"]) * int(r["impact"])
        r["residual"] = int(r["residual_likelihood"]) * int(r["residual_impact"])
    rows.sort(key=lambda r: (-r["score"], r["id"]))
    lines = [
        "---",
        'title: "AI risk register"',
        'subtitle: "GPAK Girls · Draft v0.2 · generated from 02_risk_register.csv"',
        "---",
        "",
        (
            "Likelihood and impact are scored 1 (low) to 5 (high). Risk = likelihood × impact: "
            "15 or more is high, 8 to 14 medium, under 8 low. The register is reviewed by the "
            "advisory committee at least once a year."
        ),
        "",
        "| ID | Risk and example | Controls and owner | Score before → after |",
        "|--------|-------------------------------------|-------------------------------------|------------|",
    ]
    for r in rows:
        act = f" Act: {r['legal_link']}." if r["legal_link"] else ""
        lines.append(
            f"| {r['id']} | **{r['risk']}.** *{r['example']}.*{act} "
            f"| {r['controls']}. Owner: {r['owner']}. "
            f"| {r['score']} → {r['residual']} ({level(r['score']).lower()} → "
            f"{level(r['residual']).lower()}) |"
        )
    high = sum(level(r["score"]) == "High" for r in rows)
    high_after = sum(level(r["residual"]) == "High" for r in rows)
    lines += [
        "",
        (
            f"{len(rows)} risks: {high} high before controls, {high_after} high after. The risks "
            "that stay highest after controls are the ones where a single mistake by one person "
            "could expose a girl (R01, R02). That is why the policy's core rule is a plain "
            "prohibition and the incident steps ask for same-day reporting."
        ),
        "",
    ]
    return "\n".join(lines)


def strip_front_matter(text: str) -> tuple[str, str]:
    m = re.match(r"---\n(.*?)\n---\n", text, flags=re.DOTALL)
    if not m:
        return "", text
    title = re.search(r'title: "([^"]+)"', m.group(1))
    sub = re.search(r'subtitle: "([^"]+)"', m.group(1))
    head = f"# {title.group(1)}\n\n" if title else ""
    head += f"*{sub.group(1)}*\n\n" if sub else ""
    return head, text[m.end() :]


def combined(names: list[str], title: str) -> str:
    parts = [f'---\ntitle: "{title}"\n---\n']
    for name in names:
        head, body = strip_front_matter((KIT / name).read_text())
        body = re.sub(r"^(#{1,5}) ", r"#\1 ", body, flags=re.MULTILINE)  # nest under the doc title
        body = re.sub(r"\[([^\]]+)\]\(\d\w*\.md\)", r"\1", body)  # cross-file links: plain text
        parts.append(head + body + "\n\n\\newpage\n")
    return "\n".join(parts)


def pandoc(markdown: str, out: Path) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        f.write(markdown)
    subprocess.run(["pandoc", f.name, "-o", str(out)], check=True)


def to_pdf(docx: Path) -> None:
    if not shutil.which("soffice"):
        print("soffice not found: skipping PDF")
        return
    subprocess.run(
        ["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(DIST), str(docx)],
        check=True,
        capture_output=True,
    )


def main() -> int:
    (KIT / "02_risk_register.md").write_text(register_markdown())
    DIST.mkdir(exist_ok=True)
    kit = DIST / "GPAK_AI_adoption_kit.docx"
    pandoc(combined(ORDER, "AI adoption kit for GPAK Girls (draft for review)"), kit)
    guide = DIST / "staff_decision_guide.docx"
    pandoc(
        combined(
            ["03_staff_decision_guide.md", "03b_mwongozo_wa_wafanyakazi_kiswahili.md"],
            "Can I use AI for this? / Je, naweza kutumia AI?",
        ),
        guide,
    )
    for d in (kit, guide):
        to_pdf(d)
    guide.unlink()  # the guide is for printing; the PDF is the deliverable
    for p in sorted(DIST.iterdir()):
        print(f"{p.relative_to(ROOT)}  {p.stat().st_size // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
