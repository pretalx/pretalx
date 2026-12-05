"""V2-225 (DedraftMixin.get_form_kwargs) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.dedraft_submission` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-225 (DedraftMixin.get_form_kwargs) — Bộ test Hộp đen (Phân hoạch)
from types import SimpleNamespace

import pytest

from pretalx.cfp.flow.base import DedraftMixin

pytestmark = pytest.mark.unit


class _BaseFormView:
    def get_form_kwargs(self):
        return {"initial": {}}


class _DedraftView(DedraftMixin, _BaseFormView):
    pass


def test_v2_225_bb_01_with_dedraft_submission_adds_key():
    draft_obj = SimpleNamespace(code="DRAFT1")
    view = _DedraftView()
    view.dedraft_key = "submission"
    view.dedraft_submission = draft_obj

    result = view.get_form_kwargs()

    assert result == {"initial": {}, "submission": draft_obj}


def test_v2_225_bb_02_without_dedraft_submission_keeps_base_kwargs():
    view = _DedraftView()
    view.dedraft_key = "submission"
    view.dedraft_submission = None

    result = view.get_form_kwargs()

    assert result == {"initial": {}}
    assert "submission" not in result
