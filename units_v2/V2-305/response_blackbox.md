# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-305` (`WriteSessionMailForm.__init__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/interfaces/forms/compose.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_305_WriteSessionMailForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số ngôn ngữ của sự kiện (event.locales) | Số lượng phần tử (bước nhảy 1) | 2 ngôn ngữ | 0, 1, 2 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Danh sách bài nộp đã lọc (filtered_submissions), Trạng thái có bộ lọc (has_filters).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số ngôn ngữ của sự kiện (event.locales) | P1: tối đa 1 ngôn ngữ (không gán gợi ý đa ngôn ngữ); P2: từ 2 ngôn ngữ trở lên (gán gợi ý đa ngôn ngữ) | không có |
| Danh sách bài nộp đã lọc (filtered_submissions) | P1: None (dùng danh sách rỗng mặc định); P2: khác None (giữ nguyên danh sách truyền vào) | không có |
| Trạng thái có bộ lọc (has_filters) | P1: False (mặc định); P2: True | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-305-BB-01` | Phân hoạch | event.locales: P1 (["en"]); filtered_submissions: P1 (None); has_filters: P1 (False) | event có 1 locale "en", 2 submissions; stub super().__init__, submitters_for_event, filter_reachable | WriteSessionMailForm.__init__(form, event=event) | filtered_submissions là event.submissions.none(); has_filters is False; submissions.choices khớp danh sách; subject.help_text giữ nguyên; warnings == []; label_from_instance(obj) trả về obj.get_display_name() | Đúng như kết quả mong đợi | **Pass** |
| `V2-305-BB-02` | Phân hoạch | event.locales: P2 (["en", "de"]); filtered_submissions: P2 (custom_qs); has_filters: P2 (True) | event có 2 locales ["en", "de"], truyền filtered_submissions=custom_qs, has_filters=True | WriteSessionMailForm.__init__(form, event=event, filtered_submissions=custom_qs, has_filters=True) | filtered_submissions is custom_qs; has_filters is True; subject.help_text chứa hướng dẫn đa ngôn ngữ; warnings == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-305-BB-03` | Cận biên | len(event.locales) = 0 (1 - 1, P1) | event.locales = [], subject.help_text = "" ban đầu | WriteSessionMailForm.__init__(form, event=event) | subject.help_text == "" (không gán hướng dẫn đa ngôn ngữ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-305-BB-04` | Biên | len(event.locales) = 1 (biên ngưỡng > 1, P1) | event.locales = ["en"], subject.help_text = "" ban đầu | WriteSessionMailForm.__init__(form, event=event) | subject.help_text == "" (không gán hướng dẫn đa ngôn ngữ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-305-BB-05` | Cận biên | len(event.locales) = 2 (1 + 1, P2) | event.locales = ["en", "de"], subject.help_text = "" ban đầu | WriteSessionMailForm.__init__(form, event=event) | subject.help_text được gán chuỗi hướng dẫn đa ngôn ngữ | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_305_WriteSessionMailForm___init.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_305_WriteSessionMailForm___init.py
"""V2-305 (WriteSessionMailForm.__init__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.locales
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): filtered_submissions, has_filters
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.mail.interfaces.forms import compose as compose_module
from pretalx.mail.interfaces.forms.compose import (
    WriteMailBaseForm,
    WriteSessionMailForm,
)

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_event(locales, submissions=()):
    none_marker = ["NONE_QS"]
    subs_mgr = SimpleNamespace(
        none=lambda: none_marker,
        order_by=lambda field: list(submissions),
    )
    return SimpleNamespace(locales=list(locales), submissions=subs_mgr), none_marker

def _stub_dependencies(monkeypatch, ordered_speakers):
    def fake_super_init(self, *args, event=None, **kwargs):
        self.fields = {
            "submissions": SimpleNamespace(choices=[]),
            "speakers": SimpleNamespace(queryset=None, label_from_instance=None),
            "subject": SimpleNamespace(help_text=""),
        }

    reachable_qs = SimpleNamespace(order_by=lambda expr: ordered_speakers)
    monkeypatch.setattr(WriteMailBaseForm, "__init__", fake_super_init)
    monkeypatch.setattr(compose_module, "submitters_for_event", lambda ev, include_bare=True: ["RAW"])
    monkeypatch.setattr(compose_module, "filter_reachable", lambda qs: reachable_qs)

def test_V2_305_BB_01_single_locale_default_filters(monkeypatch):
    s1 = SimpleNamespace(code="ABC1", title="Alpha")
    s2 = SimpleNamespace(code="DEF2", title="Beta")
    event, none_marker = _make_event(["en"], submissions=[s1, s2])
    ordered_speakers = ["SPK_ORDERED"]
    _stub_dependencies(monkeypatch, ordered_speakers)

    form = WriteSessionMailForm.__new__(WriteSessionMailForm)
    WriteSessionMailForm.__init__(form, event=event)

    assert form.event is event
    assert form.filtered_submissions is none_marker
    assert form.has_filters is False
    assert form.fields["submissions"].choices == [("ABC1", "Alpha"), ("DEF2", "Beta")]
    assert form.fields["speakers"].queryset is ordered_speakers
    assert form.fields["speakers"].label_from_instance(
        SimpleNamespace(get_display_name=lambda: "Alice")
    ) == "Alice"
    assert form.fields["subject"].help_text == ""
    assert form.warnings == []

def test_V2_305_BB_02_multi_locale_custom_filtered_submissions(monkeypatch):
    event, _ = _make_event(["en", "de"], submissions=[])
    ordered_speakers = ["SPK_ORDERED"]
    _stub_dependencies(monkeypatch, ordered_speakers)
    custom_qs = ["CUSTOM_SUBS"]

    form = WriteSessionMailForm.__new__(WriteSessionMailForm)
    WriteSessionMailForm.__init__(
        form, event=event, filtered_submissions=custom_qs, has_filters=True
    )

    assert form.filtered_submissions is custom_qs
    assert form.has_filters is True
    assert "multiple languages" in str(form.fields["subject"].help_text)
    assert form.warnings == []

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _init_with_locales(monkeypatch, locales):
    event = SimpleNamespace(
        locales=list(locales),
        submissions=SimpleNamespace(none=lambda: [], order_by=lambda field: []),
    )

    def fake_super_init(self, *args, event=None, **kwargs):
        self.fields = {
            "submissions": SimpleNamespace(choices=[]),
            "speakers": SimpleNamespace(queryset=None, label_from_instance=None),
            "subject": SimpleNamespace(help_text=""),
        }

    monkeypatch.setattr(WriteMailBaseForm, "__init__", fake_super_init)
    monkeypatch.setattr(compose_module, "submitters_for_event", lambda ev, include_bare=True: [])
    monkeypatch.setattr(
        compose_module,
        "filter_reachable",
        lambda qs: SimpleNamespace(order_by=lambda expr: []),
    )

    form = WriteSessionMailForm.__new__(WriteSessionMailForm)
    WriteSessionMailForm.__init__(form, event=event)
    return form

def test_V2_305_BB_03_near_boundary_zero_locales(monkeypatch):
    form = _init_with_locales(monkeypatch, [])
    assert form.fields["subject"].help_text == ""

def test_V2_305_BB_04_boundary_one_locale(monkeypatch):
    form = _init_with_locales(monkeypatch, ["en"])
    assert form.fields["subject"].help_text == ""

def test_V2_305_BB_05_near_boundary_two_locales(monkeypatch):
    form = _init_with_locales(monkeypatch, ["en", "de"])
    assert "multiple languages" in str(form.fields["subject"].help_text)
```
