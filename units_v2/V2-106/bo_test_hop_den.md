# Kiểm thử Hộp đen hợp nhất — V2-106 (`get_all_plugins`)

- **File nguồn:** `src/pretalx/common/plugins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_106_get_all_plugins.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách ứng dụng đã cài (`apps.get_app_configs()`) | Số lượng phần tử (bước nhảy 1) | 3 ứng dụng | `0` (biên rỗng, không thể < 0), `1` (cận biên `0+1`), `2` (cận biên `0+2`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sự kiện lọc (`event`), Danh sách plugin nổi bật (`settings.HIGHLIGHTED_PLUGINS`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Sự kiện lọc (`event`) | P1: None; P2: đối tượng event (truthy) | — |
| Danh sách ứng dụng đã cài (`apps.get_app_configs()`) | P1: rỗng []; P2: app không có PretalxPluginMeta; P3: app có PretalxPluginMeta không có is_available; P4: app có is_available(event)=True; P5: app có is_available(event)=False | — |
| Danh sách plugin nổi bật (`settings.HIGHLIGHTED_PLUGINS`) | P1: không chứa app.name; P2: chứa app.name | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-106-BB-01` | Phân hoạch | apps: P1 ([]); event: P1 (None) | HIGHLIGHTED_PLUGINS=[] | get_all_plugins() | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BB-02` | Phân hoạch | apps: P2 (không có PretalxPluginMeta) | 1 app thường không có PretalxPluginMeta | get_all_plugins() | Trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BB-03` | Phân hoạch | apps: P3 (có PretalxPluginMeta); HIGHLIGHTED_PLUGINS: P1 & P2; event: P1 | 2 plugin: 'Zeta' (highlighted) và 'Alpha' (không highlighted) | get_all_plugins(event=None) | Trả về [Zeta, Alpha] (highlighted đứng trước); gán đúng module, app, highlighted | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BB-04` | Phân hoạch | event: P2; apps: P4 (is_available=True) & P5 (is_available=False) | 2 plugin có is_available: p_ok trả về True, p_no trả về False | get_all_plugins(event=ev) | Chỉ trả về [p_ok.PretalxPluginMeta], lọc bỏ p_no | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BB-05` | Phân hoạch | event: P1 (None); apps: P5 (is_available trả về False) | Plugin có is_available=lambda e: False nhưng gọi event=None | get_all_plugins(event=None) | Không gọi is_available; vẫn trả về [meta] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BVA-01` | Biên | len(app_configs) = 0 | apps.get_app_configs() trả về [] | get_all_plugins() | Vòng lặp 0 lần; trả về [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BVA-02` | Cận biên | len(app_configs) = 1 | 1 plugin 'pretalx Alpha' | get_all_plugins() | Vòng lặp 1 lần; trả về [Alpha] | Đúng như kết quả mong đợi | **Pass** |
| `V2-106-BVA-03` | Cận biên | len(app_configs) = 2 | 2 plugin 'Beta' và 'pretalx Alpha' (cùng không highlighted) | get_all_plugins() | Vòng lặp 2 lần; sắp xếp trả về [pretalx Alpha, Beta] | Đúng như kết quả mong đợi | **Pass** |
