"""V2-385 (SubmissionInfoForm.clean_tags) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.cleaned_data.get("tags")`, `self.instance._state.adding`, `self.instance.tags.filter(is_public=False)` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.submission.interfaces.forms.submission import SubmissionInfoForm


def _make_form(cleaned_data, adding, private_tags=()):
    filter_mock = MagicMock(return_value=private_tags)
    form = SimpleNamespace(
        cleaned_data=cleaned_data,
        instance=SimpleNamespace(
            _state=SimpleNamespace(adding=adding),
            tags=SimpleNamespace(filter=filter_mock),
        ),
    )
    return form, filter_mock


def test_V2_385_BB_01_missing_tags_adding_true():
    form, filter_mock = _make_form(cleaned_data={}, adding=True)
    assert SubmissionInfoForm.clean_tags(form) == set()
    filter_mock.assert_not_called()


def test_V2_385_BB_02_public_tags_adding_true():
    form, filter_mock = _make_form(cleaned_data={"tags": ["pub1"]}, adding=True)
    assert SubmissionInfoForm.clean_tags(form) == {"pub1"}
    filter_mock.assert_not_called()


def test_V2_385_BB_03_none_tags_adding_false_merges_private():
    form, filter_mock = _make_form(
        cleaned_data={"tags": None}, adding=False, private_tags=["priv1"]
    )
    assert SubmissionInfoForm.clean_tags(form) == {"priv1"}
    filter_mock.assert_called_once_with(is_public=False)


def test_V2_385_BB_04_public_tags_adding_false_no_private():
    form, filter_mock = _make_form(
        cleaned_data={"tags": ["pub1"]}, adding=False, private_tags=[]
    )
    assert SubmissionInfoForm.clean_tags(form) == {"pub1"}
    filter_mock.assert_called_once_with(is_public=False)


def test_V2_385_BB_05_public_and_private_tags_merged_without_duplicates():
    form, filter_mock = _make_form(
        cleaned_data={"tags": ["pub1", "shared"]},
        adding=False,
        private_tags=["priv1", "shared"],
    )
    assert SubmissionInfoForm.clean_tags(form) == {"pub1", "priv1", "shared"}
    filter_mock.assert_called_once_with(is_public=False)
