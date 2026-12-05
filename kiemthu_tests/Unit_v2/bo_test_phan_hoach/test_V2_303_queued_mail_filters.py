"""V2-303 (queued_mail_filters) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `context` (`context.get("sent")`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-303 (queued_mail_filters) — Bộ test Phân hoạch (Equivalence Partitioning)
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
