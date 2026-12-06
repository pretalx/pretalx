"""V2-071 (SubmissionOrgaSerializer.create) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Số người duyệt được gán (assigned_reviewers), Số thẻ gắn kèm (tags)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Thời lượng bài nộp (get_duration), Ngôn ngữ nội dung (content_locale), Ảnh đính kèm (image)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.api.serializers import submission as sub_ser_mod
from pretalx.api.serializers.submission import SubmissionOrgaSerializer

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _setup(monkeypatch, *, locale="en"):
    captured = {}
    created_sub = SimpleNamespace(
        assigned_reviewers=SimpleNamespace(set=MagicMock()),
    )

    def fake_submission(**kwargs):
        captured["submission_kwargs"] = dict(kwargs)
        return created_sub

    def fake_create_submission(*, submission, user, orga, tags):
        captured["create_call"] = {
            "submission": submission,
            "user": user,
            "orga": orga,
            "tags": tags,
        }
        return submission

    monkeypatch.setattr(sub_ser_mod, "Submission", fake_submission)
    monkeypatch.setattr(sub_ser_mod, "create_submission", fake_create_submission)

    user = SimpleNamespace(pk=1)
    ser = SimpleNamespace(
        event=SimpleNamespace(locale=locale),
        context={"request": SimpleNamespace(user=user)},
        _store_image=MagicMock(),
    )
    return ser, created_sub, user, captured

def test_v2_071_bb_01_all_optional_fields_provided(monkeypatch):
    ser, created_sub, user, captured = _setup(monkeypatch, locale="en")
    t1, r1, img = object(), object(), object()

    result = SubmissionOrgaSerializer.create(
        ser,
        {
            "title": "Talk",
            "get_duration": 45,
            "content_locale": "vi",
            "tags": [t1],
            "assigned_reviewers": [r1],
            "image": img,
        },
    )

    assert result is created_sub
    assert captured["submission_kwargs"] == {
        "title": "Talk",
        "duration": 45,
        "content_locale": "vi",
    }
    assert captured["create_call"] == {
        "submission": created_sub,
        "user": user,
        "orga": True,
        "tags": [t1],
    }
    created_sub.assigned_reviewers.set.assert_called_once_with([r1])
    ser._store_image.assert_called_once_with(created_sub, img)

def test_v2_071_bb_02_minimal_validated_data_uses_defaults(monkeypatch):
    ser, created_sub, user, captured = _setup(monkeypatch, locale="en")

    result = SubmissionOrgaSerializer.create(ser, {"title": "Talk"})

    assert result is created_sub
    assert captured["submission_kwargs"] == {"title": "Talk", "content_locale": "en"}
    assert captured["create_call"]["tags"] == ()
    assert captured["create_call"]["user"] is user
    created_sub.assigned_reviewers.set.assert_not_called()
    ser._store_image.assert_not_called()

def test_v2_071_bb_03_empty_content_locale_and_falsy_image(monkeypatch):
    ser, created_sub, _, captured = _setup(monkeypatch, locale="de")

    result = SubmissionOrgaSerializer.create(
        ser, {"title": "Talk", "content_locale": "", "image": ""}
    )

    assert result is created_sub
    assert captured["submission_kwargs"]["content_locale"] == "de"
    ser._store_image.assert_not_called()

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _setup_bva(monkeypatch):
    captured = {}
    created_sub = SimpleNamespace(
        assigned_reviewers=SimpleNamespace(set=MagicMock()),
    )
    monkeypatch.setattr(sub_ser_mod, "Submission", lambda **kw: created_sub)

    def fake_create_submission(*, submission, user, orga, tags):
        captured["tags"] = tags
        return submission

    monkeypatch.setattr(sub_ser_mod, "create_submission", fake_create_submission)
    ser = SimpleNamespace(
        event=SimpleNamespace(locale="en"),
        context={"request": SimpleNamespace(user=SimpleNamespace(pk=1))},
        _store_image=MagicMock(),
    )
    return ser, created_sub, captured

def test_v2_071_bb_04_empty_reviewers_and_empty_tags_boundary(monkeypatch):
    ser, created_sub, captured = _setup_bva(monkeypatch)

    SubmissionOrgaSerializer.create(
        ser, {"title": "Talk", "assigned_reviewers": [], "tags": []}
    )

    created_sub.assigned_reviewers.set.assert_called_once_with([])
    assert captured["tags"] == ()

def test_v2_071_bb_05_single_reviewer_and_single_tag_near_boundary(monkeypatch):
    ser, created_sub, captured = _setup_bva(monkeypatch)
    r1, t1 = object(), object()

    SubmissionOrgaSerializer.create(
        ser, {"title": "Talk", "assigned_reviewers": [r1], "tags": [t1]}
    )

    created_sub.assigned_reviewers.set.assert_called_once_with([r1])
    assert captured["tags"] == [t1]
