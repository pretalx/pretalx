# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-270` (`I18nStrJSONEncoder.default`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/text/serialize.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_270_I18nStrJSONEncoder_default.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Obj | P1: thể hiện của LazyI18nString → trả về str(obj); P2: không phải LazyI18nString nhưng lớp cha I18nJSONEncoder.default xử lý được | P3: không phải LazyI18nString và không thể serialize thành JSON → TypeError từ lớp cha |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-270-BB-01` | Phân hoạch | obj: P1 | Ngôn ngữ kích hoạt en, I18nStrJSONEncoder() | encoder.default(LazyI18nString({"en": "Hello", "de": "Hallo"})) | Trả về "Hello" (kiểu str) | Đúng như kết quả mong đợi | **Pass** |
| `V2-270-BB-02` | Phân hoạch | obj: P2 | Stub I18nJSONEncoder.default trả về "super-result" | encoder.default(custom_obj) | Ủy quyền và trả về "super-result" từ super().default(custom_obj) | Đúng như kết quả mong đợi | **Pass** |
| `V2-270-BB-03` | Phân hoạch | obj: P3 | I18nStrJSONEncoder() không stub | encoder.default(object()) | Ném TypeError do không thể JSON-serialize | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_270_I18nStrJSONEncoder_default.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_270_I18nStrJSONEncoder_default.py
"""V2-270 (I18nStrJSONEncoder.default) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): obj
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from django.utils import translation

from i18nfield.strings import LazyI18nString

from i18nfield.utils import I18nJSONEncoder

from pretalx.common.text.serialize import I18nStrJSONEncoder

def test_V2_270_BB_01_lazy_i18n_string_returns_str():
    encoder = I18nStrJSONEncoder()
    with translation.override("en"):
        result = encoder.default(LazyI18nString({"en": "Hello", "de": "Hallo"}))
    assert result == "Hello"
    assert isinstance(result, str)

def test_V2_270_BB_02_non_lazy_string_delegates_to_super(monkeypatch):
    captured = {}

    def fake_super_default(self, obj):
        captured["obj"] = obj
        return "super-result"

    monkeypatch.setattr(I18nJSONEncoder, "default", fake_super_default)
    encoder = I18nStrJSONEncoder()
    custom_obj = {"key": "value"}
    assert encoder.default(custom_obj) == "super-result"
    assert captured["obj"] is custom_obj

def test_V2_270_BB_03_unserializable_object_raises_type_error():
    encoder = I18nStrJSONEncoder()
    with pytest.raises(TypeError):
        encoder.default(object())
```
