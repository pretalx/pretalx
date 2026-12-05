"""V2-225 (DedraftMixin.get_form_kwargs) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.dedraft_submission
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
