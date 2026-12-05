# U150 · `PretalxCeleryExceptionReporter.get_extra_intro`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/exceptions.py`](../../../../src/pretalx/common/exceptions.py) dòng 89–99 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 10 nút, E = 13 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 13 − 10 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 3 |
| File test | [`test_U150_PretalxCeleryExceptionReporter_get_extra_intro.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U150_PretalxCeleryExceptionReporter_get_extra_intro.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
89      def get_extra_intro(self):
90          intro = ""
91          if self.celery_args and len(self.celery_args) == 2:
92              cargs, ckwargs = self.celery_args
93              if cargs and hasattr(cargs, "__iter__"):
94                  cargs = ", ".join(cargs)
95              if cargs:
96                  intro += f"\nTask args: {cargs}"
97              if ckwargs:
98                  intro += f"\nTask kwargs: {ckwargs}"
99          return intro
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L90–91: if self.celery_args and len(self.celery_args) == 2"}
  B2{"L92–93: if cargs and hasattr(cargs, '__iter__')"}
  B3["L94: cargs = #quot;, #quot;.join(cargs)"]
  B4{"L95: if cargs"}
  B5["L96: intro += f#quot;\nTask args: {cargs}#quot;"]
  B6{"L97: if ckwargs"}
  B7["L98: intro += f#quot;\nTask kwargs: {ckwargs}#quot;"]
  B8["L99: return intro"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B8
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L91→L92 (Đúng) | U150-WB-02, U150-WB-01 |
| 2 | L91→L99 (Sai) | U150-WB-03 |
| 3 | L93→L94 (Đúng) | U150-WB-02 |
| 4 | L93→L95 (Sai) | U150-WB-01 |
| 5 | L95→L96 (Đúng) | U150-WB-02 |
| 6 | L95→L97 (Sai) | U150-WB-01 |
| 7 | L97→L98 (Đúng) | U150-WB-02 |
| 8 | L97→L99 (Sai) | U150-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U150-WB-01 | celery_args=([], {}) | expected='' ¦ assert reporter.get_extra_intro() == expected | L91→L92 (Đúng); L93→L95 (Sai); L95→L97 (Sai); L97→L99 (Sai) | Pass |
| U150-WB-02 | celery_args=(['a', 'b'], {'k': 'v'}) | expected="\nTask args: a, b\nTask kwargs: {'k': 'v'}" ¦ assert reporter.get_extra_intro() == expected | L91→L92 (Đúng); L93→L94 (Đúng); L95→L96 (Đúng); L97→L98 (Đúng) | Pass |
| U150-WB-03 | celery_args=None | expected='' ¦ assert reporter.get_extra_intro() == expected | L91→L99 (Sai) | Pass |

Test tương ứng (pytest node id):

- U150-WB-01: `Unit/bo_test_c2/test_U150_PretalxCeleryExceptionReporter_get_extra_intro.py::test_celery_exception_reporter_get_extra_intro[celery_args2-]`
- U150-WB-02: `Unit/bo_test_c2/test_U150_PretalxCeleryExceptionReporter_get_extra_intro.py::test_celery_exception_reporter_get_extra_intro[celery_args3-\nTask args: a, b\nTask kwargs: {'k': 'v'}]`
- U150-WB-03: `Unit/bo_test_c2/test_U150_PretalxCeleryExceptionReporter_get_extra_intro.py::test_celery_exception_reporter_get_extra_intro[None-]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
