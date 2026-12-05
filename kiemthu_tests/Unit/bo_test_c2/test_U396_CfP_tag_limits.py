# U396 (CfP.tag_limits) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.submission.models.cfp import CfP, default_fields


pytestmark = pytest.mark.unit


def test_cfp_tag_limits_uses_configured_tags_field():
    cfp = CfP(fields={"tags": {"min": 1, "max": 4}})

    assert cfp.tag_limits == (1, 4)


def test_cfp_tag_limits_falls_back_to_default_fields():
    cfp = CfP(fields={})
    expected = default_fields()["tags"]

    assert cfp.tag_limits == (expected.get("min"), expected.get("max"))
