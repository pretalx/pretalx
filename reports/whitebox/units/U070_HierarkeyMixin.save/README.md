# U070 · `HierarkeyMixin.save`

**Đã phủ đủ C2: 16/16 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/mixins.py`](../../../../src/pretalx/common/forms/mixins.py) dòng 113–147 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 21 nút, E = 27 cạnh |
| V(G) = số quyết định + 1 | 8 + 1 = 9 (đồ thị có P = 1 thành phần rời: E − N + 2P = 8) |
| Nhánh C2 | 16/16 |
| Số test case | 1 |
| File test | [`test_U070_HierarkeyMixin_save.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U070_HierarkeyMixin_save.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
113      def save(self, *args, **kwargs):
114          """Saves all changed values to the database."""
115          super().save(*args, **kwargs)
116          for name in self.Meta.hierarkey_fields:
117              field = self.fields.get(name)
118              value = self.cleaned_data[name]
119              if isinstance(value, UploadedFile):
120                  # Delete old file
121                  fname = self._s.get(name, as_type=File)
122                  if fname:
123                      try:
124                          default_storage.delete(fname.name)
125                      except OSError:
126                          logger.exception("Deleting file %s failed.", fname.name)
127  
128                  # Create new file
129                  newname = default_storage.save(self.get_new_filename(value.name), value)
130                  value._name = newname  # noqa: SLF001 -- Django File internal
131                  self._s.set(name, value)
132              elif isinstance(value, File):
133                  # file is unchanged
134                  continue
135              elif not value and isinstance(field, forms.FileField):
136                  # file is deleted
137                  fname = self._s.get(name, as_type=File)
138                  if fname:
139                      try:
140                          default_storage.delete(fname.name)
141                      except OSError:
142                          logger.exception("Deleting file %s failed.", fname.name)
143                  del self._s[name]
144              elif value is None:
145                  del self._s[name]
146              elif self._s.get(name, as_type=type(value)) != value:
147                  self._s.set(name, value)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L115: super().save(*args, **kwargs)"]
  B2{"L116: for name in self.Meta.hierarkey_fields"}
  B3{"L117–119: if isinstance(value, UploadedFile)"}
  B4{"L121–122: if fname"}
  B5["L123–124: try: … default_storage.delete(fname.…"]
  B6["L125–126: except OSError: … logger.exception(#quot;Deleti…"]
  B7["L129: newname = default_storage.save(self.get_new_filename(value.…"]
  B8["L131: self._s.set(name, value)"]
  B9{"L132: if isinstance(value, File)"}
  B10["L134: continue"]
  B11{"L135: if not value and isinstance(field, forms.FileField)"}
  B12{"L137–138: if fname"}
  B13["L139–140: try: … default_storage.delete(fname.…"]
  B14["L141–142: except OSError: … logger.exception(#quot;Deleti…"]
  B15["L143: del self._s[name]"]
  B16{"L144: if value is None"}
  B17["L145: del self._s[name]"]
  B18{"L146: if self._s.get(name, as_type=type(value)) != value"}
  B19["L147: self._s.set(name, value)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B9
  B4 -- Đúng --> B5
  B4 -- Sai --> B7
  B5 --> B7
  B6 --> B7
  B8 --> B2
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B2
  B11 -- Đúng --> B12
  B11 -- Sai --> B16
  B12 -- Đúng --> B13
  B12 -- Sai --> B15
  B13 --> B15
  B14 --> B15
  B15 --> B2
  B16 -- Đúng --> B17
  B16 -- Sai --> B18
  B17 --> B2
  B18 -- Sai --> B2
  B18 -- Đúng --> B19
  B19 --> B2
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L116→L117 (lặp) | U070-WB-01 |
| 2 | L116→thoát hàm (thoát vòng lặp) | U070-WB-01 |
| 3 | L119→L121 (Đúng) | U070-WB-01 |
| 4 | L119→L132 (Sai) | U070-WB-01 |
| 5 | L122→L123 (Đúng) | U070-WB-01 |
| 6 | L122→L129 (Sai) | U070-WB-01 |
| 7 | L132→L134 (Đúng) | U070-WB-01 |
| 8 | L132→L135 (Sai) | U070-WB-01 |
| 9 | L135→L137 (Đúng) | U070-WB-01 |
| 10 | L135→L144 (Sai) | U070-WB-01 |
| 11 | L138→L139 (Đúng) | U070-WB-01 |
| 12 | L138→L143 (Sai) | U070-WB-01 |
| 13 | L144→L145 (Đúng) | U070-WB-01 |
| 14 | L144→L146 (Sai) | U070-WB-01 |
| 15 | L146→L116 (Sai) | U070-WB-01 |
| 16 | L146→L147 (Đúng) | U070-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U070-WB-01 | Kịch bản dựng trong test: hierarkey mixin save covers all branches | assert form.super_saved is True; assert deleted_paths == ["old_ok.png", "old_err.png", "del_ok.png", "del_err.png"]; assert len(saved_files) == 3; … (+6 assert) | L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L119→L121 (Đúng); L119→L132 (Sai); L122→L123 (Đúng); L122→L129 (Sai); L132→L134 (Đúng); L132→L135 (Sai); L135→L137 (Đúng); L135→L144 (Sai); L138→L139 (Đúng); L138→L143 (Sai); L144→L145 (Đúng); L144→L146 (Sai); L146→L116 (Sai); L146→L147 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U070-WB-01: `Unit/bo_test_c2/test_U070_HierarkeyMixin_save.py::test_hierarkey_mixin_save_covers_all_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
