import pytest

from pretalx.common.templatetags.page_title import title_segment


@pytest.mark.parametrize(
    "value, expected",
    [("Talks", "Talks :: "), ("  Talks ::  ", "Talks :: "), ("a::b", "a::b :: "), ("  ::  ", ""), ("a", "a :: ")],
    ids=["U340-BB-01", "U340-BB-02", "U340-BB-03", "U340-BB-04", "U340-BB-07"],
)
def test_title_segment(value, expected):
    assert title_segment(value) == expected


def test_U340_BB_05():
    with pytest.raises(AttributeError):
        title_segment(None)


def test_U340_BB_06():
    assert [title_segment(v) for v in ("", "   ", "::")] == ["", "", ""]
