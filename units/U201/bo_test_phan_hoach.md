# U201 · `event_talk_urls` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/html_export.py` (dòng 83–90)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U201_event_talk_urls.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.talks (số talk) | P1: 0 talk; P2: 1 talk; P3: nhiều talk | - | 0, 1, 2 (min, min+1, nom); không có max |
| talk.public_resources | P1: rỗng; P2: resource có resource.url | P3: resource.resource rỗng/None; P4: resource.resource.url rỗng | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U201-BB-01 | event.talks (số talk): P2; talk.public_resources: P1 | event có 1 talk công khai talk1, talk1 không có public resource | event.talks=[talk1]; list(event_talk_urls(event)) | Trả về đúng 2 URL theo thứ tự: [talk1.urls.public, talk1.urls.ical] | Đúng như kết quả mong đợi | Pass |
| U201-BB-02 | event.talks (số talk): P3; talk.public_resources: P2 | 2 talk; talk1 có 1 resource với file url '/media/a.pdf', talk2 không resource | event.talks=[talk1, talk2]; list(event_talk_urls(event)) | Trả về 5 phần tử theo thứ tự: talk1.public, talk1.ical, '/media/a.pdf', talk2.public, talk2.ical | Đúng như kết quả mong đợi | Pass |
| U201-BB-03 | event.talks (số talk): P2; talk.public_resources: P3 | 1 talk có resource chỉ là link (resource.resource rỗng) | talk.public_resources=[res(resource=None, link='https://x')] | Chỉ yield public và ical (2 URL); không yield link, không lỗi | Đúng như kết quả mong đợi | Pass |
| U201-BB-04 | event.talks (số talk): P2; talk.public_resources: P4 | 1 talk có resource mà resource.resource tồn tại nhưng .url == '' | resource.resource.url='' | Không yield URL rỗng; tổng 2 URL (public, ical) | Đúng như kết quả mong đợi | Pass |
