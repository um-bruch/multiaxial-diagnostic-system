"""These instruments must not carry the publisher's question wording (see testcenter/NOTICE.md)."""
import json
import re
from pathlib import Path

import pytest

TESTS = Path(__file__).resolve().parents[1] / "_data" / "testcenter" / "tests"
WITHHELD = ["sdq_self", "whodas12", "rcads_25", "mdq", "crafft", "dast10", "dsm5_xc_parent", "pid5bf", "cries8",
            "aq10", "cssrs", "isi", "ocir", "pq16", "scared_c", "sss8", "scoff", "snap_iv_26", "phq_a"]
PLACEHOLDER = {"de": "Wortlaut siehe Originalbogen", "en": "See the original form for the wording"}


@pytest.mark.parametrize("name", WITHHELD)
def test_question_wording_is_not_included(name):
    d = json.loads((TESTS / f"{name}.json").read_text(encoding="utf-8"))
    assert d["item_text_withheld"] is True
    questions = [*d["items"], *d.get("impact_items", []), *([d["impairment_item"]] if "impairment_item" in d else [])]
    assert questions and all(q["text"] == PLACEHOLDER for q in questions)
    assert all("sub_questions_if_yes" not in q or "Originalbogen" in q["sub_questions_if_yes"]["de"] for q in questions)
    assert d["source_url"] in d["instructions"]["de"] and d["source_url"] in d["instructions"]["en"]


def test_main_application_does_not_include_question_wording():
    d = json.loads((TESTS.parents[1] / "translations.json").read_text(encoding="utf-8"))
    for lang, marker in (("de", "Wortlaut siehe Originalbogen"), ("en", "see the original form for the wording")):
        texts = [v for k, v in d[lang].items() if re.fullmatch(r"whodas_item_\d+_text|(?:pid5|cc)_[a-z_]+_item_\d+", k)]
        assert len(texts) == 71 and all(marker in v for v in texts)
