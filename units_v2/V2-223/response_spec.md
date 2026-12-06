# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-223` (`TrackViewSet.perform_destroy`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/views/submission.py`

Dưới đây là đặc tả Input / Output của unit `TrackViewSet.perform_destroy` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-223 `TrackViewSet.perform_destroy`
`api/views/submission.py:601-611` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | `Track` | có thể xoá (`can_delete_track(instance) == True`, không bị `ProtectedError`); không thể xoá (`can_delete_track(instance) == False`); hoặc phát sinh `ProtectedError` khi `super().perform_destroy(instance)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `can_delete_track(instance)` là `True` và `super().perform_destroy(instance)` không lỗi | Gọi `super().perform_destroy(instance)`, trả về `None` |
| `can_delete_track(instance)` là `False` | Ném `serializers.ValidationError("This track is in use in a proposal and cannot be deleted.")`, không gọi `super().perform_destroy` |
| `super().perform_destroy(instance)` ném `ProtectedError` | Ném `serializers.ValidationError("This track is in use in a proposal and cannot be deleted.")` với nguyên nhân (`__cause__`) là `ProtectedError` |
