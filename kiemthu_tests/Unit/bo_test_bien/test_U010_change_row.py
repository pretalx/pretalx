# U010 (change_row) — Bộ test Biên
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
