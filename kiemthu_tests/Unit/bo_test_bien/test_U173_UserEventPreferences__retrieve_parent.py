# U173 (UserEventPreferences._retrieve_parent) — Bộ test Biên & Cận biên


import pytest


from pretalx.person.models.preferences import UserEventPreferences


def _prefs(data):
    return UserEventPreferences(preferences=data)


@pytest.mark.parametrize('data, path, create, exp_parent, exp_key, exp_prefs', [({'a': 1}, 'a', False, 'root', 'a', {'a': 1}), ({}, 'x.y', False, None, 'y', {})], ids=['U173-BB-06', 'U173-BB-07'])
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
