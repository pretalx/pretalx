"""V2-380 (signed_up_submission_codes) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `user.is_anonymous`, `event`, danh sách mã từ `signed_up_submissions_for_user(event, user)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.domain.queries import submission as sub_queries
from pretalx.submission.domain.queries.submission import signed_up_submission_codes


def _make_qs_stub(codes):
    distinct_mock = MagicMock(return_value=codes)
    values_list_mock = MagicMock(return_value=SimpleNamespace(distinct=distinct_mock))
    return SimpleNamespace(values_list=values_list_mock), values_list_mock, distinct_mock


def test_V2_380_BB_01_anonymous_user_returns_empty_set(monkeypatch):
    stub_fn = MagicMock()
    monkeypatch.setattr(sub_queries, "signed_up_submissions_for_user", stub_fn)

    event = SimpleNamespace(slug="demo")
    user = SimpleNamespace(is_anonymous=True)

    assert signed_up_submission_codes(event, user) == set()
    stub_fn.assert_not_called()


def test_V2_380_BB_02_authenticated_user_no_signups(monkeypatch):
    qs_stub, values_list_mock, distinct_mock = _make_qs_stub([])
    stub_fn = MagicMock(return_value=qs_stub)
    monkeypatch.setattr(sub_queries, "signed_up_submissions_for_user", stub_fn)

    event = SimpleNamespace(slug="demo")
    user = SimpleNamespace(is_anonymous=False)

    assert signed_up_submission_codes(event, user) == set()
    stub_fn.assert_called_once_with(event, user)
    values_list_mock.assert_called_once_with("code", flat=True)
    distinct_mock.assert_called_once_with()


def test_V2_380_BB_03_authenticated_user_with_signups(monkeypatch):
    qs_stub, values_list_mock, distinct_mock = _make_qs_stub(["ABC123", "XYZ789"])
    stub_fn = MagicMock(return_value=qs_stub)
    monkeypatch.setattr(sub_queries, "signed_up_submissions_for_user", stub_fn)

    event = SimpleNamespace(slug="demo")
    user = SimpleNamespace(is_anonymous=False)

    assert signed_up_submission_codes(event, user) == {"ABC123", "XYZ789"}
    stub_fn.assert_called_once_with(event, user)
    values_list_mock.assert_called_once_with("code", flat=True)
    distinct_mock.assert_called_once_with()
