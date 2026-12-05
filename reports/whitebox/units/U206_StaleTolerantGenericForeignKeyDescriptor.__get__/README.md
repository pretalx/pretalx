# U206 · `StaleTolerantGenericForeignKeyDescriptor.__get__`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/models/fields.py`](../../../../src/pretalx/common/models/fields.py) dòng 44–54 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U206_StaleTolerantGenericForeignKeyDescriptor___get.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U206_StaleTolerantGenericForeignKeyDescriptor___get.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
44      def __get__(self, instance, cls=None):
45          if instance is not None and self._model_is_gone(instance):
46              self.field.set_cached_value(instance, None)
47              return None
48          if instance is not None and instance._state.fetch_mode is models.FETCH_RAISE:
49              instance._state.fetch_mode = models.FETCH_ONE
50              try:
51                  return super().__get__(instance, cls)
52              finally:
53                  instance._state.fetch_mode = models.FETCH_RAISE
54          return super().__get__(instance, cls)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L45: if instance is not None and self._model_is_gone(instance)"}
  B2["L46–47: self.field.set_cached_value(i… … return None"]
  B3{"L48: if instance is not None and instance._state.fetch_mode is m…"}
  B4["L49–51: instance._state.fetch_mode = … … return super().__get__(instan…"]
  B5["L54: return super().__get__(instance, cls)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L45→L46 (Đúng) | U206-WB-03 |
| 2 | L45→L48 (Sai) | U206-WB-01, U206-WB-02 |
| 3 | L48→L49 (Đúng) | U206-WB-02 |
| 4 | L48→L54 (Sai) | U206-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U206-WB-01 | Kịch bản dựng trong test: stale tolerant gfk get delegates directly for non raise fetch mode | assert descriptor.__get__(instance, SimpleNamespace) == "direct-object"; assert instance._state.fetch_mode is models.FETCH_ONE | L45→L48 (Sai); L48→L54 (Sai) | Pass |
| U206-WB-02 | Kịch bản dựng trong test: stale tolerant gfk get restores fetch raise on exception | assert instance._state.fetch_mode is models.FETCH_RAISE; ném RuntimeError | L45→L48 (Sai); L48→L49 (Đúng) | Pass |
| U206-WB-03 | Kịch bản dựng trong test: stale tolerant gfk get returns none when model is gone | assert result is None; assert cached == [(instance, None)] | L45→L46 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U206-WB-01: `Unit/bo_test_c2/test_U206_StaleTolerantGenericForeignKeyDescriptor___get.py::test_stale_tolerant_gfk_get_delegates_directly_for_non_raise_fetch_mode`
- U206-WB-02: `Unit/bo_test_c2/test_U206_StaleTolerantGenericForeignKeyDescriptor___get.py::test_stale_tolerant_gfk_get_restores_fetch_raise_on_exception`
- U206-WB-03: `Unit/bo_test_c2/test_U206_StaleTolerantGenericForeignKeyDescriptor___get.py::test_stale_tolerant_gfk_get_returns_none_when_model_is_gone`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
