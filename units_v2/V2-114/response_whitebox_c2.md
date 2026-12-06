# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-114` (`custom_domain_points_to_site`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/event/validators/event.py` (dòng 114–146)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_114_custom_domain_points_to_site.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 16`, `V(G) = 6`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-114-WB-01 | `START → 1 → 2 → EXIT ; START → 1 → 3 → 4 → EXIT` | L121→L122 (Đúng); L121→L123 (Sai); L124→L125 (Đúng) |
| P2 | V2-114-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L121→L123 (Sai); L124→L126 (Sai); L126→L127 (Đúng) |
| P3 | V2-114-WB-03 | `START → 1 → 3 → 5 → 8 → 10 → EXIT` | L121→L123 (Sai); L124→L126 (Sai); L126→L134 (Sai) |
| P4 | V2-114-WB-04 | `START → 1 → 3 → 5 → 8 → 10 → EXIT` | L121→L123 (Sai); L124→L126 (Sai); L126→L134 (Sai) |
| P5 | V2-114-WB-05 | `START → 1 → 3 → 5 → 8 → 10 → EXIT` | L121→L123 (Sai); L124→L126 (Sai); L126→L134 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-114-WB-01 | P1 | `test_custom_domain_points_to_site_short_circuits` | settings.SITE_HOST = '' | assert event_validators.custom_domain_points_to_site('') is True; assert event_validators.custom_domain_points_to_site(None) is True; assert event_validators.custom_domain_points_to_site('https://custom.example.com') is… | L121→L122 (Đúng); L121→L123 (Sai); L124→L125 (Đúng) | Pass |
| V2-114-WB-02 | P2 | `test_custom_domain_points_to_site_handles_unresolvable_custom_host` | settings.SITE_HOST = 'pretalx.example.com' | assert event_validators.custom_domain_points_to_site('https://custom.example.com:8443') is True | L121→L123 (Sai); L124→L126 (Sai); L126→L127 (Đúng) | Pass |
| V2-114-WB-03 | P3 | `test_custom_domain_points_to_site_compares_canonical_and_ips[custom_resolution0-site_resolution0-True]` | Tham số (custom_resolution, site_resolution, expected) = (('site.example.com', {'1.1.1.1'}), ('site.example.com', {'2.2.2.2'}), True); settings.SITE_HOST = 'pretalx.example.com' | assert event_validators.custom_domain_points_to_site('https://custom.example.com', custom_resolution=custom_r… | L121→L123 (Sai); L124→L126 (Sai); L126→L134 (Sai) | Pass |
| V2-114-WB-04 | P4 | `test_custom_domain_points_to_site_compares_canonical_and_ips[custom_resolution1-site_resolution1-True]` | Tham số (custom_resolution, site_resolution, expected) = (('a.example.com', {'1.1.1.1', '2.2.2.2'}), ('b.example.com', {'2.2.2.2'}), True); settings.SITE_HOST = 'pretalx.example.com' | assert event_validators.custom_domain_points_to_site('https://custom.example.com', custom_resolution=custom_r… | L121→L123 (Sai); L124→L126 (Sai); L126→L134 (Sai) | Pass |
| V2-114-WB-05 | P5 | `test_custom_domain_points_to_site_compares_canonical_and_ips[custom_resolution2-site_resolution2-False]` | Tham số (custom_resolution, site_resolution, expected) = (('a.example.com', {'1.1.1.1'}), ('b.example.com', {'2.2.2.2'}), False); settings.SITE_HOST = 'pretalx.example.com' | assert event_validators.custom_domain_points_to_site('https://custom.example.com', custom_resolution=custom_r… | L121→L123 (Sai); L124→L126 (Sai); L126→L134 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_114_custom_domain_points_to_site.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_114_custom_domain_points_to_site.py
# U165 (custom_domain_points_to_site) — Bộ test Hộp trắng (C2)
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.validators import event as event_validators


pytestmark = pytest.mark.unit


def test_custom_domain_points_to_site_short_circuits(settings):
    assert event_validators.custom_domain_points_to_site("") is True
    assert event_validators.custom_domain_points_to_site(None) is True

    settings.SITE_HOST = ""
    assert (
        event_validators.custom_domain_points_to_site("https://custom.example.com")
        is True
    )


def test_custom_domain_points_to_site_handles_unresolvable_custom_host(
    settings, monkeypatch
):
    settings.SITE_HOST = "pretalx.example.com"

    def fake_resolve(host):
        raise OSError("dns failure")

    monkeypatch.setattr(event_validators, "_resolve_host", fake_resolve)

    assert (
        event_validators.custom_domain_points_to_site("https://custom.example.com:8443")
        is True
    )


@pytest.mark.parametrize(
    ("custom_resolution", "site_resolution", "expected"),
    (
        (("site.example.com", {"1.1.1.1"}), ("site.example.com", {"2.2.2.2"}), True),
        (("a.example.com", {"1.1.1.1", "2.2.2.2"}), ("b.example.com", {"2.2.2.2"}), True),
        (("a.example.com", {"1.1.1.1"}), ("b.example.com", {"2.2.2.2"}), False),
    ),
)
def test_custom_domain_points_to_site_compares_canonical_and_ips(
    settings, monkeypatch, custom_resolution, site_resolution, expected
):
    settings.SITE_HOST = "pretalx.example.com"
    monkeypatch.setattr(event_validators, "_resolve_host", lambda host: site_resolution)

    assert (
        event_validators.custom_domain_points_to_site(
            "https://custom.example.com", custom_resolution=custom_resolution
        )
        is expected
    )
```
