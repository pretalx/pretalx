"""V2-101 (AnswerSerializer.validate) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): data['options'] – số phần tử khác nhau (len(set))
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, data] → question (data hoặc fallback instance), Input [self, data] → question.variant, data['answer_file'] (đuôi file), Input [self, data] → question.allowed_file_types
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework import exceptions
from pretalx.api.serializers.question import AnswerSerializer
from pretalx.submission.models import QuestionVariant


def _make_question(*, variant, min_options=None, max_options=None, allowed_file_types=None):
    return SimpleNamespace(
        variant=variant,
        min_options=min_options,
        max_options=max_options,
        allowed_file_types=allowed_file_types,
    )


def _make_options(count=5):
    return [MagicMock(name=f"opt_{i}") for i in range(count)]


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.mark.parametrize('count, min_opt, max_opt, valid, msg', [(3, 2, 4, True, None)], ids=['V2-101-BB-01'])
def test_answer_serializer_multiple_options(count, min_opt, max_opt, valid, msg):
    q = _make_question(
        variant=QuestionVariant.MULTIPLE,
        min_options=min_opt,
        max_options=max_opt,
    )
    opts = _make_options(5)
    ser = AnswerSerializer()
    data = {"question": q, "options": opts[:count]}
    if valid:
        assert ser.validate(data) == data
    else:
        with pytest.raises(exceptions.ValidationError) as exc:
            ser.validate(data)
        assert msg in str(exc.value.detail["options"])


def test_V2_101_BB_02():
    q = _make_question(variant=QuestionVariant.FILE, allowed_file_types=["image/*"])
    ans = SimpleNamespace(question=q)
    ser = AnswerSerializer(instance=ans, partial=True)
    data = {"answer_file": SimpleUploadedFile("photo.JPG", b"data")}
    assert ser.validate(data) == data


def test_V2_101_BB_03():
    q = _make_question(variant=QuestionVariant.CHOICES, min_options=None, max_options=None)
    opts = _make_options(5)
    ser = AnswerSerializer()
    data = {"question": q, "options": opts}
    assert ser.validate(data) == data


def test_V2_101_BB_04():
    q = _make_question(variant=QuestionVariant.MULTIPLE, min_options=3, max_options=None)
    o1, o2 = _make_options(2)
    ser = AnswerSerializer()
    with pytest.raises(exceptions.ValidationError) as exc:
        ser.validate({"question": q, "options": [o1, o1, o2]})
    assert "options" in exc.value.detail


@pytest.mark.parametrize(
    "allowed, filename, expected_msg",
    [
        (
            ["image/*"],
            "virus.exe",
            "This file type is not allowed for this question, it has to be one of: .png, .jpg, .jpeg, .gif, .webp",
        ),
        (None, "README", "This file type is not allowed for this question"),
    ],
    ids=["V2-101-BB-05", "V2-101-BB-06"],
)
def test_answer_serializer_file_invalid(allowed, filename, expected_msg):
    q = _make_question(variant=QuestionVariant.FILE, allowed_file_types=allowed)
    ser = AnswerSerializer()
    with pytest.raises(exceptions.ValidationError) as exc:
        ser.validate({"question": q, "answer_file": SimpleUploadedFile(filename, b"x")})
    assert expected_msg in str(exc.value.detail["answer_file"])


# NGHI LỖI: token lạ trong allowed_file_types gây KeyError không được bắt
def test_V2_101_BB_07():
    q = _make_question(variant=QuestionVariant.FILE, allowed_file_types=["foo/bar"])
    ser = AnswerSerializer()
    with pytest.raises(exceptions.ValidationError):
        ser.validate({"question": q, "answer_file": SimpleUploadedFile("a.pdf", b"x")})


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('count, min_opt, max_opt, valid, msg', [(2, 2, 4, True, None), (4, 2, 4, True, None), (0, None, None, True, None), (1, 2, 4, False, 'You selected 1 options.'), (5, 2, 4, False, 'You selected 5 options.')], ids=['V2-101-BB-08', 'V2-101-BB-09', 'V2-101-BB-10', 'V2-101-BB-11', 'V2-101-BB-12'])
def test_answer_serializer_multiple_options_bva(count, min_opt, max_opt, valid, msg):
    q = _make_question(
        variant=QuestionVariant.MULTIPLE,
        min_options=min_opt,
        max_options=max_opt,
    )
    opts = _make_options(5)
    ser = AnswerSerializer()
    data = {"question": q, "options": opts[:count]}
    if valid:
        assert ser.validate(data) == data
    else:
        with pytest.raises(exceptions.ValidationError) as exc:
            ser.validate(data)
        assert msg in str(exc.value.detail["options"])
