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
