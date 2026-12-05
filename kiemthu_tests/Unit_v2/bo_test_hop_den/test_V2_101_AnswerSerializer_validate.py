"""V2-101 (AnswerSerializer.validate) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): data['options'] – số phần tử khác nhau (len(set))
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, data] → question (data hoặc fallback instance), Input [self, data] → question.variant, data['answer_file'] (đuôi file), Input [self, data] → question.allowed_file_types
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework import exceptions
from pretalx.api.serializers.question import AnswerCreateSerializer, AnswerSerializer
from pretalx.submission.models import Answer, AnswerOption, QuestionTarget, QuestionVariant
from tests.factories import (
    AnswerOptionFactory,
    EventFactory,
    QuestionFactory,
    ReviewFactory,
    SubmissionFactory,
    UserFactory,
)
from tests.utils import make_api_request, make_orga_user

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.mark.django_db
@pytest.mark.parametrize('count, min_opt, max_opt, valid, msg', [(3, 2, 4, True, None)], ids=['U112-BB-01'])
def test_answer_serializer_multiple_options(count, min_opt, max_opt, valid, msg):
    event = EventFactory()
    q = QuestionFactory(
        event=event,
        variant=QuestionVariant.MULTIPLE,
        min_options=min_opt,
        max_options=max_opt,
    )
    opts = [AnswerOptionFactory(question=q) for _ in range(5)]
    ser = AnswerSerializer()
    data = {"question": q, "options": opts[:count]}
    if valid:
        assert ser.validate(data) == data
    else:
        with pytest.raises(exceptions.ValidationError) as exc:
            ser.validate(data)
        assert msg in str(exc.value.detail["options"])

@pytest.mark.django_db
def test_U112_BB_02():
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.FILE, allowed_file_types=["image/*"])
    ans = Answer(question=q)
    ser = AnswerSerializer(instance=ans, partial=True)
    data = {"answer_file": SimpleUploadedFile("photo.JPG", b"data")}
    assert ser.validate(data) == data

@pytest.mark.django_db
def test_U112_BB_03():
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.CHOICES, min_options=None, max_options=None)
    opts = [AnswerOptionFactory(question=q) for _ in range(5)]
    ser = AnswerSerializer()
    data = {"question": q, "options": opts}
    assert ser.validate(data) == data

@pytest.mark.django_db
def test_U112_BB_04():
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.MULTIPLE, min_options=3, max_options=None)
    o1 = AnswerOptionFactory(question=q)
    o2 = AnswerOptionFactory(question=q)
    ser = AnswerSerializer()
    with pytest.raises(exceptions.ValidationError) as exc:
        ser.validate({"question": q, "options": [o1, o1, o2]})
    assert "options" in exc.value.detail

@pytest.mark.django_db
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
    ids=["U112-BB-05", "U112-BB-06"],
)
def test_answer_serializer_file_invalid(allowed, filename, expected_msg):
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.FILE)
    q.allowed_file_types = allowed
    ser = AnswerSerializer()
    with pytest.raises(exceptions.ValidationError) as exc:
        ser.validate({"question": q, "answer_file": SimpleUploadedFile(filename, b"x")})
    assert expected_msg in str(exc.value.detail["answer_file"])

@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: token lạ trong allowed_file_types gây KeyError không được bắt",
    strict=True,
)
def test_U112_BB_07():
    event = EventFactory()
    q = QuestionFactory(event=event, variant=QuestionVariant.FILE, allowed_file_types=["foo/bar"])
    ser = AnswerSerializer()
    with pytest.raises(exceptions.ValidationError):
        ser.validate({"question": q, "answer_file": SimpleUploadedFile("a.pdf", b"x")})

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.django_db
@pytest.mark.parametrize('count, min_opt, max_opt, valid, msg', [(2, 2, 4, True, None), (4, 2, 4, True, None), (0, None, None, True, None), (1, 2, 4, False, 'You selected 1 options.'), (5, 2, 4, False, 'You selected 5 options.')], ids=['U112-BB-08', 'U112-BB-09', 'U112-BB-10', 'U112-BB-11', 'U112-BB-12'])
def test_answer_serializer_multiple_options_bva(count, min_opt, max_opt, valid, msg):
    event = EventFactory()
    q = QuestionFactory(
        event=event,
        variant=QuestionVariant.MULTIPLE,
        min_options=min_opt,
        max_options=max_opt,
    )
    opts = [AnswerOptionFactory(question=q) for _ in range(5)]
    ser = AnswerSerializer()
    data = {"question": q, "options": opts[:count]}
    if valid:
        assert ser.validate(data) == data
    else:
        with pytest.raises(exceptions.ValidationError) as exc:
            ser.validate(data)
        assert msg in str(exc.value.detail["options"])
