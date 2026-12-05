from types import SimpleNamespace

from pretalx.api.serializers.mixins import PretalxSerializer


def test_V2_132_BB_01_key_in_data_overrides_instance():
    s = SimpleNamespace(instance=SimpleNamespace(title="Old"))
    assert PretalxSerializer.get_with_fallback(s, {"title": "New"}, "title") == "New"


def test_V2_132_BB_02_key_in_data_falsy_value_not_overridden():
    s = SimpleNamespace(instance=SimpleNamespace(title="Old"))
    assert PretalxSerializer.get_with_fallback(s, {"title": None}, "title") is None


def test_V2_132_BB_03_key_missing_falls_back_to_instance_attr():
    s = SimpleNamespace(instance=SimpleNamespace(title="Old"))
    assert PretalxSerializer.get_with_fallback(s, {}, "title") == "Old"


def test_V2_132_BB_04_key_missing_instance_lacks_attr():
    s = SimpleNamespace(instance=SimpleNamespace(other=1))
    assert PretalxSerializer.get_with_fallback(s, {}, "title") is None


def test_V2_132_BB_05_key_missing_instance_is_none():
    s = SimpleNamespace(instance=None)
    assert PretalxSerializer.get_with_fallback(s, {}, "title") is None
