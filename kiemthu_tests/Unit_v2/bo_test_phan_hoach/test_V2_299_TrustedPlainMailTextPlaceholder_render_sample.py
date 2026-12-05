# Biến đầu vào được kiểm thử: `self._sample`, `event`
# Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)
"""V2-299 · TrustedPlainMailTextPlaceholder.render_sample — Bộ test Phân hoạch (Black-box)."""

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
