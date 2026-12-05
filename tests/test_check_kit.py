from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import check_kit


def test_citations_found_and_policy_sections_ignored():
    text = "Under s.49(1) and s.25(d), see policy s.4 and Policy s.8."
    assert check_kit.act_sections_cited(text) == {49, 25}


def test_quoted_sections_read_from_table_rows():
    refs = "| s.33 | quote |\n| s.49(1) | quote |\nnot a row s.12"
    assert check_kit.sections_quoted(refs) == {33, 49}


def test_unquoted_citation_is_reported(tmp_path, monkeypatch):
    kit = tmp_path / "kit"
    kit.mkdir()
    (kit / "07_legal_references.md").write_text("| s.33 | quote |\n")
    (kit / "01.md").write_text("Children's data, s.33. Transfers, s.49(1).")
    monkeypatch.setattr(check_kit, "KIT", kit)
    monkeypatch.setattr(check_kit, "REFERENCES", kit / "07_legal_references.md")
    problems: list[str] = []
    check_kit.check_citations(problems)
    assert problems == ["01.md: cites s.49, which is not quoted in 07_legal_references.md"]


def test_register_rejects_bad_scores_and_owners(tmp_path, monkeypatch):
    path = tmp_path / "r.csv"
    header = ",".join(check_kit.COLUMNS)
    path.write_text(
        header + "\nR1,risk,ex,2,2,ctrl,Director,3,3,\nR2,risk,ex,6,1,ctrl,Someone,1,1,\n"
    )
    monkeypatch.setattr(check_kit, "REGISTER", path)
    problems: list[str] = []
    check_kit.check_register(problems)
    assert "R1: residual risk is higher than inherent risk" in problems
    assert "R2: likelihood=6 is outside 1-5" in problems
    assert "R2: owner 'Someone' is not a named role" in problems


def test_the_kit_itself_passes():
    assert check_kit.main() == 0
