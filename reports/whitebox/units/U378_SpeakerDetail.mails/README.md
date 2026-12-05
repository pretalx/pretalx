# U378 · `SpeakerDetail.mails`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/speaker.py`](../../../../src/pretalx/orga/views/speaker.py) dòng 162–170 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U378_SpeakerDetail_mails.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U378_SpeakerDetail_mails.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
160      @context
161      @cached_property
162      def mails(self):
163          if not self.can_view_history:
164              return self.request.event.queued_mails.none()
165          return (
166              self.request.event.queued_mails.filter(to_speakers=self.object)
167              .filter(state=QueuedMailStates.SENT)
168              .distinct()
169              .order_by("-sent")
170          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L163: if not self.can_view_history"}
  B2["L164: return self.request.event.queued_mails.none()"]
  B3["L165: return ("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L163→L164 (Đúng) | U378-WB-02 |
| 2 | L163→L165 (Sai) | U378-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U378-WB-01 | Kịch bản dựng trong test: speaker detail mails filters sent mails when history visible | assert result == "sent-qs"; assert queued_mails.calls == [ ("filter", {"to_speakers": speaker_obj}), ("filter", {"state": speaker_views.QueuedMailStates.SENT}), ("distinct",), ("order_by", ("-sent",)), ] | L163→L165 (Sai) | Pass |
| U378-WB-02 | Kịch bản dựng trong test: speaker detail mails returns empty when history hidden | assert result == "none-qs"; assert queued_mails.calls == [("none",)] | L163→L164 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U378-WB-01: `Unit/bo_test_c2/test_U378_SpeakerDetail_mails.py::test_speaker_detail_mails_filters_sent_mails_when_history_visible`
- U378-WB-02: `Unit/bo_test_c2/test_U378_SpeakerDetail_mails.py::test_speaker_detail_mails_returns_empty_when_history_hidden`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
