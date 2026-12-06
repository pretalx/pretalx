# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-024` (`CfPEditorField.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_024_CfPEditorField_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.POST (hợp lệ của CfPFieldConfigForm) | P1: form hợp lệ (is_valid() == True) | P2: form không hợp lệ (is_valid() == False) → render lại modal lỗi |
| Self.field_key so với request.event.cfp.fields | P1: đã tồn tại trong cfp.fields; P2: chưa tồn tại trong cfp.fields (lấy mặc định từ default_fields()) | — |
| Tập trường tùy chọn trong form.fields | P1: không có trường giới hạn nào; P2: có các trường độ dài (min_length, max_length); P3: có max; P4: có các trường số (min_number, max_number) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-024-BB-01` | Phân hoạch | request.POST: P2 | cfp.fields = {} | Form không hợp lệ (is_valid=False) | Render orga/cfp/editor.html#field-modal, không gọi cfp.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-024-BB-02` | Phân hoạch | request.POST: P1; field_key: P1; form.fields: P1 | cfp.fields = {'title': {'visibility': 'optional'}} | Form hợp lệ chỉ có visibility='required', không có trường giới hạn | Cập nhật visibility, gọi cfp.save() & flow.update_field_config(...), render #step-content-inner với HX-Trigger='closeModal' | Đúng như kết quả mong đợi | **Pass** |
| `V2-024-BB-03` | Phân hoạch | request.POST: P1; field_key: P2; form.fields: P2 | cfp.fields = {}, default_fields() có 'abstract' | Form hợp lệ có min_length=10, max_length=500 | Khởi tạo từ default_fields(), lưu min_length=10, max_length=500, trả response HX-Trigger='closeModal' | Đúng như kết quả mong đợi | **Pass** |
| `V2-024-BB-04` | Phân hoạch | request.POST: P1; field_key: P1; form.fields: P3 | cfp.fields = {'tags': {}} | Form hợp lệ có max=5 | Lưu cfp.fields['tags']['max'] = 5, gọi cfp.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-024-BB-05` | Phân hoạch | request.POST: P1; field_key: P1; form.fields: P4 | cfp.fields = {'duration': {}} | Form hợp lệ có min_number=15, max_number=60 | Lưu cfp.fields['duration']['min'] = 15, cfp.fields['duration']['max'] = 60, gọi cfp.save() | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_024_CfPEditorField_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_024_CfPEditorField_post.py
"""V2-024 (CfPEditorField.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): request.POST (hợp lệ của CfPFieldConfigForm), self.field_key so với request.event.cfp.fields, Tập trường tùy chọn trong form.fields
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.db import transaction

from django.http import HttpResponse

from pretalx.orga.views import cfp as cfp_views

from pretalx.orga.views.cfp import CfPEditorField

pytestmark = pytest.mark.unit

class _FakeForm:
    def __init__(self, valid=True, fields=None, cleaned_data=None):
        self._valid = valid
        self.fields = fields if fields is not None else {}
        self.cleaned_data = cleaned_data if cleaned_data is not None else {}

    def is_valid(self):
        return self._valid

class _FakeCfP:
    def __init__(self, fields=None):
        self.fields = dict(fields) if fields is not None else {}
        self.saved = False

    def save(self):
        self.saved = True

def _make_view(field_key="title", step_id="info", field_label="Title"):
    flow_calls = []
    flow = SimpleNamespace(
        update_field_config=lambda sid, fkey, label, help_text: flow_calls.append(
            (sid, fkey, label, help_text)
        )
    )
    view = SimpleNamespace(
        field_key=field_key,
        step_id=step_id,
        field_label=field_label,
        flow=flow,
        flow_calls=flow_calls,
        get_step_context=lambda sid: {"step_id": sid, "ok": True},
    )
    return view

@pytest.fixture(autouse=True)
def _stub_atomic_and_render(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    monkeypatch.setattr(cfp_views, "serialize_i18n", lambda v: f"i18n:{v}")

    def _fake_render(request, template, ctx):
        resp = HttpResponse(template)
        resp.rendered_template = template
        resp.rendered_ctx = ctx
        return resp

    monkeypatch.setattr(cfp_views, "render", _fake_render)

def test_V2_024_BB_01_invalid_form_renders_modal(monkeypatch):
    fake_form = _FakeForm(valid=False)
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: fake_form)
    cfp = _FakeCfP({})
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp))
    view = _make_view(field_key="title")

    resp = CfPEditorField.post(view, req)
    assert resp.rendered_template == "orga/cfp/editor.html#field-modal"
    assert resp.rendered_ctx["form"] is fake_form
    assert not cfp.saved

def test_V2_024_BB_02_valid_existing_field_no_limits(monkeypatch):
    fake_form = _FakeForm(
        valid=True,
        fields={"visibility": True},
        cleaned_data={"visibility": "required", "label": "T", "help_text": "H"},
    )
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: fake_form)
    cfp = _FakeCfP({"title": {"visibility": "optional"}})
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp))
    view = _make_view(field_key="title")

    resp = CfPEditorField.post(view, req)
    assert cfp.fields["title"]["visibility"] == "required"
    assert cfp.saved is True
    assert view.flow_calls == [("info", "title", "i18n:T", "i18n:H")]
    assert resp.rendered_template == "orga/cfp/editor.html#step-content-inner"
    assert resp["HX-Trigger"] == "closeModal"

def test_V2_024_BB_03_valid_new_field_with_lengths(monkeypatch):
    fake_form = _FakeForm(
        valid=True,
        fields={"visibility": True, "min_length": True, "max_length": True},
        cleaned_data={"visibility": "optional", "min_length": 10, "max_length": 500},
    )
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: fake_form)
    monkeypatch.setattr(cfp_views, "default_fields", lambda: {"abstract": {"default": True}})
    cfp = _FakeCfP({})
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp))
    view = _make_view(field_key="abstract")

    resp = CfPEditorField.post(view, req)
    assert cfp.fields["abstract"]["default"] is True
    assert cfp.fields["abstract"]["min_length"] == 10
    assert cfp.fields["abstract"]["max_length"] == 500
    assert cfp.saved is True
    assert resp["HX-Trigger"] == "closeModal"

def test_V2_024_BB_04_valid_with_max(monkeypatch):
    fake_form = _FakeForm(
        valid=True,
        fields={"visibility": True, "max": True},
        cleaned_data={"visibility": "optional", "max": 5},
    )
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: fake_form)
    cfp = _FakeCfP({"tags": {}})
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp))
    view = _make_view(field_key="tags")

    CfPEditorField.post(view, req)
    assert cfp.fields["tags"]["max"] == 5
    assert cfp.saved is True

def test_V2_024_BB_05_valid_with_min_max_number(monkeypatch):
    fake_form = _FakeForm(
        valid=True,
        fields={"visibility": True, "min_number": True, "max_number": True},
        cleaned_data={"visibility": "required", "min_number": 15, "max_number": 60},
    )
    monkeypatch.setattr(cfp_views, "CfPFieldConfigForm", lambda *a, **kw: fake_form)
    cfp = _FakeCfP({"duration": {}})
    req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp))
    view = _make_view(field_key="duration")

    CfPEditorField.post(view, req)
    assert cfp.fields["duration"]["min"] == 15
    assert cfp.fields["duration"]["max"] == 60
    assert cfp.saved is True
```
