# U223 · `validate_unique_track_name`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/validators/track.py`](../../../../src/pretalx/submission/validators/track.py) dòng 8–19 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 6 nút, E = 7 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 7 − 6 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_submission_validators_track_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_validators_track_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 8  def validate_unique_track_name(track):
 9      """Reject duplicate ``Track.name`` within an event.
10  
11      Compares display strings rather than filtering on raw I18n JSON; see
12      ``validate_unique_submission_type_name`` for the rationale.
13      """
14      if not (track.event_id and track.name):
15          return
16      name = str(track.name)
17      siblings = track.event.tracks.exclude(pk=track.pk)
18      if any(str(other.name) == name for other in siblings):
19          raise ValidationError({"name": _("You already have a track by this name!")})
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L14: if not (track.event_id and track.name)"}
  B2["L15: return"]
  B3{"L16–18: if any((str(other.name) == name for other in siblings))"}
  B4["L19: raise ValidationError({#quot;name#quot;: _(#quot;You already have a track …"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L14→L15 (Đúng) | U223-WB-03 |
| 2 | L14→L16 (Sai) | U223-WB-01, U223-WB-02 |
| 3 | L18→L19 (Đúng) | U223-WB-02 |
| 4 | L18→thoát hàm (Sai) | U223-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U223-WB-01 | Kịch bản dựng trong test: allows distinct sibling names | assert siblings.excluded_pk == 5 | L14→L16 (Sai); L18→thoát hàm (Sai) | Pass |
| U223-WB-02 | Kịch bản dựng trong test: rejects duplicate name | assert "name" in exc_info.value.message_dict; ném ValidationError | L14→L16 (Sai); L18→L19 (Đúng) | Pass |
| U223-WB-03 | Kịch bản dựng trong test: skips without event or name | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L14→L15 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U223-WB-01: `Unit/whitebox/test_submission_validators_track_units.py::test_validate_unique_track_name_allows_distinct_sibling_names`
- U223-WB-02: `Unit/whitebox/test_submission_validators_track_units.py::test_validate_unique_track_name_rejects_duplicate_name`
- U223-WB-03: `Unit/whitebox/test_submission_validators_track_units.py::test_validate_unique_track_name_skips_without_event_or_name`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
