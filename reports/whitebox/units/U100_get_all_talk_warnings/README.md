# U100 · `get_all_talk_warnings`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/schedule/domain/warnings.py`](../../../../src/pretalx/schedule/domain/warnings.py) dòng 171–236 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 17 nút, E = 22 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 22 − 17 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 2 |
| File test | [`test_schedule_domain_warnings_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_schedule_domain_warnings_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
171  def get_all_talk_warnings(schedule, ids=None, filter_updated=None):
172      show_signup_warnings = schedule.event.get_feature_flag("attendee_signup")
173      talks = (
174          schedule.talks.filter(
175              submission__isnull=False, start__isnull=False, room__isnull=False
176          )
177          .select_related(
178              "submission",
179              "submission__submission_type",
180              "submission__track",
181              "room",
182              "submission__event",
183              "schedule__event",
184          )
185          .with_sorted_speakers()
186          .prefetch_related("submission__speakers__availabilities")
187      )
188      if show_signup_warnings:
189          talks = annotate_slot_requires_signup(talks)
190      if filter_updated:
191          talks = talks.filter(updated__gte=filter_updated)
192      with_speakers = schedule.event.cfp.request_availabilities
193      room_avails = defaultdict(
194          list,
195          {
196              room.pk: room.full_availability
197              for room in schedule.event.rooms.visible().prefetch_related(
198                  "availabilities"
199              )
200          },
201      )
202      talk_list = list(talks)
203      if talk_list:
204          is_full_scan = not filter_updated
205          subset_pks = None if is_full_scan else {t.pk for t in talk_list}
206          # Pull extra slots so overlaps against them are detected: breaks
207          # (no submission, excluded from ``talks``) for the full scan, every
208          # other scheduled slot for subset mode.
209          extra_slots_qs = (
210              schedule.talks.filter(start__isnull=False, room__isnull=False)
211              .select_related("submission", "submission__submission_type")
212              .with_sorted_speakers()
213          )
214          if is_full_scan:
215              extra_slots_qs = extra_slots_qs.filter(submission__isnull=True)
216          else:
217              extra_slots_qs = extra_slots_qs.exclude(pk__in=subset_pks)
218          scan_set = talk_list + list(extra_slots_qs)
219          room_overlap_ids, speaker_overlaps_by_talk = _compute_overlap_maps(
220              scan_set, subset_pks=subset_pks
221          )
222      else:
223          room_overlap_ids, speaker_overlaps_by_talk = set(), {}
224      result = {}
225      for talk in talk_list:
226          talk_warnings = get_talk_warnings(
227              schedule,
228              talk=talk,
229              with_speakers=with_speakers,
230              room_avails=room_avails.get(talk.room_id) if talk.room_id else None,
231              room_overlap_ids=room_overlap_ids,
232              speaker_overlaps_by_talk=speaker_overlaps_by_talk,
233          )
234          if talk_warnings:
235              result[talk] = talk_warnings
236      return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L172–188: if show_signup_warnings"}
  B2["L189: talks = annotate_slot_requires_signup(talks)"]
  B3{"L190: if filter_updated"}
  B4["L191: talks = talks.filter(updated__gte=filter_updated)"]
  B5{"L192–203: if talk_list"}
  B6{"L204–214: if is_full_scan"}
  B7["L215: extra_slots_qs = extra_slots_qs.filter(submission__isnull=T…"]
  B8["L217: extra_slots_qs = extra_slots_qs.exclude(pk__in=subset_pks)"]
  B9["L218–219: scan_set = talk_list + list(e… … room_overlap_ids, speaker_ove…"]
  B10["L223: room_overlap_ids, speaker_overlaps_by_talk = set(), {}"]
  B11["L224: result = {}"]
  B12{"L225: for talk in talk_list"}
  B13{"L226–234: if talk_warnings"}
  B14["L235: result[talk] = talk_warnings"]
  B15["L236: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B10
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B9
  B8 --> B9
  B9 --> B11
  B10 --> B11
  B11 --> B12
  B12 -- lặp --> B13
  B12 -- thoát vòng lặp --> B15
  B13 -- Sai --> B12
  B13 -- Đúng --> B14
  B14 --> B12
  B15 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L188→L189 (Đúng) | U100-WB-01 |
| 2 | L188→L190 (Sai) | U100-WB-02 |
| 3 | L190→L191 (Đúng) | U100-WB-01 |
| 4 | L190→L192 (Sai) | U100-WB-02, U100-WB-01 |
| 5 | L203→L204 (Đúng) | U100-WB-01 |
| 6 | L203→L223 (Sai) | U100-WB-02 |
| 7 | L214→L215 (Đúng) | U100-WB-01 |
| 8 | L214→L217 (Sai) | U100-WB-01 |
| 9 | L225→L226 (lặp) | U100-WB-01 |
| 10 | L225→L236 (thoát vòng lặp) | U100-WB-02, U100-WB-01 |
| 11 | L234→L225 (Sai) | U100-WB-01 |
| 12 | L234→L235 (Đúng) | U100-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U100-WB-01 | Kịch bản dựng trong test: full scan and filtered scan | assert list(full_result.keys()) == [talk_with_warning]; assert full_result[talk_with_warning][0]["type"] == "room_overlap"; assert list(filtered_result.keys()) == [talk_with_warning] | L188→L189 (Đúng); L190→L191 (Đúng); L190→L192 (Sai); L203→L204 (Đúng); L214→L215 (Đúng); L214→L217 (Sai); L225→L226 (lặp); L225→L236 (thoát vòng lặp); L234→L225 (Sai); L234→L235 (Đúng) | Pass |
| U100-WB-02 | Kịch bản dựng trong test: empty talks | assert warnings_domain.get_all_talk_warnings(schedule) == {} | L188→L190 (Sai); L190→L192 (Sai); L203→L223 (Sai); L225→L236 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U100-WB-01: `Unit/whitebox/test_schedule_domain_warnings_units.py::test_get_all_talk_warnings_full_scan_and_filtered_scan`
- U100-WB-02: `Unit/whitebox/test_schedule_domain_warnings_units.py::test_get_all_talk_warnings_empty_talks`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
