# V2-342 · `TeamView.invite_form` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 102–108)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_342_TeamView_invite_form.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.action` | P1: ∈ `("update", "detail")` → tạo form; P2: ∉ `("update", "detail")` (vd `"create"`, `"list"`) → trả về `None` | Không có | không có biên số – chỉ phân hoạch |
| `self.object` | P1: đối tượng tồn tại (truthy); P2: `None` (falsy) → trả về `None` | Không có | không có biên số – chỉ phân hoạch |
| `self.request.method` | P1: `"POST"`; P2: khác `"POST"` (vd `"GET"`) | Không có | không có biên số – chỉ phân hoạch |
| `self.request.POST.get("form")` | P1: `"invite"`; P2: khác `"invite"` hoặc không có | Không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-342-BB-01 | `action`: P2; `object`: P1 | `self.object` là đối tượng Team giả | `action="create"`, `GET` | Trả về `None`, không khởi tạo `TeamInviteForm` | Đúng như kết quả mong đợi | Pass |
| V2-342-BB-02 | `action`: P1 (`"update"`); `object`: P2 (`None`) | `self.object = None` | `action="update"`, `GET` | Trả về `None`, không khởi tạo `TeamInviteForm` | Đúng như kết quả mong đợi | Pass |
| V2-342-BB-03 | `action`: P1 (`"update"`); `object`: P1; `method`: P1 (`"POST"`); `POST["form"]`: P1 (`"invite"`) | `self.object` tồn tại | `action="update"`, `POST={"form": "invite", "invite-email": "a@b.com"}` | Trả về `TeamInviteForm(self.request.POST, prefix="invite")` | Đúng như kết quả mong đợi | Pass |
| V2-342-BB-04 | `action`: P1 (`"detail"`); `object`: P1; `method`: P2 (`"GET"`) | `self.object` tồn tại | `action="detail"`, `GET` | Trả về `TeamInviteForm(None, prefix="invite")` | Đúng như kết quả mong đợi | Pass |
| V2-342-BB-05 | `action`: P1 (`"update"`); `object`: P1; `method`: P1 (`"POST"`); `POST["form"]`: P2 (`"team"`) | `self.object` tồn tại | `action="update"`, `POST={"form": "team"}` | Trả về `TeamInviteForm(None, prefix="invite")` | Đúng như kết quả mong đợi | Pass |
