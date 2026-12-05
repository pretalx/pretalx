# U179 · `SpeakerOrgaSerializer.__init__`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/serializers/speaker.py`](../../../../src/pretalx/api/serializers/speaker.py) dòng 115–124 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 10 nút, E = 14 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 14 − 10 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 4 |
| File test | [`test_U179_SpeakerOrgaSerializer___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U179_SpeakerOrgaSerializer___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
115      def __init__(self, *args, **kwargs):
116          super().__init__(*args, **kwargs)
117          if self.event:
118              for field in ("avatar", "availabilities"):
119                  if field not in self.fields:
120                      continue
121                  if not getattr(self.event.cfp, f"request_{field}"):
122                      self.fields.pop(field, None)
123                  elif getattr(self.event.cfp, f"require_{field}"):
124                      self.fields[field].required = True
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L116–117: if self.event"}
  B2{"L118: for field in ('avatar', 'availabilities')"}
  B3{"L119: if field not in self.fields"}
  B4["L120: continue"]
  B5{"L121: if not getattr(self.event.cfp, f'request_{field}')"}
  B6["L122: self.fields.pop(field, None)"]
  B7{"L123: if getattr(self.event.cfp, f'require_{field}')"}
  B8["L124: self.fields[field].required = True"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B2
  B7 -- Sai --> B2
  B7 -- Đúng --> B8
  B8 --> B2
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L117→L118 (Đúng) | U179-WB-03, U179-WB-01, U179-WB-02 |
| 2 | L117→thoát hàm (Sai) | U179-WB-04 |
| 3 | L118→L119 (lặp) | U179-WB-03, U179-WB-01, U179-WB-02 |
| 4 | L118→thoát hàm (thoát vòng lặp) | U179-WB-03, U179-WB-01, U179-WB-02 |
| 5 | L119→L120 (Đúng) | U179-WB-03, U179-WB-01, U179-WB-02 |
| 6 | L119→L121 (Sai) | U179-WB-03, U179-WB-01, U179-WB-02 |
| 7 | L121→L122 (Đúng) | U179-WB-02 |
| 8 | L121→L123 (Sai) | U179-WB-03, U179-WB-01 |
| 9 | L123→L118 (Sai) | U179-WB-01 |
| 10 | L123→L124 (Đúng) | U179-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U179-WB-01 | request_availabilities=True; require_availabilities=False | expected_present=True; expected_required=False ¦ assert ("availabilities" in serializer.fields) is expected_present; assert serializer.fields["availabilities"].required is expected_required | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L118 (Sai) | Pass |
| U179-WB-02 | request_availabilities=False; require_availabilities=False | expected_present=False; expected_required=None ¦ assert ("availabilities" in serializer.fields) is expected_present; assert serializer.fields["availabilities"].required is expected_required | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L122 (Đúng) | Pass |
| U179-WB-03 | request_availabilities=True; require_availabilities=True | expected_present=True; expected_required=True ¦ assert ("availabilities" in serializer.fields) is expected_present; assert serializer.fields["availabilities"].required is expected_required | L117→L118 (Đúng); L118→L119 (lặp); L118→thoát hàm (thoát vòng lặp); L119→L120 (Đúng); L119→L121 (Sai); L121→L123 (Sai); L123→L124 (Đúng) | Pass |
| U179-WB-04 | Kịch bản dựng trong test: speaker orga serializer init without event keeps availabilities | assert "availabilities" in serializer.fields; assert serializer.fields["availabilities"].required is False | L117→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U179-WB-01: `Unit/bo_test_c2/test_U179_SpeakerOrgaSerializer___init.py::test_speaker_orga_serializer_init_configures_cfp_fields[True-False-True-False]`
- U179-WB-02: `Unit/bo_test_c2/test_U179_SpeakerOrgaSerializer___init.py::test_speaker_orga_serializer_init_configures_cfp_fields[False-False-False-None]`
- U179-WB-03: `Unit/bo_test_c2/test_U179_SpeakerOrgaSerializer___init.py::test_speaker_orga_serializer_init_configures_cfp_fields[True-True-True-True]`
- U179-WB-04: `Unit/bo_test_c2/test_U179_SpeakerOrgaSerializer___init.py::test_speaker_orga_serializer_init_without_event_keeps_availabilities`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
