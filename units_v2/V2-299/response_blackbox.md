# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-299` (`TrustedPlainMailTextPlaceholder.render_sample`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/mail/domain/placeholders.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_299_TrustedPlainMailTextPlaceholder_render_sample.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self._sample | P1: callable nhận event → gọi self._sample(event) và trả về kết quả; P2: giá trị không phải callable (ví dụ chuỗi tĩnh 'Sample text') → trả về trực tiếp self._sample | không có |
| Event | P1: đối tượng Event hợp lệ → được truyền làm đối số cho self._sample(event) khi self._sample là callable | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-299-BB-01` | Phân hoạch | self._sample: P1; event: P1 | self._sample = lambda e: f'Event: {e.name}' | TrustedPlainMailTextPlaceholder.render_sample(obj, event=stub(name='PyCon')) | Event: PyCon | Đúng như kết quả mong đợi | **Pass** |
| `V2-299-BB-02` | Phân hoạch | self._sample: P2; event: P1 | self._sample = 'Static sample' | TrustedPlainMailTextPlaceholder.render_sample(obj, event=stub(name='PyCon')) | Static sample | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_299_TrustedPlainMailTextPlaceholder_render_sample.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_299_TrustedPlainMailTextPlaceholder_render_sample.py
"""V2-299 (TrustedPlainMailTextPlaceholder.render_sample) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._sample, event
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from pretalx.mail.domain.placeholders import TrustedPlainMailTextPlaceholder

def test_V2_299_BB_01_callable_sample():
    """V2-299-BB-01: _sample là callable -> gọi _sample(event) và trả về kết quả."""
    obj = SimpleNamespace(_sample=lambda e: f"Event: {e.name}")
    event = SimpleNamespace(name="PyCon")

    result = TrustedPlainMailTextPlaceholder.render_sample(obj, event)

    assert result == "Event: PyCon"

def test_V2_299_BB_02_static_sample():
    """V2-299-BB-02: _sample là giá trị tĩnh -> trả về nguyên giá trị."""
    obj = SimpleNamespace(_sample="Static sample")
    event = SimpleNamespace(name="PyCon")

    result = TrustedPlainMailTextPlaceholder.render_sample(obj, event)

    assert result == "Static sample"
```
