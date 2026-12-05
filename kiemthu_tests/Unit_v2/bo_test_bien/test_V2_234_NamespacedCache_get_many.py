"""V2-234 (NamespacedCache.get_many) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `keys` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-234 (NamespacedCache.get_many) — Bộ test Biên & Cận biên (BVA)
from types import SimpleNamespace
import pytest

from pretalx.common.cache import NamespacedCache

pytestmark = pytest.mark.unit


def _make_cache(store):
    fake_backend = SimpleNamespace(
        get_many=lambda prefixed: {k: store[k] for k in prefixed if k in store}
    )
    return SimpleNamespace(
        cache=fake_backend,
        _prefix_keys=lambda keys: [f"ns:{k}" for k in keys],
        _strip_prefix=lambda k: k.removeprefix("ns:"),
    )


def test_V2_234_BVA_01_boundary_zero_keys():
    obj = _make_cache({})
    assert NamespacedCache.get_many(obj, []) == {}


def test_V2_234_BVA_02_near_boundary_one_key():
    obj = _make_cache({"ns:k1": "v1"})
    assert NamespacedCache.get_many(obj, ["k1"]) == {"k1": "v1"}


def test_V2_234_BVA_03_near_boundary_two_keys():
    obj = _make_cache({"ns:k1": "v1", "ns:k2": "v2"})
    assert NamespacedCache.get_many(obj, ["k1", "k2"]) == {"k1": "v1", "k2": "v2"}
