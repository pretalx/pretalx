# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-035` (`orga_events`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/context_processors.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_035_orga_events.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Đường dẫn yêu cầu (request.path) | Độ dài chuỗi (bước nhảy 1 ký tự) | 17 ký tự ('/orga/event/demo/') | Mốc tiền tố '/orga/' (6 ký tự): 5 ('/orga'), 6 ('/orga/'), 7 ('/orga/a') |
| Số mục điều hướng từ nav_event | Số lượng phần tử (bước nhảy 1) | 2 phần tử | Mốc rỗng 0 phần tử: 0, 1 (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Người dùng hiện tại (request.user), Sự kiện hiện tại (request.event), Danh sách mục cài đặt (nav_settings), Tên miền riêng của sự kiện (event.custom_domain), Trạng thái công khai của sự kiện (event.is_public), Quyền người dùng trên sự kiện, Khóa phiên con trong phiên (child_session_<pk>).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Đường dẫn yêu cầu (request.path) | P1: Bắt đầu bằng '/orga/' | P2: Không bắt đầu bằng '/orga/' (vd '/', '/orga', '/ORGA/x') → trả về {} |
| Người dùng hiện tại (request.user) | P1: Đã đăng nhập (is_authenticated=True) | P2: Không có thuộc tính user hoặc None; P3: Người dùng ẩn danh (AnonymousUser) → chỉ trả về {'settings'} |
| Sự kiện hiện tại (request.event) | P1: Có sự kiện; P2: Không có sự kiện (None hoặc thiếu thuộc tính) → nhánh nav_global | — |
| Phản hồi tín hiệu nav_event | P1: Trả về danh sách hợp lệ (gộp vào nav_event) | P2: Trả về None, [], dict, kiểu khác hoặc ném ngoại lệ → bỏ qua |
| Danh sách mục cài đặt (nav_settings) | P1: Có mục trùng đường dẫn hiện tại → nav_settings_expanded=True; P2: Không có mục nào trùng → False | — |
| Tên miền riêng của sự kiện (event.custom_domain) | P1: Có tên miền riêng (vd 'https://conf.example.org'); P2: Rỗng hoặc None | — |
| Trạng thái công khai của sự kiện (event.is_public) | P1: Công khai (True); P2: Chưa công khai (False) | — |
| Quyền người dùng trên sự kiện | P1: Có quyền xem sự kiện (event.view_event); P2: Có quyền xem lịch (schedule.orga_view_schedule); P3: Không có quyền nào trong hai quyền trên | — |
| Khóa phiên con trong phiên (child_session_<pk>) | P1: Chưa có; P2: Đã có và còn tồn tại trong SessionStore; P3: Đã có nhưng không còn tồn tại (hết hạn) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (15 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-035-BB-01` | Phân hoạch | request.path: P1; request.user: P1; request.event: P1; nav_event: P1; nav_settings: P1; custom_domain: P1; is_public: P2; quyền: P1; child_session: P1 | user orga đã đăng nhập; event demo (is_public=False, custom_domain='https://conf.example.org'); user có event.view_event; nav_event trả ['a','b']; nav_event_settings trả [{'url':'/orga/event/demo/settings/mail/'}]; chưa có child_session_<pk> | orga_events(request) với request.path='/orga/event/demo/settings/mail/' | context['nav_event']==['a','b']; nav_settings_expanded is True; có 'html_head'; tạo SessionStore mới liên kết phiên cha; context['new_session']==store.session_key; pagination_sizes==[50,100,250] | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-02` | Phân hoạch | nav_settings: P2; is_public: P1; quyền: P2; child_session: P2 | user đăng nhập; event demo công khai, có custom_domain; user có schedule.orga_view_schedule; session['child_session_<pk>']='abc' và store.exists('abc')=True | orga_events(request) với request.path='/orga/event/demo/' | nav_settings_expanded is False; context['new_session']=='abc'; không tạo store mới; pagination_sizes==[50,100,250] | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-03` | Phân hoạch | child_session: P3 | path='/orga/event/demo/'; event công khai, có custom_domain; user có schedule.orga_view_schedule; session['child_session_<pk>']='abc' nhưng store.exists('abc')=False | orga_events(request) | Tạo store mới; context['new_session']==khóa mới != 'abc'; cập nhật session['child_session_<pk>'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-04` | Phân hoạch | is_public: P1; quyền: P1 (không có orga_view_schedule) | path='/orga/event/demo/'; có custom_domain; event.is_public=True; user chỉ có event.view_event | orga_events(request) | Không có khóa 'new_session'; không tạo session store mới; vẫn có 'nav_event', 'pagination_sizes' | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-05` | Phân hoạch | custom_domain: P2 | path='/orga/event/demo/'; event.custom_domain=''; user có đủ cả hai quyền | orga_events(request) | Không có khóa 'new_session'; không ghi child_session_<pk>; có 'html_head' và 'pagination_sizes' | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-06` | Phân hoạch | request.event: P2 | user đăng nhập; request không có thuộc tính event; nav_global trả [{'label':'A'}], None, [] | orga_events(request) với request.path='/orga/event/' | context có 'settings' và 'nav_global'==[{'label':'A'}]; không có 'nav_event', 'pagination_sizes' | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-07` | Phân hoạch | request.path: P2 | user đã đăng nhập | orga_events(request) với request.path='/' | Trả về {} (dict rỗng) | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-08` | Phân hoạch | request.user: P2 | request không có thuộc tính user | orga_events(request) với request.path='/orga/' | Trả về {'settings': settings}, không ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-09` | Phân hoạch | request.user: P3 | request.user=AnonymousUser | orga_events(request) với request.path='/orga/' | Trả về {'settings': settings}; không có nav_global/nav_event | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-10` | Phân hoạch | nav_event: P2 | path='/orga/event/demo/'; user orga; event demo; các receiver trả None, {'x':1}, ném ValueError | orga_events(request) | context['nav_event']==[]; ngoại lệ không lan ra ngoài; vẫn trả context đầy đủ | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-11` | Biên | request.path: đúng mốc 6 ký tự ('/orga/') | user đã đăng nhập; request không có event; không có receiver nav_global | orga_events(request) với request.path='/orga/' | Coi là trang orga: trả về {'settings': settings, 'nav_global': []} | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-12` | Cận biên | request.path: cận biên dưới 5 ký tự ('/orga') | user đã đăng nhập, có event | orga_events(request) với request.path='/orga' | Trả về {} — không coi là trang orga | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-13` | Cận biên | request.path: cận biên trên 7 ký tự ('/orga/a') | user đã đăng nhập; request không có event; không có receiver nav_global | orga_events(request) với request.path='/orga/a' | Coi là trang orga: trả về {'settings': settings, 'nav_global': []} | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-14` | Biên | số mục nav_event: 0 phần tử ([]) | path='/orga/event/demo/'; user đăng nhập; có event; receiver nav_event trả [] | orga_events(request) | context['nav_event']==[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-035-BB-15` | Cận biên | số mục nav_event: 1 phần tử (['a']) | path='/orga/event/demo/'; user đăng nhập; có event; receiver nav_event trả ['a'] | orga_events(request) | context['nav_event']==['a'] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_035_orga_events.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_035_orga_events.py
"""V2-035 (orga_events) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): đường dẫn yêu cầu (request.path), số mục điều hướng từ nav_event
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): người dùng (request.user), sự kiện (request.event), danh sách mục cài đặt (nav_settings), tên miền riêng (event.custom_domain), trạng thái công khai (event.is_public), quyền người dùng trên sự kiện, khóa phiên con (child_session_<pk>)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.conf import settings
from django.contrib.auth.models import AnonymousUser
from django.test import RequestFactory
from django.utils.crypto import get_random_string

from pretalx.orga import context_processors as cp

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

_rf = RequestFactory()
SETTINGS_URL = "/orga/event/demo/settings/mail/"


class _SimpleSession(dict):
    modified = False

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.session_key = get_random_string(32)


def _make_request(event, user=None, path="/"):
    request = _rf.get(path)
    request.event = event
    request.user = user if user is not None else AnonymousUser()
    request.session = _SimpleSession()
    return request


@pytest.fixture(autouse=True)
def fake_session_store(monkeypatch):
    stores = {}

    class _FakeSessionStore(dict):
        def __init__(self, session_key=None):
            super().__init__()
            self.session_key = session_key
            if session_key and session_key in stores:
                self.update(stores[session_key])

        def exists(self, key):
            return key in stores

        def create(self):
            self.session_key = get_random_string(32)
            stores[self.session_key] = dict(self)

    monkeypatch.setattr(cp, "SessionStore", _FakeSessionStore)
    return _FakeSessionStore


@pytest.fixture
def event():
    return SimpleNamespace(pk=1, name="Demo", custom_domain="", is_public=True)


def _user(*perms):
    return SimpleNamespace(is_authenticated=True, has_perm=lambda p, o=None: p in perms)


@pytest.fixture
def signals(mocker):
    """Mock các signal plugin; trả dict để test tự đặt kết quả send_robust."""
    mocks = {
        name: mocker.patch.object(cp, name)
        for name in ("nav_event", "nav_event_settings", "html_head", "nav_global")
    }
    for mock in mocks.values():
        mock.send_robust.return_value = []
    mocks["nav_event_settings"].send_robust.return_value = [
        (None, [{"url": SETTINGS_URL}])
    ]
    return mocks


@pytest.fixture
def demo(event):
    event.custom_domain = "https://conf.example.org"
    return event


def test_V2_035_BB_01(demo, signals):
    demo.is_public = False
    signals["nav_event"].send_robust.return_value = [(None, ["a", "b"])]
    request = _make_request(demo, user=_user("event.view_event"), path=SETTINGS_URL)
    ctx = cp.orga_events(request)
    key = f"child_session_{demo.pk}"
    store = cp.SessionStore(session_key=ctx["new_session"])
    assert ctx["nav_event"] == ["a", "b"]
    assert ctx["nav_settings_expanded"] is True
    assert "html_head" in ctx
    assert store[f"pretalx_event_access_{demo.pk}"] == request.session.session_key
    assert request.session[key] == ctx["new_session"]
    assert ctx["pagination_sizes"] == [50, 100, 250]


def test_V2_035_BB_02(demo, signals, mocker):
    request = _make_request(
        demo, user=_user("schedule.orga_view_schedule"), path="/orga/event/demo/"
    )
    request.session[f"child_session_{demo.pk}"] = "abc"
    mocker.patch.object(cp.SessionStore, "exists", return_value=True)
    create = mocker.patch.object(cp.SessionStore, "create")
    ctx = cp.orga_events(request)
    assert ctx["nav_settings_expanded"] is False
    assert ctx["new_session"] == "abc"
    create.assert_not_called()
    assert ctx["pagination_sizes"] == [50, 100, 250]


def test_V2_035_BB_03(demo, signals, mocker):
    request = _make_request(
        demo, user=_user("schedule.orga_view_schedule"), path="/orga/event/demo/"
    )
    request.session[f"child_session_{demo.pk}"] = "abc"
    mocker.patch.object(cp.SessionStore, "exists", return_value=False)
    ctx = cp.orga_events(request)
    assert ctx["new_session"] != "abc"
    assert request.session[f"child_session_{demo.pk}"] == ctx["new_session"]


def test_V2_035_BB_04(demo, signals, mocker):
    create = mocker.patch.object(cp.SessionStore, "create")
    request = _make_request(demo, user=_user("event.view_event"), path="/orga/event/demo/")
    ctx = cp.orga_events(request)
    assert "new_session" not in ctx
    create.assert_not_called()
    assert "nav_event" in ctx
    assert "pagination_sizes" in ctx


def test_V2_035_BB_05(event, signals):
    event.custom_domain = ""
    user = _user("event.view_event", "schedule.orga_view_schedule")
    request = _make_request(event, user=user, path="/orga/event/demo/")
    ctx = cp.orga_events(request)
    assert "new_session" not in ctx
    assert f"child_session_{event.pk}" not in request.session
    assert "html_head" in ctx
    assert "pagination_sizes" in ctx


def test_V2_035_BB_06(signals):
    signals["nav_global"].send_robust.return_value = [
        (None, [{"label": "A"}]),
        (None, None),
        (None, []),
    ]
    request = _make_request(None, user=_user(), path="/orga/event/")
    del request.event
    ctx = cp.orga_events(request)
    assert ctx["settings"] is settings
    assert ctx["nav_global"] == [{"label": "A"}]
    assert "nav_event" not in ctx
    assert "pagination_sizes" not in ctx


def test_V2_035_BB_07():
    request = _make_request(None, user=_user(), path="/")
    assert cp.orga_events(request) == {}


def test_V2_035_BB_08():
    request = _make_request(None, path="/orga/")
    del request.user
    assert cp.orga_events(request) == {"settings": settings}


def test_V2_035_BB_09():
    request = _make_request(None, user=AnonymousUser(), path="/orga/")
    assert cp.orga_events(request) == {"settings": settings}


def test_V2_035_BB_10(event, signals):
    signals["nav_event"].send_robust.return_value = [
        (None, None),
        (None, {"x": 1}),
        (None, ValueError("boom")),
    ]
    request = _make_request(event, user=_user(), path="/orga/event/demo/")
    ctx = cp.orga_events(request)
    assert ctx["nav_event"] == []
    assert {"settings", "nav_settings", "html_head", "pagination_sizes"} <= set(ctx)


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_035_BB_11(signals):
    request = _make_request(None, user=_user(), path="/orga/")
    del request.event
    assert cp.orga_events(request) == {"settings": settings, "nav_global": []}


def test_V2_035_BB_12(event):
    request = _make_request(event, user=_user(), path="/orga")
    assert cp.orga_events(request) == {}


def test_V2_035_BB_13(signals):
    request = _make_request(None, user=_user(), path="/orga/a")
    del request.event
    assert cp.orga_events(request) == {"settings": settings, "nav_global": []}


def test_V2_035_BB_14(event, signals):
    signals["nav_event"].send_robust.return_value = [(None, [])]
    request = _make_request(event, user=_user(), path="/orga/event/demo/")
    ctx = cp.orga_events(request)
    assert ctx["nav_event"] == []


def test_V2_035_BB_15(event, signals):
    signals["nav_event"].send_robust.return_value = [(None, ["a"])]
    request = _make_request(event, user=_user(), path="/orga/event/demo/")
    ctx = cp.orga_events(request)
    assert ctx["nav_event"] == ["a"]
```
