# U315 · `MailTemplateSerializer.validate_subject`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 2/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/serializers/mail.py`](../../../../src/pretalx/api/serializers/mail.py) dòng 22–25 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_U315_MailTemplateSerializer_validate_subject.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U315_MailTemplateSerializer_validate_subject.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
22      def validate_subject(self, value):
23          template = self.instance or MailTemplate(event=self.event)
24          validate_text_placeholders(value, placeholders_for_template(template))
25          return value
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L23–25: template = self.instance or M… … return value"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `self.instance` (L23) | toán hạng or | Đúng: U315-WB-02 | Sai: U315-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U315-WB-01 | Kịch bản dựng trong test: mail template serializer validate subject creates temp template without instance | assert result == "Welcome to {event_name}"; assert isinstance(captured["template"], DummyTemplate); assert captured["template"].event is event; … (+1 assert) | self.instance = Sai | Pass |
| U315-WB-02 | Kịch bản dựng trong test: mail template serializer validate subject uses existing instance | assert result == "Hello {name}"; assert calls == [("Hello {name}", ["name"])] | self.instance = Đúng | Pass |

Test tương ứng (pytest node id):

- U315-WB-01: `Unit/bo_test_c2/test_U315_MailTemplateSerializer_validate_subject.py::test_mail_template_serializer_validate_subject_creates_temp_template_without_instance`
- U315-WB-02: `Unit/bo_test_c2/test_U315_MailTemplateSerializer_validate_subject.py::test_mail_template_serializer_validate_subject_uses_existing_instance`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
