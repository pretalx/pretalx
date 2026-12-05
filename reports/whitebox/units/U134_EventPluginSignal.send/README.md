# U134 · `EventPluginSignal.send`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/signals.py`](../../../../src/pretalx/common/signals.py) dòng 60–89 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 13 nút, E = 16 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (đồ thị có P = 2 thành phần rời: E − N + 2P = 7) |
| Nhánh C2 | 10/10 |
| Số test case | 3 |
| File test | [`test_U134_EventPluginSignal_send.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U134_EventPluginSignal_send.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
60      def send(self, sender, **named) -> list[tuple[Callable, Any]]:
61          """Send signal from sender to all connected receivers that belong to
62          plugins enabled for the given Event.
63  
64          sender is required to be an instance of
65          ``pretalx.event.models.Event``.
66          """
67          from pretalx.event.models import Event  # noqa: PLC0415 -- leaf
68  
69          if sender and not isinstance(sender, Event):
70              raise ValueError("Sender needs to be an event.")
71  
72          responses = []
73          if (
74              not self.receivers
75              or self.sender_receivers_cache.get(sender) is NO_RECEIVERS
76          ):
77              return responses
78  
79          if not app_cache:
80              _populate_app_cache()
81  
82          for receiver in self.get_live_receivers(sender):
83              if self._is_active(sender, receiver):
84                  response = receiver(signal=self, sender=sender, **named)
85                  responses.append((receiver, response))
86          return sorted(
87              responses,
88              key=lambda response: (response[0].__module__, response[0].__name__),
89          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L67: from pretalx.event.models import Event # noqa: PLC0415 -- l…"]
  B2{"L69: if sender and (not isinstance(sender, Event))"}
  B3["L70: raise ValueError(#quot;Sender needs to be an event.#quot;)"]
  B4{"L72–73: if not self.receivers or self.sender_receivers_cache.get(se…"}
  B5["L77: return responses"]
  B6{"L79: if not app_cache"}
  B7["L80: _populate_app_cache()"]
  B8{"L82: for receiver in self.get_live_receivers(sender)"}
  B9{"L83: if self._is_active(sender, receiver)"}
  B10["L84–85: response = receiver(signal=se… … responses.append((receiver, r…"]
  B11["L86: return sorted("]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> EXIT
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 -- lặp --> B9
  B8 -- thoát vòng lặp --> B11
  B9 -- Sai --> B8
  B9 -- Đúng --> B10
  B10 --> B8
  B11 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L69→L70 (Đúng) | U134-WB-02 |
| 2 | L69→L72 (Sai) | U134-WB-01, U134-WB-03 |
| 3 | L73→L77 (Đúng) | U134-WB-03 |
| 4 | L73→L79 (Sai) | U134-WB-01 |
| 5 | L79→L80 (Đúng) | U134-WB-01 |
| 6 | L79→L82 (Sai) | U134-WB-01 |
| 7 | L82→L83 (lặp) | U134-WB-01 |
| 8 | L82→L86 (thoát vòng lặp) | U134-WB-01 |
| 9 | L83→L82 (Sai) | U134-WB-01 |
| 10 | L83→L84 (Đúng) | U134-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U134-WB-01 | Kịch bản dựng trong test: populates app cache filters active and sorts responses | assert populated == [True]; assert result == [(r_a, "a-res"), (r_b, "b-res")] | L69→L72 (Sai); L73→L79 (Sai); L79→L80 (Đúng); L79→L82 (Sai); L82→L83 (lặp); L82→L86 (thoát vòng lặp); L83→L82 (Sai); L83→L84 (Đúng) | Pass |
| U134-WB-02 | Kịch bản dựng trong test: raises value error for non event sender | ném ValueError | L69→L70 (Đúng) | Pass |
| U134-WB-03 | Kịch bản dựng trong test: returns empty when no receivers or no receivers cached | assert sig.send(sender=None) == []; assert sig.send(sender=event) == [] | L69→L72 (Sai); L73→L77 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U134-WB-01: `Unit/bo_test_c2/test_U134_EventPluginSignal_send.py::test_send_populates_app_cache_filters_active_and_sorts_responses`
- U134-WB-02: `Unit/bo_test_c2/test_U134_EventPluginSignal_send.py::test_send_raises_value_error_for_non_event_sender`
- U134-WB-03: `Unit/bo_test_c2/test_U134_EventPluginSignal_send.py::test_send_returns_empty_when_no_receivers_or_no_receivers_cached`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
