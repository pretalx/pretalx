import pytest

from pretalx.submission.models import CfP


@pytest.mark.parametrize(
    "fields, expected",
    [
        ({"tags": {"min": 1, "max": 3}}, (1, 3)),
        ({"tags": {"visibility": "optional"}}, (None, None)),
        ({}, (None, None)),
    ],
    ids=["U396-BB-01", "U396-BB-02", "U396-BB-03"],
)
def test_tag_limits(fields, expected):
    assert CfP(fields=fields).tag_limits == expected
