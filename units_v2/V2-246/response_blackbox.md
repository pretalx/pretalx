# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-246` (`settings_keys`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/log.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_246_settings_keys.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng biểu mẫu (forms) | Số lượng phần tử (bước nhảy 1) | 1 biểu mẫu | 0 biểu mẫu (min, không thể < 0), 1 biểu mẫu (biên >= 1), 2 biểu mẫu (cận biên trên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Thuộc tính Meta của biểu mẫu (form.Meta), Danh sách trường JSON (form.Meta.json_fields), Danh sách trường cài đặt (form.Meta.hierarkey_fields).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số lượng biểu mẫu (forms) | P1: 0 biểu mẫu → trả về []; P2: từ 1 biểu mẫu trở lên → gom khóa theo thứ tự | không có |
| Danh sách trường JSON (form.Meta.json_fields) | P1: không khai báo → bỏ qua; P2: từ điển {tên: đường_dẫn} → thêm 'đường_dẫn.tên' | không có |
| Danh sách trường cài đặt (form.Meta.hierarkey_fields) | P1: không khai báo → bỏ qua; P2: bộ tên trường → thêm 'settings.tên' | không có |
| Thuộc tính Meta của biểu mẫu (form.Meta) | P1: có lớp Meta | P2: lớp biểu mẫu không có Meta → ném AttributeError |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-246-BB-01` | Phân hoạch | số biểu mẫu: P2; json_fields: P2; hierarkey_fields: P2; Meta: P1 | FormA.Meta.json_fields={'a':'p'}, FormA.Meta.hierarkey_fields=('b',) | settings_keys(FormA) | Trả về ['p.a','settings.b'] (json trước hierarkey) | Đúng như kết quả mong đợi | **Pass** |
| `V2-246-BB-02` | Phân hoạch | số biểu mẫu: P2; json_fields: P1; hierarkey_fields: P1; Meta: P1 | FormA.Meta không khai báo json_fields/hierarkey_fields | settings_keys(FormA) | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-246-BB-03` | Phân hoạch | Meta: P2 | class không có Meta | settings_keys(object) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-246-BB-04` | Biên | số biểu mẫu: P1 (0 biểu mẫu, min, không thể < 0) | - | settings_keys() | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-246-BB-05` | Biên | số biểu mẫu: P2 (1 biểu mẫu, biên >= 1) | FormA.Meta.json_fields={'heading_font':'display_settings'} | settings_keys(FormA) | Trả về ['display_settings.heading_font'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-246-BB-06` | Cận biên | số biểu mẫu: P2 (2 biểu mẫu, cận biên trên) | FormA json {'a':'p'} + hierarkey ('b',); FormB hierarkey ('c',) | settings_keys(FormA, FormB) | Trả về ['p.a','settings.b','settings.c'] (json trước hierarkey, theo thứ tự form) | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_246_settings_keys.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_246_settings_keys.py
"""V2-246 (settings_keys) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): số form
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): form.Meta.json_fields, form.Meta.hierarkey_fields, form.Meta
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.core.files import File
from django.core.files.base import ContentFile
from django.db.models import ManyToManyField
from django.utils.html import escape
from i18nfield.strings import LazyI18nString
from pretalx.common.language import get_locale_name
from pretalx.common.log import (
    activitylog_object_parts,
    resolve_log_changes,
    settings_form_fields,
    settings_keys,
    settings_snapshot,
)
from pretalx.common.models import ActivityLog
from pretalx.event.models import Event
from pretalx.person.models import SpeakerProfile
from tests.factories import (
    AnswerFactory,
    AnswerOptionFactory,
    EventFactory,
    MailTemplateFactory,
    QuestionFactory,
    QueuedMailFactory,
    ReviewFactory,
    RoomFactory,
    SubmissionCommentFactory,
    SubmissionFactory,
    TagFactory,
    TrackFactory,
    UserFactory,
)

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _make_form(json_fields=None, hierarkey_fields=None):
    attrs = {}
    if json_fields is not None:
        attrs["json_fields"] = json_fields
    if hierarkey_fields is not None:
        attrs["hierarkey_fields"] = hierarkey_fields
    return type("DynForm", (), {"Meta": type("Meta", (), attrs)})

@pytest.mark.parametrize('forms, expected', [([_make_form({'a': 'p'}, ('b',))], ['p.a', 'settings.b']), ([_make_form()], [])], ids=['V2-246-BB-01', 'V2-246-BB-02'])
def test_settings_keys(forms, expected):
    assert settings_keys(*forms) == expected

def test_V2_246_BB_03():
    with pytest.raises(AttributeError):
        settings_keys(object)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

@pytest.mark.parametrize('forms, expected', [([], []), ([_make_form({'heading_font': 'display_settings'})], ['display_settings.heading_font']), ([_make_form({'a': 'p'}, ('b',)), _make_form(hierarkey_fields=('c',))], ['p.a', 'settings.b', 'settings.c'])], ids=['V2-246-BB-04', 'V2-246-BB-05', 'V2-246-BB-06'])
def test_settings_keys_bva(forms, expected):
    assert settings_keys(*forms) == expected
```
