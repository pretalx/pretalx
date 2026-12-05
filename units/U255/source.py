 107 |     def draw(self):
 108 |         self.text_location = 0
 109 |         self.canv.rect(0, 0, self.width, self.height)
 110 | 
 111 |         self.canv.rotate(90)
 112 |         self.canv.setFont(self.heading_font_name, 16)
 113 |         self.canv.drawString(
 114 |             25 * mm, -12 * mm, _text(self.submission.submission_type.name)
 115 |         )
 116 |         self.canv.rotate(-90)
 117 | 
 118 |         qr_code = qr.QrCodeWidget(self.submission.orga_urls.quick_schedule.full())
 119 |         bounds = qr_code.getBounds()
 120 |         width = bounds[2] - bounds[0]
 121 |         height = bounds[3] - bounds[1]
 122 |         drawing = Drawing(45, 45, transform=[45 / width, 0, 0, 45 / height, 0, 0])
 123 |         drawing.add(qr_code)
 124 |         renderPDF.draw(drawing, self.canv, 15, 10)
 125 | 
 126 |         self.render_paragraph(
 127 |             Paragraph(_text(self.submission.title, 200), style=self.styles["Title"]),
 128 |             gap=10,
 129 |         )
 130 |         self.render_paragraph(
 131 |             Paragraph(
 132 |                 _text(
 133 |                     ", ".join(
 134 |                         s.get_display_name() for s in self.submission.sorted_speakers
 135 |                     )
 136 |                 ),
 137 |                 style=self.styles["Speaker"],
 138 |             )
 139 |         )
 140 |         self.render_paragraph(
 141 |             Paragraph(
 142 |                 _("{} minutes, #{}, {}, {}").format(
 143 |                     self.submission.get_duration(),
 144 |                     self.submission.code,
 145 |                     self.submission.content_locale,
 146 |                     self.submission.state,
 147 |                 ),
 148 |                 style=self.styles["Meta"],
 149 |             )
 150 |         )
 151 | 
 152 |         if self.submission.abstract:
 153 |             self.render_paragraph(
 154 |                 Paragraph(
 155 |                     _text(self.submission.abstract, 140), style=self.styles["Meta"]
 156 |                 )
 157 |             )
 158 | 
 159 |         if self.submission.notes:
 160 |             self.render_paragraph(
 161 |                 Paragraph(_text(self.submission.notes, 140), style=self.styles["Meta"])
 162 |             )
