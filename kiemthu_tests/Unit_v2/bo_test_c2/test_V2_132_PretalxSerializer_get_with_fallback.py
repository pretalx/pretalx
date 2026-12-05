from types import SimpleNamespace

from pretalx.api.serializers.mixins import PretalxSerializer


def test_V2_132_C2_branch_L123_true():
    """Phủ nhánh L123->L124 (if key in data: Đúng)."""
    s = SimpleNamespace(instance=SimpleNamespace(name="old"))
    assert PretalxSerializer.get_with_fallback(s, {"name": "new"}, "name") == "new"


def test_V2_132_C2_branch_L123_false_L125_true():
    """Phủ nhánh L123->L125 (Sai) và L125->L126 (if self.instance: Đúng)."""
    s = SimpleNamespace(instance=SimpleNamespace(name="old"))
    assert PretalxSerializer.get_with_fallback(s, {}, "name") == "old"


def test_V2_132_C2_branch_L123_false_L125_false():
    """Phủ nhánh L123->L125 (Sai) và L125->thoát hàm (if self.instance: Sai)."""
    s = SimpleNamespace(instance=None)
    assert PretalxSerializer.get_with_fallback(s, {}, "name") is None
