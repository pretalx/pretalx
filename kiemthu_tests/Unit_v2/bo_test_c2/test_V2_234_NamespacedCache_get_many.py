# V2-234 (NamespacedCache.get_many) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest

from pretalx.common.cache import NamespacedCache

pytestmark = pytest.mark.unit


def _make_stub(values_to_return):
    captured = {}

    def fake_prefix_keys(keys):
        captured["keys"] = keys
        return [f"p:{k}" for k in keys]

    def fake_get_many(prefixed_keys):
        captured["prefixed"] = prefixed_keys
        return values_to_return

    obj = SimpleNamespace(
        cache=SimpleNamespace(get_many=fake_get_many),
        _prefix_keys=fake_prefix_keys,
        _strip_prefix=lambda k: k.removeprefix("p:"),
    )
    return obj, captured


def test_V2_234_C2_loop_0_iterations():
    """Nhánh L48→L50 (thoát vòng lặp ngay): values rỗng -> vòng lặp chạy 0 lần."""
    obj, captured = _make_stub({})
    assert NamespacedCache.get_many(obj, []) == {}
    assert captured["prefixed"] == []


def test_V2_234_C2_loop_1_iteration():
    """Nhánh L48→L49 (lặp 1 lần) rồi L48→L50."""
    obj, _ = _make_stub({"p:a": "val_a"})
    assert NamespacedCache.get_many(obj, ["a"]) == {"a": "val_a"}


def test_V2_234_C2_loop_2_iterations():
    """Nhánh L48→L49 (lặp 2 lần) rồi L48→L50."""
    obj, _ = _make_stub({"p:a": "val_a", "p:b": "val_b"})
    assert NamespacedCache.get_many(obj, ["a", "b"]) == {"a": "val_a", "b": "val_b"}
