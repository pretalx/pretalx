import pytest

from pretalx.person.models.preferences import UserEventPreferences


def _prefs(data):
    return UserEventPreferences(preferences=data)


@pytest.mark.parametrize(
    "data, path, create, exp_parent, exp_key, exp_prefs",
    [
        ({"a": {"b": 1}}, "a.b", False, "a", "b", {"a": {"b": 1}}),
        ({}, "x.y.z", True, {}, "z", {"x": {"y": {}}}),
        ({"a": 1}, "a", True, "root", "a", {"a": 1}),
        ({"a": 5}, "a.b", False, None, "b", {"a": 5}),
        ({"a": 1}, "a", False, "root", "a", {"a": 1}),
        ({}, "x.y", False, None, "y", {}),
    ],
    ids=["U173-BB-01", "U173-BB-02", "U173-BB-03", "U173-BB-04", "U173-BB-06", "U173-BB-07"],
)
def test_retrieve_parent(data, path, create, exp_parent, exp_key, exp_prefs):
    prefs = _prefs(data)
    parent, key = prefs._retrieve_parent(path, create=create)
    assert key == exp_key
    if exp_parent == "root":
        assert parent is prefs.preferences
    elif exp_parent == "a":
        assert parent is prefs.preferences["a"]
    else:
        assert parent == exp_parent
    assert prefs.preferences == exp_prefs


def test_U173_BB_05():
    prefs = _prefs({"a": {"b": 5}})
    with pytest.raises(TypeError, match="Key 'a.b' is a leaf node; cannot assign new keys"):
        prefs._retrieve_parent("a.b.c", create=True)
