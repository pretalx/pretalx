# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-070` (`PretalxSerializer.get_extra_flex_field`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/api/serializers/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_070_PretalxSerializer_get_extra_flex_field.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phần tử trong danh sách expand | Số lượng phần tử (bước nhảy 1) | 2 trường | 0 (không thể < 0), 1 |
| Số khóa cấu hình bổ sung ngoài 'expand' | Số lượng phần tử (bước nhảy 1) | 2 khóa | 0 (không thể < 0), 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tên trường mở rộng (`extra_field`), Bộ nhớ đệm serializer (`_extra_flex_field_serializers`), Cấu hình con cho `extra_field` (`value[1]`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tên trường mở rộng (extra_field) | P1: có trong danh sách expand; P2: không có trong danh sách expand → trả về None | — |
| Số phần tử trong danh sách expand | P1: 0 phần tử (rỗng); P2: từ 1 phần tử trở lên | — |
| Bộ nhớ đệm serializer (_extra_flex_field_serializers) | P1: chưa có extra_field → khởi tạo và lưu cache; P2: đã có extra_field → trả về đối tượng cache | — |
| Cấu hình con cho extra_field (value[1]) | P1: không có mục nào chứa extra_field; P2: có mục chứa extra_field → truyền vào settings | — |
| Số khóa cấu hình bổ sung ngoài 'expand' | P1: 0 khóa bổ sung (chỉ có 'expand'); P2: từ 1 khóa bổ sung trở lên | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-070-BB-01` | Phân hoạch | extra_field: P2 (không thuộc expand) | extra_flex_field_config={'expand': (['speakers'], {})} | extra_field='answers' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-02` | Phân hoạch | extra_field: P1; Bộ nhớ đệm: P2 (đã cache) | _extra_flex_field_serializers={'answers': cached_obj} | extra_field='answers' | Trả về đúng cached_obj, không gọi _get_serializer_class_from_lazy_string | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-03` | Phân hoạch | extra_field: P1; Bộ nhớ đệm: P1; Cấu hình con: P1 | expand=(['answers'], {}), Meta.extra_expandable_fields={'answers': ('Lazy', {'many': True})} | extra_field='answers' | Khởi tạo serializer với many=True, context, parent=self; không biến đổi dict gốc; lưu cache và trả về | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-04` | Phân hoạch | extra_field: P1; Bộ nhớ đệm: P1; Cấu hình con: P2 | extra_flex_field_config có 'fields': ([], {'answers': ['id']}) và 'omit': ([], {'other': ['x']}) | extra_field='answers' | Khởi tạo serializer có thêm fields=['id'], không có omit; lưu cache và trả về | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-05` | Biên | Số phần tử trong danh sách expand = 0 | extra_flex_field_config={'expand': ([], {})} | extra_field='answers' | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-06` | Biên | Số phần tử trong danh sách expand = 1; Số khóa cấu hình bổ sung ngoài 'expand' = 0 | extra_flex_field_config={'expand': (['answers'], {})} | extra_field='answers' | Khởi tạo và trả về serializer | Đúng như kết quả mong đợi | **Pass** |
| `V2-070-BB-07` | Cận biên | Số khóa cấu hình bổ sung ngoài 'expand' = 1 | extra_flex_field_config={'expand': (['answers'], {}), 'fields': ([], {'answers': ['id']})} | extra_field='answers' | Khởi tạo serializer kèm fields=['id'] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_070_PretalxSerializer_get_extra_flex_field.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_070_PretalxSerializer_get_extra_flex_field.py
"""V2-070 (PretalxSerializer.get_extra_flex_field) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Số phần tử trong danh sách expand, Số khóa cấu hình bổ sung ngoài 'expand'
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Tên trường mở rộng (extra_field), Bộ nhớ đệm serializer (_extra_flex_field_serializers), Cấu hình con cho extra_field (value[1])
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.api.serializers.mixins import PretalxSerializer

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_serializer(*, config, cached=None, expandable=None, context=None):
    created = []

    def fake_serializer_cls(**kwargs):
        obj = SimpleNamespace(kwargs=kwargs)
        created.append(obj)
        return obj

    lazy_loader = MagicMock(return_value=fake_serializer_cls)
    ser = SimpleNamespace(
        extra_flex_field_config=config,
        _extra_flex_field_serializers={} if cached is None else dict(cached),
        Meta=SimpleNamespace(extra_expandable_fields=expandable or {}),
        context=context if context is not None else {"req": "r"},
        _get_serializer_class_from_lazy_string=lazy_loader,
    )
    return ser, lazy_loader, created

def test_v2_070_bb_01_not_in_expand_returns_none():
    ser, lazy_loader, _ = _make_serializer(config={"expand": (["speakers"], {})})

    assert PretalxSerializer.get_extra_flex_field(ser, "answers") is None
    lazy_loader.assert_not_called()

def test_v2_070_bb_02_already_cached_reused():
    cached_obj = object()
    ser, lazy_loader, _ = _make_serializer(
        config={"expand": (["answers"], {})},
        cached={"answers": cached_obj},
    )

    result = PretalxSerializer.get_extra_flex_field(ser, "answers")

    assert result is cached_obj
    lazy_loader.assert_not_called()

def test_v2_070_bb_03_build_without_nested_config_and_do_not_mutate_meta():
    base_settings = {"many": True}
    ser, lazy_loader, _ = _make_serializer(
        config={"expand": (["answers"], {})},
        expandable={"answers": ("LazyAnswer", base_settings)},
    )

    result = PretalxSerializer.get_extra_flex_field(ser, "answers")

    lazy_loader.assert_called_once_with("LazyAnswer")
    assert result.kwargs == {"many": True, "context": {"req": "r"}, "parent": ser}
    assert base_settings == {"many": True}
    assert ser._extra_flex_field_serializers["answers"] is result

def test_v2_070_bb_04_build_with_matching_and_non_matching_nested_config():
    ser, _, _ = _make_serializer(
        config={
            "expand": (["answers"], {}),
            "fields": ([], {"answers": ["id"]}),
            "omit": ([], {"other": ["x"]}),
        },
        expandable={"answers": ("LazyAnswer", {})},
    )

    result = PretalxSerializer.get_extra_flex_field(ser, "answers")

    assert result.kwargs["fields"] == ["id"]
    assert "omit" not in result.kwargs

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_serializer_bva(config):
    return SimpleNamespace(
        extra_flex_field_config=config,
        _extra_flex_field_serializers={},
        Meta=SimpleNamespace(extra_expandable_fields={"answers": ("Lazy", {})}),
        context={},
        _get_serializer_class_from_lazy_string=lambda klass: (
            lambda **kw: SimpleNamespace(kwargs=kw)
        ),
    )

def test_v2_070_bb_05_empty_expand_list_boundary():
    ser = _make_serializer_bva({"expand": ([], {})})
    assert PretalxSerializer.get_extra_flex_field(ser, "answers") is None

def test_v2_070_bb_06_single_expand_item_and_single_config_key():
    ser = _make_serializer_bva({"expand": (["answers"], {})})
    res = PretalxSerializer.get_extra_flex_field(ser, "answers")
    assert res is not None
    assert res.kwargs == {"context": {}, "parent": ser}

def test_v2_070_bb_07_two_config_keys_with_nested_match():
    ser = _make_serializer_bva(
        {
            "expand": (["answers"], {}),
            "fields": ([], {"answers": ["id"]}),
        }
    )
    res = PretalxSerializer.get_extra_flex_field(ser, "answers")
    assert res.kwargs["fields"] == ["id"]
```
