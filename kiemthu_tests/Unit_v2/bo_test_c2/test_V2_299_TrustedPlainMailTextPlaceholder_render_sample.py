"""V2-299 · TrustedPlainMailTextPlaceholder.render_sample — Bộ test Hộp trắng C2 (100% nhánh)."""

from types import SimpleNamespace

from pretalx.mail.domain.placeholders import TrustedPlainMailTextPlaceholder


def test_V2_299_C2_branch_L169_true_callable():
    """Nhánh C2 #1: L169→L170 (Đúng: callable(self._sample) -> gọi self._sample(event))."""
    obj = SimpleNamespace(_sample=lambda ev: f"slug={ev.slug}")
    assert (
        TrustedPlainMailTextPlaceholder.render_sample(obj, SimpleNamespace(slug="demo"))
        == "slug=demo"
    )


def test_V2_299_C2_branch_L169_false_not_callable():
    """Nhánh C2 #2: L169→L171 (Sai: not callable(self._sample) -> trả về self._sample)."""
    obj = SimpleNamespace(_sample="Plain text")
    assert TrustedPlainMailTextPlaceholder.render_sample(obj, None) == "Plain text"
