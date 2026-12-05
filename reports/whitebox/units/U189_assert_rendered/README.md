# U189 · `assert_rendered`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/render.py`](../../../../src/pretalx/mail/domain/render.py) dòng 24–42 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 7 nút, E = 9 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 9 − 7 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 2 |
| File test | [`test_mail_domain_render_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_mail_domain_render_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
24  def assert_rendered(subject, text, text_html):
25      """Construction-time guard: ``subject`` / ``text`` must be
26      ``FormattedString`` (from :func:`format_map`) or ``SafeString``
27      (from :func:`mark_safe`); ``text_html`` may also be ``None``. Markers
28      do not survive the DB round-trip, so the persisted send path
29      (``send_draft``) cannot re-validate."""
30      for name, value, accept_none in (
31          ("subject", subject, False),
32          ("text", text, False),
33          ("text_html", text_html, True),
34      ):
35          if accept_none and value is None:
36              continue
37          if not isinstance(value, (FormattedString, SafeString)):
38              optional = " or None" if accept_none else ""
39              raise TypeError(
40                  f"Mail {name} must be a FormattedString or SafeString{optional}, "
41                  f"got {type(value).__name__}."
42              )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L30: for (name, value, accept_none) in (('subject', subject, Fal…"}
  B2{"L35: if accept_none and value is None"}
  B3["L36: continue"]
  B4{"L37: if not isinstance(value, (FormattedString, SafeString))"}
  B5["L38–39: optional = #quot; or None#quo… … raise TypeError("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- lặp --> B2
  B1 -- thoát vòng lặp --> EXIT
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B1
  B4 -- Sai --> B1
  B4 -- Đúng --> B5
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L30→L35 (lặp) | U189-WB-01, U189-WB-02 |
| 2 | L30→thoát hàm (thoát vòng lặp) | U189-WB-01 |
| 3 | L35→L36 (Đúng) | U189-WB-01 |
| 4 | L35→L37 (Sai) | U189-WB-01, U189-WB-02 |
| 5 | L37→L30 (Sai) | U189-WB-01 |
| 6 | L37→L38 (Đúng) | U189-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U189-WB-01 | Kịch bản dựng trong test: accepts valid types and none html | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L30→L35 (lặp); L30→thoát hàm (thoát vòng lặp); L35→L36 (Đúng); L35→L37 (Sai); L37→L30 (Sai) | Pass |
| U189-WB-02 | subject='plain'; text='body'; text_html=None | expected_msg='Mail subject must be a FormattedString or SafeString.' ¦ ném TypeError | L30→L35 (lặp); L35→L37 (Sai); L37→L38 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U189-WB-01: `Unit/whitebox/test_mail_domain_render_units.py::test_assert_rendered_accepts_valid_types_and_none_html`
- U189-WB-02: `Unit/whitebox/test_mail_domain_render_units.py::test_assert_rendered_rejects_unrendered_strings[plain-body-None-Mail subject must be a FormattedString or SafeString.]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
