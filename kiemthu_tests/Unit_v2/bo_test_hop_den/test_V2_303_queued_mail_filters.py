"""V2-303 (queued_mail_filters) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): context (context.get("sent"))
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from pretalx.common.tables.filters import SearchFilter

from pretalx.mail.domain.queries import search_mails

from pretalx.mail.interfaces.filters import (
    MailStatusFilter,
    MailTrackFilter,
    queued_mail_filters,
)

pytestmark = pytest.mark.unit

def test_V2_303_BB_01_missing_sent_key_includes_status_filter():
    filters = queued_mail_filters({})

    assert len(filters) == 3
    assert isinstance(filters[0], SearchFilter)
    assert filters[0]._search is search_mails
    assert isinstance(filters[1], MailStatusFilter)
    assert filters[1].name == "status"
    assert filters[1].field == "computed_state"
    assert filters[1].with_counts is True
    assert isinstance(filters[2], MailTrackFilter)
    assert filters[2].name == "track"
    assert filters[2].field == "submissions__track"
    assert filters[2].count_attr == "mail_count"
    assert filters[2].distinct is True

def test_V2_303_BB_02_sent_false_includes_status_filter():
    filters = queued_mail_filters({"sent": False})

    assert len(filters) == 3
    assert isinstance(filters[0], SearchFilter)
    assert isinstance(filters[1], MailStatusFilter)
    assert isinstance(filters[2], MailTrackFilter)

def test_V2_303_BB_03_sent_true_excludes_status_filter():
    filters = queued_mail_filters({"sent": True})

    assert len(filters) == 2
    assert isinstance(filters[0], SearchFilter)
    assert isinstance(filters[1], MailTrackFilter)
