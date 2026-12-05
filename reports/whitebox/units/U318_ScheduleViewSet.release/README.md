# U318 · `ScheduleViewSet.release`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 1/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/schedule.py`](../../../../src/pretalx/api/views/schedule.py) dòng 174–198 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 3 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 3 − 4 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U318_ScheduleViewSet_release.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U318_ScheduleViewSet_release.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
158      @extend_schema(
159          summary="Release a new schedule version",
160          description="Freezes the current Work-in-Progress (WIP) schedule, creating a new named version. This makes the WIP schedule available under the given version name and creates a new empty WIP schedule.",
161          request=ScheduleReleaseSerializer,
162          responses={
163              201: OpenApiResponse(
164                  description="Schedule released successfully.",
165                  response=ScheduleSerializer,
166              ),
167              400: OpenApiResponse(
168                  description="Invalid data provided (e.g., version name already exists)."
169              ),
170              403: OpenApiResponse(description="Permission denied."),
171          },
172      )
173      @action(detail=False, methods=["POST"])
174      def release(self, request, event):
175          wip_schedule = request.event.wip_schedule
176          serializer = self.get_serializer(instance=wip_schedule, data=request.data)
177          serializer.is_valid(raise_exception=True)
178  
179          version_name = serializer.validated_data.get("version")
180          comment = serializer.validated_data.get("comment")
181  
182          try:
183              schedule, _new_wip = freeze_schedule(
184                  wip_schedule,
185                  name=version_name,
186                  user=request.user,
187                  notify_speakers=False,
188                  comment=comment,
189              )
190          except ScheduleReleaseError as exc:
191              raise ValidationError(
192                  {"version": [_("This schedule version was already released.")]}
193              ) from exc
194  
195          response_serializer = ScheduleSerializer(
196              schedule, context=self.get_serializer_context()
197          )
198          return Response(response_serializer.data, status=status.HTTP_201_CREATED)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L175–198: wip_schedule = request.event.… … return Response(response_seri…"]
  B2["L190–191: except ScheduleReleaseError a… … raise ValidationError("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
  B2 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định duy nhất là khớp `except`; coverage.py không coi `try/except` là nhánh.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `except ScheduleReleaseError` (L190) | except | khớp: U318-WB-01 | không khớp: **chưa phủ** |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U318-WB-01 | Kịch bản dựng trong test: schedule release raises validation error on release error | assert "version" in exc_info.value.detail; ném ValidationError | except ScheduleReleaseError = khớp | Pass |

Test tương ứng (pytest node id):

- U318-WB-01: `Unit/bo_test_c2/test_U318_ScheduleViewSet_release.py::test_schedule_release_raises_validation_error_on_release_error`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
