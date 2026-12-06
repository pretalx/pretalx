# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-119` (`FontSelect.create_option`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/forms/widgets.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_119_FontSelect_create_option.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value | P1: chuỗi khác rỗng thuộc self.fonts; P2: chuỗi khác rỗng không thuộc self.fonts; P3: rỗng '' hoặc None | — |
| Self.fonts[value] (khi value thuộc self.fonts) | P1: có 'sample' khác rỗng → gán data-font-family và data-font-sample; P2: không có 'sample' hoặc 'sample' == '' → chỉ gán data-font-family | — |
| Self.default_font | P1: khác rỗng (áp dụng khi not value); P2: None hoặc '' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-119-BB-01` | Phân hoạch | value: P1; self.fonts[value]: P1 | fonts={'Inter': {'sample': 'AaBb'}} | create_option('font', 'Inter', 'Inter', False, 0) | attrs['data-font-family'] == 'Inter' và attrs['data-font-sample'] == 'AaBb' | Đúng như kết quả mong đợi | **Pass** |
| `V2-119-BB-02` | Phân hoạch | value: P1; self.fonts[value]: P2 | fonts={'Roboto': {'sample': ''}} | create_option('font', 'Roboto', 'Roboto', False, 1) | attrs['data-font-family'] == 'Roboto', không có 'data-font-sample' | Đúng như kết quả mong đợi | **Pass** |
| `V2-119-BB-03` | Phân hoạch | value: P2; self.default_font: P1 | fonts={'Inter': {}}, default_font='Titillium' | create_option('font', 'Unknown', 'Unknown', False, 2) | Không thêm data-font-family và data-font-sample | Đúng như kết quả mong đợi | **Pass** |
| `V2-119-BB-04` | Phân hoạch | value: P3; self.default_font: P1 | fonts={}, default_font='Titillium' | create_option('font', '', 'Default', True, 0) | attrs['data-font-family'] == 'Titillium', không có 'data-font-sample' | Đúng như kết quả mong đợi | **Pass** |
| `V2-119-BB-05` | Phân hoạch | value: P3; self.default_font: P2 | fonts={}, default_font=None | create_option('font', '', 'Default', False, 0) | Không thêm data-font-family và data-font-sample | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_119_FontSelect_create_option.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_119_FontSelect_create_option.py
"""V2-119 (FontSelect.create_option) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): value, self.fonts[value] (khi value thuộc self.fonts), self.default_font
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest

from pretalx.common.forms.widgets import EnhancedSelect

from pretalx.orga.forms.widgets import FontSelect

pytestmark = pytest.mark.unit

@pytest.fixture
def stub_super(monkeypatch):
    def fake_create_option(
        self, name, value, label, selected, index, subindex=None, attrs=None
    ):
        return {
            "name": name,
            "value": value,
            "label": label,
            "selected": selected,
            "index": index,
            "attrs": dict(attrs or {}),
        }

    monkeypatch.setattr(EnhancedSelect, "create_option", fake_create_option)

def test_V2_119_BB_01(stub_super):
    widget = FontSelect(fonts={"Inter": {"sample": "AaBb"}})
    option = widget.create_option("font", "Inter", "Inter", False, 0)
    assert option["attrs"]["data-font-family"] == "Inter"
    assert option["attrs"]["data-font-sample"] == "AaBb"

def test_V2_119_BB_02(stub_super):
    widget = FontSelect(fonts={"Roboto": {"sample": ""}})
    option = widget.create_option("font", "Roboto", "Roboto", False, 1)
    assert option["attrs"]["data-font-family"] == "Roboto"
    assert "data-font-sample" not in option["attrs"]

def test_V2_119_BB_03(stub_super):
    widget = FontSelect(fonts={"Inter": {}}, default_font="Titillium")
    option = widget.create_option("font", "Unknown", "Unknown", False, 2)
    assert "data-font-family" not in option["attrs"]
    assert "data-font-sample" not in option["attrs"]

def test_V2_119_BB_04(stub_super):
    widget = FontSelect(fonts={}, default_font="Titillium")
    option = widget.create_option("font", "", "Default", True, 0)
    assert option["attrs"]["data-font-family"] == "Titillium"
    assert "data-font-sample" not in option["attrs"]

def test_V2_119_BB_05(stub_super):
    widget = FontSelect(fonts={}, default_font=None)
    option = widget.create_option("font", "", "Default", False, 0)
    assert "data-font-family" not in option["attrs"]
    assert "data-font-sample" not in option["attrs"]
```
