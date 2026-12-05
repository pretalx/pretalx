"""V2-253 (drop_sensitive_keys) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): độ sâu lồng
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): kiểu data, khóa
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from uuid import UUID
import pytest
from django.db import models
from i18nfield.strings import LazyI18nString
from pretalx.common.models import ActivityLog
from pretalx.common.models.mixins import LogMixin, drop_sensitive_keys
from pretalx.person.models import ProfilePicture
from pretalx.submission.models import Submission
from tests.factories import (
    AnswerOptionFactory,
    EventFactory,
    QuestionFactory,
    ReviewFactory,
    SubmissionFactory,
    TrackFactory,
    UserFactory,
)

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.mark.parametrize('data, expected', [({'title': 4, 'mail': {'host': 'h'}}, {'title': 4, 'mail': {'host': 'h'}}), ({'smtp_password_hint': 1, 'client_secret': 2, 'api_key': 3, 'password': 'x'}, {}), ('plain', 'plain')], ids=['U232-BB-01', 'U232-BB-02', 'U232-BB-03'])
def test_drop_sensitive_keys(data, expected):
    assert drop_sensitive_keys(data) == expected
    if data == "plain":
        assert drop_sensitive_keys(None) is None

@pytest.mark.xfail(reason="NGHI LỖI: không đệ quy vào list", strict=True)
def test_U232_BB_04():
    assert drop_sensitive_keys({"items": [{"password": "x"}]}) == {"items": [{}]}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('data, expected', [({'name': 'A', 'password': 'x'}, {'name': 'A'}), ({'mail': {'password': 'x', 'host': 'h'}}, {'mail': {'host': 'h'}}), ({'a': {'b': {'secret': 1, 'c': 2}}}, {'a': {'b': {'c': 2}}})], ids=['U232-BB-05', 'U232-BB-06', 'U232-BB-07'])
def test_drop_sensitive_keys_bva(data, expected):
    assert drop_sensitive_keys(data) == expected
    if data == "plain":
        assert drop_sensitive_keys(None) is None
