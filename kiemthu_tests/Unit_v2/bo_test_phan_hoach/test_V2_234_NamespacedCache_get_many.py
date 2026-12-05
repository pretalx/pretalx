"""V2-234 (NamespacedCache.get_many) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `keys` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-234 (NamespacedCache.get_many) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest

from pretalx.common.cache import NamespacedCache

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
