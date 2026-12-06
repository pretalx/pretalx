# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-153` (`CachedFile.build_absolute_url`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/models/file.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_153_CachedFile_build_absolute_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| File_field | P1: truthy và có thuộc tính .url hợp lệ; P2: falsy (None, '') → trả về None; P3: truthy nhưng truy cập .url phát sinh AttributeError hoặc ValueError → trả về None | Không có |
| Request | P1: đối tượng HTTP request có build_absolute_uri(url) → trả về URL tuyệt đối; P2: None → trả về None | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-153-BB-01` | Phân hoạch | file_field: P1; request: P1 | file_field.url = '/media/test.pdf', request có build_absolute_uri | CachedFile.build_absolute_url(file_field, request) | 'https://example.com/media/test.pdf' | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-02` | Phân hoạch | file_field: P2 (None); request: P1 | request hợp lệ | CachedFile.build_absolute_url(None, request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-03` | Phân hoạch | file_field: P2 (''); request: P1 | request hợp lệ | CachedFile.build_absolute_url('', request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-04` | Phân hoạch | file_field: P3 (AttributeError); request: P1 | file_field = object() không có .url | CachedFile.build_absolute_url(file_field, request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-05` | Phân hoạch | file_field: P3 (ValueError); request: P1 | file_field.url ném ValueError | CachedFile.build_absolute_url(file_field, request) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-153-BB-06` | Phân hoạch | file_field: P1; request: P2 (None) | file_field.url = '/media/test.pdf' | CachedFile.build_absolute_url(file_field, None) | None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_153_CachedFile_build_absolute_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_153_CachedFile_build_absolute_url.py
"""V2-153 (CachedFile.build_absolute_url) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): file_field, request
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.common.models.file import CachedFile

def _make_request():
    return SimpleNamespace(
        build_absolute_uri=lambda url: f"https://example.com{url}"
    )

class _BrokenValueErrorFile:
    @property
    def url(self):
        raise ValueError("The file attribute has no file associated with it.")

def test_v2_153_bb_01_valid_file_field_and_request():
    file_field = SimpleNamespace(url="/media/test.pdf")
    result = CachedFile.build_absolute_url(file_field, _make_request())
    assert result == "https://example.com/media/test.pdf"

def test_v2_153_bb_02_file_field_none():
    assert CachedFile.build_absolute_url(None, _make_request()) is None

def test_v2_153_bb_03_file_field_empty_string():
    assert CachedFile.build_absolute_url("", _make_request()) is None

def test_v2_153_bb_04_file_field_missing_url_attribute():
    assert CachedFile.build_absolute_url(object(), _make_request()) is None

def test_v2_153_bb_05_file_field_url_raises_value_error():
    assert CachedFile.build_absolute_url(_BrokenValueErrorFile(), _make_request()) is None

def test_v2_153_bb_06_request_is_none():
    file_field = SimpleNamespace(url="/media/test.pdf")
    assert CachedFile.build_absolute_url(file_field, None) is None
```
