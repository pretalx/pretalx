# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-154` (`remap_filters`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/receivers.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_154_remap_filters.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số cặp lọc trong filters | Số lượng phần tử (bước nhảy 1) | 2 cặp lọc | 0 (rỗng, không thể < 0), 1 (1 cặp lọc), 2 (2 cặp lọc) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Bảng ánh xạ truyền vào (`maps`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bộ lọc đầu vào (filters) | P1: từ điển rỗng {} → trả về {}; P2: từ điển có cặp ánh xạ thành công (cả khóa mới và danh sách giá trị mới đều khác rỗng) → giữ lại; P3: từ điển có cặp ánh xạ ra khóa rỗng hoặc danh sách giá trị rỗng → bỏ qua | Không có |
| Bảng ánh xạ truyền vào (maps) | P1: các bảng ánh xạ chứa khóa khớp để đổi ID; P2: các bảng ánh xạ rỗng (không khớp khóa) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-154-BB-01` | Phân hoạch | filters: P1 ({}); maps: P2 | Các map rỗng | remap_filters({}, **maps) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-02` | Phân hoạch | filters: P2; maps: P1 | track_map={1: obj(pk=10)} | remap_filters({'track': ['1']}, **maps) | {'track': ['10']} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-03` | Phân hoạch | filters: P3 (new_values rỗng); maps: P2 | track_map={} | remap_filters({'track': ['99']}, **maps) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-04` | Phân hoạch | filters: P3 (new_param là None); maps: P2 | question_map={} | remap_filters({'question_5': ['yes']}, **maps) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-05` | Phân hoạch | filters: P2 + P3 kết hợp; maps: P1 | track_map={1: obj(pk=10)}, tag_map={} | remap_filters({'track': ['1'], 'tags': ['99'], 'state': ['accepted']}, **maps) | {'track': ['10'], 'state': ['accepted']} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-06` | Biên | len(filters) = 0 (min, vòng lặp 0 lần) | Các map rỗng | remap_filters({}, **maps) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-07` | Cận biên | len(filters) = 1 (min+1, vòng lặp 1 lần) | track_map={1: obj(pk=10)} | remap_filters({'track': ['1']}, **maps) | {'track': ['10']} | Đúng như kết quả mong đợi | **Pass** |
| `V2-154-BB-08` | Cận biên | len(filters) = 2 (nhiều phần tử, vòng lặp 2 lần) | track_map={1: obj(pk=10)}, tag_map={2: obj(pk=20)} | remap_filters({'track': ['1'], 'tags': ['2']}, **maps) | {'track': ['10'], 'tags': ['20']} | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_154_remap_filters.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_154_remap_filters.py
"""V2-154 (remap_filters) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): filters
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): **maps
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.common.receivers import remap_filters

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _empty_maps(**overrides):
    maps = {
        "track_map": {},
        "submission_type_map": {},
        "tag_map": {},
        "question_map": {},
        "option_map": {},
    }
    maps.update(overrides)
    return maps

def test_v2_154_bb_01_empty_filters():
    assert remap_filters({}, **_empty_maps()) == {}

def test_v2_154_bb_02_remapped_entry_included():
    maps = _empty_maps(track_map={1: SimpleNamespace(pk=10)})
    assert remap_filters({"track": ["1"]}, **maps) == {"track": ["10"]}

def test_v2_154_bb_03_empty_remapped_values_dropped():
    assert remap_filters({"track": ["99"]}, **_empty_maps()) == {}

def test_v2_154_bb_04_none_remapped_param_dropped():
    assert remap_filters({"question_5": ["yes"]}, **_empty_maps()) == {}

def test_v2_154_bb_05_mixed_kept_and_dropped_entries():
    maps = _empty_maps(track_map={1: SimpleNamespace(pk=10)})
    result = remap_filters(
        {"track": ["1"], "tags": ["99"], "state": ["accepted"]},
        **maps,
    )
    assert result == {"track": ["10"], "state": ["accepted"]}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _maps(**overrides):
    maps = {
        "track_map": {},
        "submission_type_map": {},
        "tag_map": {},
        "question_map": {},
        "option_map": {},
    }
    maps.update(overrides)
    return maps

def test_v2_154_bb_06_boundary_zero_items():
    assert remap_filters({}, **_maps()) == {}

def test_v2_154_bb_07_boundary_one_item():
    maps = _maps(track_map={1: SimpleNamespace(pk=10)})
    assert remap_filters({"track": ["1"]}, **maps) == {"track": ["10"]}

def test_v2_154_bb_08_boundary_two_items():
    maps = _maps(
        track_map={1: SimpleNamespace(pk=10)},
        tag_map={2: SimpleNamespace(pk=20)},
    )
    assert remap_filters({"track": ["1"], "tags": ["2"]}, **maps) == {
        "track": ["10"],
        "tags": ["20"],
    }
```
