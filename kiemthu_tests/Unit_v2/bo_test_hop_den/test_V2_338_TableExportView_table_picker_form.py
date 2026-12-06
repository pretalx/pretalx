"""V2-338 (TableExportView.table_picker_form) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): choices
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.export_table_class
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import uuid
from types import SimpleNamespace
import pytest
from django.core.files.base import ContentFile
from django.http import FileResponse, HttpResponse
from freezegun import freeze_time
from pretalx.common.forms.exports import TablePickerForm
from pretalx.orga.views.exports import (
    ExportDownloadMixin,
    HtmlExportDownloadView,
    TableExportView,
)
from tests.factories import CachedFileFactory, EventFactory, TableExportFactory
from tests.utils import make_orga_user, make_request, make_view
from tests.factories import EventFactory, TeamFactory, UserFactory
from tests.utils import make_orga_user

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.fixture
def event():
    return EventFactory(name="Demo")

@pytest.fixture
def orga_user(event):
    return make_orga_user(event)

@pytest.fixture
def make_reviewer(event):
    """Tạo user thuộc một team reviewer của event."""

    def _make(tracks=(), user=None, **team_kwargs):
        team_kwargs.setdefault("can_change_submissions", False)
        team = TeamFactory(
            organiser=event.organiser, all_events=True, is_reviewer=True, **team_kwargs
        )
        user = user or UserFactory()
        team.members.add(user)
        if tracks:
            team.limit_tracks.set(tracks)
        return user

    return _make

PATCH = "pretalx.orga.views.exports."

CACHE_KEY = "schedule_export_cached_file"

def _table(name):
    return type(name, (), {})

def _queryset(event, mocker, usable):
    mocker.patch(PATCH + "usable_export_tables", return_value=[_table(n) for n in usable])
    request = make_request(event, user=make_orga_user(event))
    return set(make_view(TableExportView, request).get_queryset())

def _picker(table_class, choices):
    view = make_view(TableExportView, make_request(None))
    view.__dict__["export_table_class"] = table_class
    view.__dict__["export_table_choices"] = choices
    return view.table_picker_form

class _Export(ExportDownloadMixin):
    def __init__(self, name):
        self.name = name

    def get_export_name(self):
        return self.name

def _html_get(event, mocker, params=None):
    handle = mocker.patch.object(
        HtmlExportDownloadView, "handle_async_download", return_value=HttpResponse("async")
    )
    path = "/" + ("?" + "&".join(f"{k}={v}" for k, v in params.items()) if params else "")
    request = make_request(event, user=make_orga_user(event), path=path)
    response = make_view(HtmlExportDownloadView, request).get(request, event.slug)
    return response, handle

def test_V2_338_BB_01():
    assert _picker(_table("SubmissionTable"), [("SubmissionTable", "Sessions")]) is None

@pytest.mark.parametrize('choices', [[('SubmissionTable', 'Sessions'), ('SpeakerTable', 'Speakers')]], ids=['V2-338-BB-02'])
def test_table_picker_form(choices):
    form = _picker(None, choices)
    assert isinstance(form, TablePickerForm)
    assert list(form.fields["table"].choices) == choices

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('choices', [[], [('SubmissionTable', 'Sessions')]], ids=['V2-338-BB-03', 'V2-338-BB-04'])
def test_table_picker_form_bva(choices):
    form = _picker(None, choices)
    assert isinstance(form, TablePickerForm)
    assert list(form.fields["table"].choices) == choices
