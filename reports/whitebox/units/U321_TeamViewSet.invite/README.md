# U321 · `TeamViewSet.invite`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 1/2 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/team.py`](../../../../src/pretalx/api/views/team.py) dòng 107–121 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 3 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 3 − 4 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_U321_TeamViewSet_invite.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U321_TeamViewSet_invite.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
100      @extend_schema(
101          summary="Invite Member to Team",
102          tags=["teams"],
103          description="Creates a team invite, and sends an invite.",
104          request=TeamInviteCreateSerializer,
105      )
106      @action(detail=True, methods=["post"])
107      def invite(self, request, *args, **kwargs):
108          team = self.get_object()
109          input_serializer = TeamInviteCreateSerializer(data=request.data)
110          input_serializer.is_valid(raise_exception=True)
111          email = input_serializer.validated_data["email"]
112  
113          try:
114              invite = create_team_invite(team=team, email=email)
115          except DjangoValidationError as exc:
116              raise exceptions.ValidationError(exc.messages[0]) from None
117  
118          output_serializer = TeamInviteSerializer(
119              invite, context=self.get_serializer_context()
120          )
121          return Response(output_serializer.data, status=status.HTTP_201_CREATED)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L108–121: team = self.get_object() … return Response(output_serial…"]
  B2["L115–116: except DjangoValidationError … … raise exceptions.ValidationEr…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
  B2 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định duy nhất là khớp `except`; coverage.py không coi `try/except` là nhánh.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `except DjangoValidationError` (L115) | except | khớp: U321-WB-01 | không khớp: **chưa phủ** |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U321-WB-01 | Kịch bản dựng trong test: team invite translates django validation error | assert exc_info.value.detail == ["Already invited"]; ném exceptions.ValidationError | except DjangoValidationError = khớp | Pass |

Test tương ứng (pytest node id):

- U321-WB-01: `Unit/bo_test_c2/test_U321_TeamViewSet_invite.py::test_team_invite_translates_django_validation_error`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
