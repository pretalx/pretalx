# V2-285 (LargeResultSetPage.end_index) — Bộ test Giá trị biên & Cận biên
from types import SimpleNamespace

import pytest
from pretalx.common.views.pagination import LargeResultSetPage


@pytest.mark.parametrize(
    ("object_list", "start_idx", "expected"),
    [
        ([], 1, 0),
        (["item1"], 1, 1),
        (["item1"], 2, 2),
        (["item1", "item2"], 1, 2),
    ],
    ids=["V2-285-BB-04", "V2-285-BB-05", "V2-285-BB-06", "V2-285-BB-07"],
)
def test_end_index_boundaries(object_list, start_idx, expected):
    page = SimpleNamespace(object_list=object_list, start_index=lambda: start_idx)
    assert LargeResultSetPage.end_index(page) == expected
