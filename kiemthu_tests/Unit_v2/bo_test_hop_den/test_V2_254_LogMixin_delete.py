"""V2-254 (LogMixin.delete) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): skip_log, self.log_parent, self.log_prefix, log_kwargs
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.common.models.mixins import LogMixin


class _BaseDeleteModel:
    def delete(self, *args, **kwargs):
        return (1, {"dummy.Model": 1})


class _DummyLogModel(LogMixin, _BaseDeleteModel):
    def __init__(self, log_prefix="pretalx.question.option", log_parent=None):
        self.log_prefix = log_prefix
        self.log_parent = log_parent


def test_V2_254_BB_01():
    question = SimpleNamespace(log_action=MagicMock())
    opt = _DummyLogModel(log_prefix="pretalx.question.option", log_parent=question)
    res = opt.delete()
    assert isinstance(res, tuple)
    question.log_action.assert_called_once_with("pretalx.question.option.delete")


def test_V2_254_BB_02():
    question = SimpleNamespace(log_action=MagicMock())
    opt = _DummyLogModel(log_prefix="pretalx.question.option", log_parent=question)
    user = SimpleNamespace(pk=1, email="user@example.org")
    opt.delete(log_kwargs={"person": user, "orga": True})
    question.log_action.assert_called_once_with(
        "pretalx.question.option.delete", person=user, orga=True
    )


def test_V2_254_BB_03():
    question = SimpleNamespace(log_action=MagicMock())
    opt = _DummyLogModel(log_prefix="pretalx.question.option", log_parent=question)
    opt.delete(skip_log=True)
    question.log_action.assert_not_called()


def test_V2_254_BB_04():
    sub = _DummyLogModel(log_prefix="pretalx.submission", log_parent=None)
    res = sub.delete()
    assert isinstance(res, tuple)


def test_V2_254_BB_05():
    opt = _DummyLogModel(log_prefix="pretalx.question.option", log_parent=object())
    res = opt.delete()
    assert isinstance(res, tuple)


def test_V2_254_BB_06():
    question = SimpleNamespace(log_action=MagicMock())
    opt = _DummyLogModel(log_prefix=None, log_parent=question)
    opt.delete()
    question.log_action.assert_not_called()
