# U255 · `SubmissionCard.draw`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/cards.py`](../../../../src/pretalx/submission/interfaces/cards.py) dòng 107–162 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 6 nút, E = 7 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 7 − 6 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_U255_SubmissionCard_draw.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U255_SubmissionCard_draw.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
107      def draw(self):
108          self.text_location = 0
109          self.canv.rect(0, 0, self.width, self.height)
110  
111          self.canv.rotate(90)
112          self.canv.setFont(self.heading_font_name, 16)
113          self.canv.drawString(
114              25 * mm, -12 * mm, _text(self.submission.submission_type.name)
115          )
116          self.canv.rotate(-90)
117  
118          qr_code = qr.QrCodeWidget(self.submission.orga_urls.quick_schedule.full())
119          bounds = qr_code.getBounds()
120          width = bounds[2] - bounds[0]
121          height = bounds[3] - bounds[1]
122          drawing = Drawing(45, 45, transform=[45 / width, 0, 0, 45 / height, 0, 0])
123          drawing.add(qr_code)
124          renderPDF.draw(drawing, self.canv, 15, 10)
125  
126          self.render_paragraph(
127              Paragraph(_text(self.submission.title, 200), style=self.styles["Title"]),
128              gap=10,
129          )
130          self.render_paragraph(
131              Paragraph(
132                  _text(
133                      ", ".join(
134                          s.get_display_name() for s in self.submission.sorted_speakers
135                      )
136                  ),
137                  style=self.styles["Speaker"],
138              )
139          )
140          self.render_paragraph(
141              Paragraph(
142                  _("{} minutes, #{}, {}, {}").format(
143                      self.submission.get_duration(),
144                      self.submission.code,
145                      self.submission.content_locale,
146                      self.submission.state,
147                  ),
148                  style=self.styles["Meta"],
149              )
150          )
151  
152          if self.submission.abstract:
153              self.render_paragraph(
154                  Paragraph(
155                      _text(self.submission.abstract, 140), style=self.styles["Meta"]
156                  )
157              )
158  
159          if self.submission.notes:
160              self.render_paragraph(
161                  Paragraph(_text(self.submission.notes, 140), style=self.styles["Meta"])
162              )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L108–152: if self.submission.abstract"}
  B2["L153: self.render_paragraph("]
  B3{"L159: if self.submission.notes"}
  B4["L160: self.render_paragraph("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L152→L153 (Đúng) | U255-WB-02 |
| 2 | L152→L159 (Sai) | U255-WB-01 |
| 3 | L159→L160 (Đúng) | U255-WB-02 |
| 4 | L159→thoát hàm (Sai) | U255-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U255-WB-01 | abstract=''; notes=''; speakers=[] | expected_paragraphs=3 ¦ assert card.text_location == 0; assert len(pdf_draws) == 1; assert len(rendered_paragraphs) == expected_paragraphs; … (+2 assert) | L152→L159 (Sai); L159→thoát hàm (Sai) | Pass |
| U255-WB-02 | abstract='An abstract'; notes='Internal notes'; speakers=[namespace(get_display_name=<function <lambda> at 0x00000229EAE43880>)] | expected_paragraphs=5 ¦ assert card.text_location == 0; assert len(pdf_draws) == 1; assert len(rendered_paragraphs) == expected_paragraphs; … (+2 assert) | L152→L153 (Đúng); L159→L160 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U255-WB-01: `Unit/bo_test_c2/test_U255_SubmissionCard_draw.py::test_submission_card_draw_renders_optional_sections[--speakers1-3]`
- U255-WB-02: `Unit/bo_test_c2/test_U255_SubmissionCard_draw.py::test_submission_card_draw_renders_optional_sections[An abstract-Internal notes-speakers0-5]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
