# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-338` (`TableExportView.table_picker_form`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/exports.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_338_TableExportView_table_picker_form.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lựa chọn bảng xuất (self.export_table_choices) | Số lượng phần tử (bước nhảy 1) | 2 lựa chọn | 0 lựa chọn (rỗng, không thể < 0); 1 lựa chọn |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Lớp bảng xuất đã chọn (self.export_table_class).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Lớp bảng xuất đã chọn (self.export_table_class) | P1: đã chọn lớp bảng (khác None); P2: chưa chọn lớp bảng (None) | Không có |
| Danh sách lựa chọn bảng xuất (self.export_table_choices) | P1: danh sách rỗng (0 lựa chọn); P2: danh sách có ít nhất 1 lựa chọn (>= 1 lựa chọn) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-338-BB-01` | Phân hoạch | self.export_table_class: P1 | view.export_table_class=SubmissionTable | view.table_picker_form | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-338-BB-02` | Phân hoạch | self.export_table_class: P2 | export_table_class=None; export_table_choices=[('SubmissionTable','Sessions'),('SpeakerTable','Speakers')] | view.table_picker_form | Instance TablePickerForm với choices == export_table_choices (2 mục) | Đúng như kết quả mong đợi | **Pass** |
| `V2-338-BB-03` | Biên | choices: 0 | export_table_class=None; export_table_choices=[] | view.table_picker_form | TablePickerForm với choices rỗng (không None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-338-BB-04` | Cận biên | choices: 1 | export_table_class=None; export_table_choices=[('SubmissionTable','Sessions')] | view.table_picker_form | TablePickerForm với 1 choice | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_338_TableExportView_table_picker_form.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_338_TableExportView_table_picker_form.py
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
```
