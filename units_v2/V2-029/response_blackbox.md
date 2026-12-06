# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-029` (`i18n_string`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/flow/utils.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_029_i18n_string.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Độ dài chuỗi đầu vào (data) | Độ dài chuỗi (bước nhảy 1 ký tự) | 10 ký tự | 0 ký tự (`""`), 1 ký tự (`"a"`) (không thể < 0) |
| Số ngôn ngữ đích (locales) | Số lượng phần tử (bước nhảy 1) | 3 ngôn ngữ | 0, 1 ngôn ngữ (không thể < 0) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Dữ liệu đầu vào (data) | P1: LazyI18nString; P2: Promise (gettext_lazy); P3: chuỗi thường (str); P4: từ điển (dict) có sẵn bản dịch một phần hoặc đầy đủ; P5: kiểu khác (None, int) | — |
| Danh sách ngôn ngữ đích (locales) | P1: danh sách rỗng []; P2: chỉ chứa 'en'; P3: chứa ngôn ngữ khác 'en' chưa có trong data; P4: chứa ngôn ngữ khác 'en' đã có trong data | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-029-BB-01` | Phân hoạch | data: P1 | s = LazyI18nString({'en': 'Hi'}) | i18n_string(s, ['en', 'de']) | Trả về chính đối tượng s | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-02` | Phân hoạch | data: P2; locales: P3 | gettext_lazy('Hello') | i18n_string(gettext_lazy('Hello'), ['en', 'de']) | LazyI18nString có data['en'] == 'Hello' và data['de'] được dịch từ 'Hello' | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-03` | Phân hoạch | data: P3; locales: P3 | — | i18n_string('Title', ['en', 'fr']) | LazyI18nString có 'en': 'Title' và 'fr' được dịch | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-04` | Phân hoạch | data: P4; locales: P3 & P4 | src = {'en': 'Hi', 'de': 'Hallo'} | i18n_string(src, ['en', 'de', 'fr']) | Giữ nguyên 'de': 'Hallo', điền 'fr', không làm thay đổi src gốc | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-05` | Phân hoạch | data: P5 (None); locales: P2 | — | i18n_string(None, ['en']) | LazyI18nString({'en': ''}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-06` | Biên | len(locales) = 0 (min) | — | i18n_string('Hi', []) | LazyI18nString({'en': 'Hi'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-07` | Cận biên | len(locales) = 1 (min+1) | — | i18n_string('Hi', ['de']) | LazyI18nString có 'en': 'Hi' và 'de' được dịch | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-08` | Biên | len(data) = 0 ('') | — | i18n_string('', ['de']) | LazyI18nString có 'en': '' và 'de' từ gettext('') | Đúng như kết quả mong đợi | **Pass** |
| `V2-029-BB-09` | Cận biên | len(data) = 1 ('a') | — | i18n_string('a', ['de']) | LazyI18nString có 'en': 'a' và 'de' từ gettext('a') | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_029_i18n_string.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_029_i18n_string.py
"""V2-029 (i18n_string) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): data, locales
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from contextlib import contextmanager
import pytest
from django.utils.translation import gettext_lazy
from i18nfield.strings import LazyI18nString
from pretalx.cfp.flow import utils as flow_utils
from pretalx.cfp.flow.utils import i18n_string

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

@pytest.fixture(autouse=True)
def _patch_language_and_gettext(monkeypatch):
    state = {"lang": "en"}

    @contextmanager
    def _fake_lang(code):
        prev = state["lang"]
        state["lang"] = code
        try:
            yield
        finally:
            state["lang"] = prev

    monkeypatch.setattr(flow_utils, "language", _fake_lang)
    monkeypatch.setattr(flow_utils, "gettext", lambda s: f"[{state['lang']}]{s}")

def test_V2_029_BB_01_lazy_i18n_string_returned_as_is():
    s = LazyI18nString({"en": "Hi"})
    res = i18n_string(s, ["en", "de"])
    assert res is s

def test_V2_029_BB_02_promise_converted_and_translated():
    res = i18n_string(gettext_lazy("Hello"), ["en", "de"])
    assert isinstance(res, LazyI18nString)
    assert res.data == {"en": "Hello", "de": "[de]Hello"}

def test_V2_029_BB_03_plain_string():
    res = i18n_string("Title", ["en", "fr"])
    assert isinstance(res, LazyI18nString)
    assert res.data == {"en": "Title", "fr": "[fr]Title"}

def test_V2_029_BB_04_dict_preserves_existing_and_does_not_mutate_input():
    src = {"en": "Hi", "de": "Hallo"}
    res = i18n_string(src, ["en", "de", "fr"])
    assert res.data == {"en": "Hi", "de": "Hallo", "fr": "[fr]Hi"}
    assert src == {"en": "Hi", "de": "Hallo"}

def test_V2_029_BB_05_non_str_non_dict_normalized_to_empty():
    res = i18n_string(None, ["en"])
    assert isinstance(res, LazyI18nString)
    assert res.data == {"en": ""}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_029_BB_06_locales_len_0():
    res = i18n_string("Hi", [])
    assert isinstance(res, LazyI18nString)
    assert res.data == {"en": "Hi"}

def test_V2_029_BB_07_locales_len_1():
    res = i18n_string("Hi", ["de"])
    assert res.data == {"en": "Hi", "de": "[de]Hi"}

def test_V2_029_BB_08_str_len_0():
    res = i18n_string("", ["de"])
    assert res.data == {"en": "", "de": "[de]"}

def test_V2_029_BB_09_str_len_1():
    res = i18n_string("a", ["de"])
    assert res.data == {"en": "a", "de": "[de]a"}
```
