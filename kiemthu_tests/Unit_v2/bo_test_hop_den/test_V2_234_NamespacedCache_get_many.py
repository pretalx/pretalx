"""V2-234 (NamespacedCache.get_many) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): keys
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common.cache import NamespacedCache

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _make_cache(store):
    fake_backend = SimpleNamespace(
        get_many=lambda prefixed: {k: store[k] for k in prefixed if k in store}
    )
    obj = SimpleNamespace(
        cache=fake_backend,
        _prefix_keys=lambda keys: [f"ns:{k}" for k in keys],
        _strip_prefix=lambda k: k.removeprefix("ns:"),
    )
    return obj

def test_V2_234_BB_01_empty_keys():
    obj = _make_cache({})
    assert NamespacedCache.get_many(obj, []) == {}

def test_V2_234_BB_02_all_keys_hit():
    obj = _make_cache({"ns:a": "1", "ns:b": "2"})
    assert NamespacedCache.get_many(obj, ["a", "b"]) == {"a": "1", "b": "2"}

def test_V2_234_BB_03_partial_hit():
    obj = _make_cache({"ns:a": "1"})
    assert NamespacedCache.get_many(obj, ["a", "b"]) == {"a": "1"}

def test_V2_234_BB_04_all_keys_miss():
    obj = _make_cache({"ns:a": "1"})
    assert NamespacedCache.get_many(obj, ["x", "y"]) == {}

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_cache_bva(store):
    fake_backend = SimpleNamespace(
        get_many=lambda prefixed: {k: store[k] for k in prefixed if k in store}
    )
    return SimpleNamespace(
        cache=fake_backend,
        _prefix_keys=lambda keys: [f"ns:{k}" for k in keys],
        _strip_prefix=lambda k: k.removeprefix("ns:"),
    )

def test_V2_234_BVA_01_boundary_zero_keys():
    obj = _make_cache_bva({})
    assert NamespacedCache.get_many(obj, []) == {}

def test_V2_234_BVA_02_near_boundary_one_key():
    obj = _make_cache_bva({"ns:k1": "v1"})
    assert NamespacedCache.get_many(obj, ["k1"]) == {"k1": "v1"}

def test_V2_234_BVA_03_near_boundary_two_keys():
    obj = _make_cache_bva({"ns:k1": "v1", "ns:k2": "v2"})
    assert NamespacedCache.get_many(obj, ["k1", "k2"]) == {"k1": "v1", "k2": "v2"}
