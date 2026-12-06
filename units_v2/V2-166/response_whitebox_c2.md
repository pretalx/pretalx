# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-166` (`redirect_view`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/views/redirect.py` (dòng 31–51)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_166_redirect_view.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-166-WB-01 | `START → 1 → 2 → EXIT` | — |
| P2 | V2-166-WB-02 | `START → 1 → 3 → 4 → EXIT` | L40→L41 (Đúng) |
| P3 | V2-166-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L40→L43 (Sai); L43→L44 (Đúng) |
| P4 | V2-166-WB-04 | `START → 1 → 3 → 5 → 7 → EXIT` | L40→L43 (Sai); L43→L51 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-166-WB-01 | P1 | `test_c2_except_bad_signature` | resp = redirect_view(_req('invalid-sig')) | assert isinstance(resp, HttpResponseBadRequest) | — | Pass |
| V2-166-WB-02 | P2 | `test_c2_branch_disallowed_scheme` | resp = redirect_view(_req(_sign('data:text/html,hello'))) | assert isinstance(resp, HttpResponseBadRequest) | L40→L41 (Đúng) | Pass |
| V2-166-WB-03 | P3 | `test_c2_branch_allowed_scheme_not_samesite` | rendered = {}; resp = redirect_view(_req(_sign('ftp://files.example.com/a'))) | assert resp.status_code == 200; assert rendered['template'] == 'common/redirect.html'; assert rendered['context']['hostname'] == 'files.example.com' | L40→L43 (Sai); L43→L44 (Đúng) | Pass |
| V2-166-WB-04 | P4 | `test_c2_branch_allowed_scheme_samesite` | resp = redirect_view(_req(_sign('https://pretalx.com/'))) | assert isinstance(resp, HttpResponseRedirect); assert resp['Location'] == 'https://pretalx.com/' | L40→L43 (Sai); L43→L51 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_166_redirect_view.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_166_redirect_view.py
# V2-166 (redirect_view) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core import signing
from django.http import HttpResponse, HttpResponseBadRequest, HttpResponseRedirect
from pretalx.common.views import redirect as redirect_mod
from pretalx.common.views.redirect import redirect_view

pytestmark = pytest.mark.unit


def _sign(url):
    return signing.Signer(salt="safe-redirect").sign(url)


def _req(url_param=None):
    get_dict = {} if url_param is None else {"url": url_param}
    return SimpleNamespace(GET=get_dict)


def test_c2_except_bad_signature():
    # Phủ nhánh ngoại lệ L35-36: signing.BadSignature
    resp = redirect_view(_req("invalid-sig"))
    assert isinstance(resp, HttpResponseBadRequest)


def test_c2_branch_disallowed_scheme():
    # Phủ nhánh 1: L40->L41 (scheme có giá trị và không nằm trong whitelist)
    resp = redirect_view(_req(_sign("data:text/html,hello")))
    assert isinstance(resp, HttpResponseBadRequest)


def test_c2_branch_allowed_scheme_not_samesite(monkeypatch):
    # Phủ nhánh 2: L40->L43 (Sai) và nhánh 3: L43->L44 (not _is_samesite_referer Đúng)
    monkeypatch.setattr(redirect_mod, "_is_samesite_referer", lambda r: False)
    rendered = {}

    def fake_render(request, template, context):
        rendered["template"] = template
        rendered["context"] = context
        return HttpResponse("confirm")

    monkeypatch.setattr(redirect_mod, "render", fake_render)
    resp = redirect_view(_req(_sign("ftp://files.example.com/a")))
    assert resp.status_code == 200
    assert rendered["template"] == "common/redirect.html"
    assert rendered["context"]["hostname"] == "files.example.com"


def test_c2_branch_allowed_scheme_samesite(monkeypatch):
    # Phủ nhánh 2: L40->L43 (Sai) và nhánh 4: L43->L51 (not _is_samesite_referer Sai)
    monkeypatch.setattr(redirect_mod, "_is_samesite_referer", lambda r: True)
    resp = redirect_view(_req(_sign("https://pretalx.com/")))
    assert isinstance(resp, HttpResponseRedirect)
    assert resp["Location"] == "https://pretalx.com/"
```
