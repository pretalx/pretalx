# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-063` (`CfPForm.clean_count_length_in`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/forms/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_063_CfPForm_clean_count_length_in.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Giới hạn max_length cấu hình | Số nguyên (bước nhảy 1) | 100 | So với giới hạn DB (200): 199, 200, 201 |
| Giới hạn min_length cấu hình | Số nguyên (bước nhảy 1) | 50 | So với giới hạn DB (200): 199, 200, 201 |
| Số trường trong self.instance.fields | Số lượng phần tử (bước nhảy 1) | 2 trường | 0 (không thể < 0), 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đơn vị đếm độ dài (`count_length_in`), Tên khóa trường cấu hình (`field_key`), Giới hạn DB của trường (`model_field.max_length`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Đơn vị đếm độ dài (count_length_in) | P1: khác 'chars' (vd 'words') → trả về ngay; P2: 'chars' → kiểm tra các trường | — |
| Số trường trong self.instance.fields | P1: 0 trường (rỗng); P2: từ 1 trường trở lên | — |
| Tên khóa trường cấu hình (field_key) | P1: ngoài CONFIGURABLE_LENGTH_FIELDS → bỏ qua; P2: thuộc CONFIGURABLE_LENGTH_FIELDS | — |
| Giới hạn DB của trường (model_field.max_length) | P1: không giới hạn (None hoặc 0) → bỏ qua; P2: có giới hạn dương (vd 200) | — |
| Giới hạn max_length cấu hình | P1: None hoặc <= model_field.max_length | P2: > model_field.max_length → ném ValidationError |
| Giới hạn min_length cấu hình | P1: None hoặc <= model_field.max_length | P2: > model_field.max_length → ném ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (13 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-063-BB-01` | Phân hoạch | count_length_in: P1 | instance.fields={'title': {'max_length': 500}} | cleaned_data={'count_length_in': 'words'} | Trả về 'words' (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-02` | Biên | Số trường trong self.instance.fields = 0 (P1) | instance.fields={} | cleaned_data={'count_length_in': 'chars'} | Trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-03` | Phân hoạch | count_length_in: P2; field_key: P1 | instance.fields={'unknown_field': {'max_length': 9999}} | cleaned_data={'count_length_in': 'chars'} | Bỏ qua khóa ngoài danh sách, trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-04` | Phân hoạch | count_length_in: P2; model_field.max_length: P1 | get_length_field('abstract').max_length=None; fields={'abstract': {'max_length': 5000}} | cleaned_data={'count_length_in': 'chars'} | Bỏ qua trường không có max_length, trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-05` | Cận biên | Số trường trong self.instance.fields = 1; max_length & min_length: P1 | get_length_field('title').max_length=200; fields={'title': {'min_length': 10, 'max_length': 150}} | cleaned_data={'count_length_in': 'chars'} | Trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-06` | Phân hoạch | max_length cấu hình: P2 (vượt giới hạn DB) | get_length_field('title').max_length=200; fields={'title': {'min_length': 10, 'max_length': 250}} | cleaned_data={'count_length_in': 'chars'} | Ném forms.ValidationError chứa 250 và 200 | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-07` | Phân hoạch | min_length cấu hình: P2 (vượt giới hạn DB) | get_length_field('title').max_length=200; fields={'title': {'min_length': 220, 'max_length': None}} | cleaned_data={'count_length_in': 'chars'} | Ném forms.ValidationError chứa 220 và 200 | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-08` | Cận biên | Giới hạn max_length cấu hình = 199 (200 - 1) | get_length_field('title').max_length=200 | fields={'title': {'max_length': 199}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-09` | Biên | Giới hạn max_length cấu hình = 200 (đúng biên) | get_length_field('title').max_length=200 | fields={'title': {'max_length': 200}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-10` | Cận biên | Giới hạn max_length cấu hình = 201 (200 + 1) | get_length_field('title').max_length=200 | fields={'title': {'max_length': 201}}, count_length_in='chars' | Ném forms.ValidationError | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-11` | Biên | Giới hạn min_length cấu hình = 200 (đúng biên) | get_length_field('title').max_length=200 | fields={'title': {'min_length': 200, 'max_length': None}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-12` | Cận biên | Giới hạn min_length cấu hình = 201 (200 + 1) | get_length_field('title').max_length=200 | fields={'title': {'min_length': 201, 'max_length': None}}, count_length_in='chars' | Ném forms.ValidationError | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-13` | Cận biên | Giới hạn min_length cấu hình = 199 (200 - 1) | get_length_field('title').max_length=200 | fields={'title': {'min_length': 199, 'max_length': None}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_063_CfPForm_clean_count_length_in.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_063_CfPForm_clean_count_length_in.py
"""V2-063 (CfPForm.clean_count_length_in) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Giới hạn max_length cấu hình, Giới hạn min_length cấu hình, Số trường trong self.instance.fields
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Đơn vị đếm độ dài (count_length_in), Tên khóa trường cấu hình (field_key), Giới hạn DB của trường (model_field.max_length)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django import forms
from pretalx.orga.forms import cfp as cfp_mod
from pretalx.orga.forms.cfp import CfPForm

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_form(count_length_in, fields):
    return SimpleNamespace(
        cleaned_data={"count_length_in": count_length_in},
        instance=SimpleNamespace(fields=fields),
    )

def test_v2_063_bb_01_words_skips_validation():
    form = _make_form("words", {"title": {"max_length": 500}})
    assert CfPForm.clean_count_length_in(form) == "words"

def test_v2_063_bb_02_chars_empty_fields():
    form = _make_form("chars", {})
    assert CfPForm.clean_count_length_in(form) == "chars"

def test_v2_063_bb_03_chars_non_configurable_field_skipped():
    form = _make_form("chars", {"unknown_field": {"max_length": 9999}})
    assert CfPForm.clean_count_length_in(form) == "chars"

def test_v2_063_bb_04_chars_model_field_without_max_length_skipped(monkeypatch):
    monkeypatch.setattr(
        cfp_mod,
        "get_length_field",
        lambda key: SimpleNamespace(max_length=None, verbose_name="Abstract"),
    )
    form = _make_form("chars", {"abstract": {"max_length": 5000}})
    assert CfPForm.clean_count_length_in(form) == "chars"

def test_v2_063_bb_05_chars_length_within_limit(monkeypatch):
    monkeypatch.setattr(
        cfp_mod,
        "get_length_field",
        lambda key: SimpleNamespace(max_length=200, verbose_name="Title"),
    )
    form = _make_form("chars", {"title": {"min_length": 10, "max_length": 150}})
    assert CfPForm.clean_count_length_in(form) == "chars"

def test_v2_063_bb_06_chars_max_length_exceeds_limit(monkeypatch):
    monkeypatch.setattr(
        cfp_mod,
        "get_length_field",
        lambda key: SimpleNamespace(max_length=200, verbose_name="Title"),
    )
    form = _make_form("chars", {"title": {"min_length": 10, "max_length": 250}})
    with pytest.raises(forms.ValidationError) as exc:
        CfPForm.clean_count_length_in(form)
    msg = str(exc.value)
    assert "250" in msg and "200" in msg

def test_v2_063_bb_07_chars_min_length_exceeds_limit(monkeypatch):
    monkeypatch.setattr(
        cfp_mod,
        "get_length_field",
        lambda key: SimpleNamespace(max_length=200, verbose_name="Title"),
    )
    form = _make_form("chars", {"title": {"min_length": 220, "max_length": None}})
    with pytest.raises(forms.ValidationError) as exc:
        CfPForm.clean_count_length_in(form)
    msg = str(exc.value)
    assert "220" in msg and "200" in msg

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_form_bva(fields):
    return SimpleNamespace(
        cleaned_data={"count_length_in": "chars"},
        instance=SimpleNamespace(fields=fields),
    )

def _patch_title_200(monkeypatch):
    monkeypatch.setattr(
        cfp_mod,
        "get_length_field",
        lambda key: SimpleNamespace(max_length=200, verbose_name="Title"),
    )

def test_v2_063_bb_08_max_length_minus_one(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form_bva({"title": {"max_length": 199}})
    assert CfPForm.clean_count_length_in(form) == "chars"

def test_v2_063_bb_09_max_length_exact_boundary(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form_bva({"title": {"max_length": 200}})
    assert CfPForm.clean_count_length_in(form) == "chars"

def test_v2_063_bb_10_max_length_plus_one_raises(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form_bva({"title": {"max_length": 201}})
    with pytest.raises(forms.ValidationError):
        CfPForm.clean_count_length_in(form)

def test_v2_063_bb_11_min_length_exact_boundary(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form_bva({"title": {"min_length": 200, "max_length": None}})
    assert CfPForm.clean_count_length_in(form) == "chars"

def test_v2_063_bb_12_min_length_plus_one_raises(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form_bva({"title": {"min_length": 201, "max_length": None}})
    with pytest.raises(forms.ValidationError):
        CfPForm.clean_count_length_in(form)


def test_v2_063_bb_13_min_length_minus_one(monkeypatch):
    _patch_title_200(monkeypatch)
    form = _make_form_bva({"title": {"min_length": 199, "max_length": None}})
    assert CfPForm.clean_count_length_in(form) == "chars"
```
