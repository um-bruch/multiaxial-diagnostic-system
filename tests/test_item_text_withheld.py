"""Nine instruments must not carry the publisher's question wording (see testcenter/NOTICE.md)."""
import json
from pathlib import Path

import pytest

TESTS = Path(__file__).resolve().parents[1] / "_data" / "testcenter" / "tests"
WITHHELD = ["sdq_self", "whodas12", "rcads_25", "mdq", "crafft", "dast10", "dsm5_xc_parent", "pid5bf", "cries8"]
PLACEHOLDER = {"de": "Wortlaut siehe Originalbogen", "en": "See the original form for the wording"}


@pytest.mark.parametrize("name", WITHHELD)
def test_question_wording_is_not_included(name):
    d = json.loads((TESTS / f"{name}.json").read_text(encoding="utf-8"))
    assert d["item_text_withheld"] is True
    questions = [*d["items"], *d.get("impact_items", []), *([d["impairment_item"]] if "impairment_item" in d else [])]
    assert questions and all(q["text"] == PLACEHOLDER for q in questions)
    assert d["source_url"] in d["instructions"]["de"] and d["source_url"] in d["instructions"]["en"]
