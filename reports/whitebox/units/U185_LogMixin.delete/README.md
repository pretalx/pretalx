# U185 · `LogMixin.delete`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/models/mixins.py`](../../../../src/pretalx/common/models/mixins.py) dòng 181–192 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_common_models_mixins_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_models_mixins_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
181      def delete(self, *args, log_kwargs=None, skip_log=False, **kwargs):
182          parent = self.log_parent
183          result = super().delete(*args, **kwargs)
184          if (
185              not skip_log
186              and parent
187              and getattr(parent, "log_action", None)
188              and self.log_prefix
189          ):
190              log_kwargs = log_kwargs or {}
191              parent.log_action(f"{self.log_prefix}.delete", **log_kwargs)
192          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L182–184: if not skip_log and parent and getattr(parent, 'log_action'…"}
  B2["L190–191: log_kwargs = log_kwargs or {} … parent.log_action(f#quot;{sel…"]
  B3["L192: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L184→L190 (Đúng) | U185-WB-01 |
| 2 | L184→L192 (Sai) | U185-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U185-WB-01 | Kịch bản dựng trong test: logs on parent when enabled | assert result == "deleted"; assert obj.delete_calls == [(("arg1",), {"using": "default"})]; assert parent_calls == [("talk.resource.delete", {"person": "bob"})] | L184→L190 (Đúng) | Pass |
| U185-WB-02 | skip_log=False; log_prefix=None; log_parent=namespace(log_action=<function <lambda> at 0x000001898A0223E0>) | assert obj.delete(skip_log=skip_log) == "deleted" | L184→L192 (Sai) | Pass |

Test tương ứng (pytest node id):

- U185-WB-01: `Unit/whitebox/test_common_models_mixins_units.py::test_delete_logs_on_parent_when_enabled`
- U185-WB-02: `Unit/whitebox/test_common_models_mixins_units.py::test_delete_skips_parent_logging_when_disabled_or_unconfigured[False-None-log_parent3]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
