from pretalx.cfp.forms import count_length


def test_coverage_smoke(sample_text):
    assert count_length(sample_text, "chars") == 3