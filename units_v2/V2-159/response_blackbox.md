# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-159` (`TableSerializer.locale`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_159_TableSerializer_locale.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.options.get('locale') | P1: thuộc self.event.locales → trả về chính locale; P2: None; P3: ALL_LOCALES ('__all__') | P4: mã ngôn ngữ không thuộc self.event.locales → fallback về self.event.locale |
| Self.all_locales | P1: True → với P2/P3 trả về None; P2: False → với P2/P3 trả về self.event.locale | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-159-BB-01` | Phân hoạch | locale: P1 ('de'); all_locales: P1 | event.locales = ['en', 'de'], event.locale = 'en' | options = {'locale': 'de'}, all_locales = True | 'de' | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-02` | Phân hoạch | locale: P2 (None); all_locales: P1 (True) | event.locales = ['en', 'de'], event.locale = 'en' | options = {}, all_locales = True | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-03` | Phân hoạch | locale: P3 (ALL_LOCALES); all_locales: P1 (True) | event.locales = ['en', 'de'], event.locale = 'en' | options = {'locale': '__all__'}, all_locales = True | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-04` | Phân hoạch | locale: P2 (None); all_locales: P2 (False) | event.locales = ['en', 'de'], event.locale = 'en' | options = {}, all_locales = False | 'en' | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-05` | Phân hoạch | locale: P3 (ALL_LOCALES); all_locales: P2 (False) | event.locales = ['en', 'de'], event.locale = 'en' | options = {'locale': '__all__'}, all_locales = False | 'en' | Đúng như kết quả mong đợi | **Pass** |
| `V2-159-BB-06` | Phân hoạch | locale: P4 ('fr'); all_locales: P1 (True) | event.locales = ['en', 'de'], event.locale = 'en' | options = {'locale': 'fr'}, all_locales = True | 'en' | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_159_TableSerializer_locale.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_159_TableSerializer_locale.py
"""V2-159 (TableSerializer.locale) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.options.get('locale'), self.all_locales
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.tables.export import ALL_LOCALES, TableSerializer

def _make_serializer(options, all_locales):
    event = SimpleNamespace(locales=["en", "de"], locale="en")
    return SimpleNamespace(event=event, options=options, all_locales=all_locales)

def test_v2_159_bb_01_valid_event_locale():
    s = _make_serializer({"locale": "de"}, all_locales=True)
    assert TableSerializer.locale.func(s) == "de"

def test_v2_159_bb_02_none_locale_with_all_locales_true():
    s = _make_serializer({}, all_locales=True)
    assert TableSerializer.locale.func(s) is None

def test_v2_159_bb_03_all_locales_token_with_all_locales_true():
    s = _make_serializer({"locale": ALL_LOCALES}, all_locales=True)
    assert TableSerializer.locale.func(s) is None

def test_v2_159_bb_04_none_locale_with_all_locales_false():
    s = _make_serializer({}, all_locales=False)
    assert TableSerializer.locale.func(s) == "en"

def test_v2_159_bb_05_all_locales_token_with_all_locales_false():
    s = _make_serializer({"locale": ALL_LOCALES}, all_locales=False)
    assert TableSerializer.locale.func(s) == "en"

def test_v2_159_bb_06_unknown_locale_falls_back_to_event_locale():
    s = _make_serializer({"locale": "fr"}, all_locales=True)
    assert TableSerializer.locale.func(s) == "en"
```
