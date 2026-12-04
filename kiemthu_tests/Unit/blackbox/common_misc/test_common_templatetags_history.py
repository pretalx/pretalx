from types import SimpleNamespace

import pytest
from django.db import models

from pretalx.common.tables import BooleanColumn
from pretalx.common.templatetags.history import change_row
from pretalx.common.text.diff import render_diff
from pretalx.submission.models import Submission


def _ctx(event=True):
    ev = SimpleNamespace(locale="en") if event else None
    return {"request": SimpleNamespace(event=ev)}


LOG = SimpleNamespace(content_object=None)


def test_U010_BB_01():
    change = {"old": 1, "new": 2, "old_display": "AI", "new_display": "Web", "label": "track"}
    assert change_row(_ctx(), "track", change, LOG) == {
        "rows": [{"label": "Track", "old": "AI", "new": "Web", "question": None}],
        "field": "track",
    }


def test_U010_BB_02():
    change = {"field": models.BooleanField(), "old": False, "new": True}
    row = change_row(_ctx(event=False), "is_featured", change, LOG)["rows"][0]
    assert (row["label"], row["old"], row["new"]) == ("Is_featured", BooleanColumn.FALSE_MARK, BooleanColumn.TRUE_MARK)


def test_U010_BB_03():
    q = SimpleNamespace(question="t-shirt size")
    change = {"question": q, "choices": {"en": "English", "de": "German"}, "old": ["en"], "new": ["en", "de"]}
    row = change_row(_ctx(), "question-1", change, LOG)["rows"][0]
    assert (row["label"], row["old"], row["new"]) == ("t-shirt size", "English", "English, German")


def test_U010_BB_04():
    row = change_row(_ctx(), "tags", {"old": None, "new": ["a", "b"]}, LOG)["rows"][0]
    assert (row["label"], row["old"], row["new"]) == ("Tags", "", "a, b")


def test_U010_BB_05():
    sub = Submission(state="submitted")
    log = SimpleNamespace(content_object=sub)
    row = change_row(_ctx(), "state", {"old": "submitted", "new": "accepted"}, log)["rows"][0]
    assert row["old"] == Submission(state="submitted").get_state_display()
    assert row["new"] == Submission(state="accepted").get_state_display()
    assert sub.state == "submitted"


def test_U010_BB_06():
    result = change_row(_ctx(), "title", {"old": {"en": "Hi"}, "new": {"en": "Hello"}}, LOG)
    rows = result["rows"]
    assert len(rows) == 1
    assert (rows[0]["language"], rows[0]["label"], rows[0]["rowspan"]) == ("en", "Title", 1)
    assert rows[0]["diff_data"] == render_diff("Hi", "Hello")


def test_U010_BB_07():
    change = {"field": models.FileField(), "old": "a.pdf", "new": "b.pdf"}
    row = change_row(_ctx(), "file", change, LOG)["rows"][0]
    assert row["preformatted"] is True
    assert str(row["diff_data"]["old_html"]).startswith("<pre>")
    assert str(row["diff_data"]["new_html"]).startswith("<pre>")


def test_U010_BB_08():
    log = SimpleNamespace(content_object=Submission())
    row = change_row(_ctx(event=False), "abstract", {"old": "Hello world", "new": "Hello there"}, log)["rows"][0]
    assert row["label"] == "Abstract"
    assert row["preformatted"] is False
    assert row["diff_data"] == render_diff("Hello world", "Hello there", markdown=True)


@pytest.mark.xfail(reason="NGHI LỖI: change_row IndexError khi old/new đều là dict rỗng", strict=True)
def test_U010_BB_09():
    result = change_row(_ctx(), "title", {"old": {}, "new": {}}, LOG)
    assert isinstance(result["rows"], list)


def test_U010_BB_10():
    rows = change_row(_ctx(), "title", {"old": "Hi", "new": {"de": "Hallo"}}, LOG)["rows"]
    assert len(rows) == 1
    assert (rows[0]["language"], rows[0]["old"], rows[0]["label"], rows[0]["rowspan"]) == ("de", "Hi", "Title", 1)
    assert rows[0]["diff_data"] == render_diff("Hi", "Hallo")


def test_U010_BB_11():
    rows = change_row(_ctx(), "title", {"old": "Hi", "new": {"en": "Hello", "de": "Hallo"}}, LOG)["rows"]
    assert len(rows) == 2
    assert {r["language"] for r in rows} == {"en", "de"}
    assert next(r for r in rows if r["language"] == "en")["old"] == "Hi"
    assert (rows[0]["label"], rows[0]["rowspan"]) == ("Title", 2)
