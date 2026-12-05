# U010 (change_row) — Bộ test Biên & Cận biên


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
