# U128 · `CfPFlow.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/flow.py` (dòng 45–65)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U128_CfPFlow___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| cfp.settings['flow'] | P1: dict cấu hình; P2: chuỗi JSON; P3: None/rỗng → config {} | - | không có biên số – chỉ phân hoạch |
| plugin response cfp_steps | P1: không plugin; P2: plugin trả list step class | P3: plugin ném Exception (bỏ qua + log warning) | không có biên số – chỉ phân hoạch |
| số step sau khi sắp xếp | P1: >=1 | - | không có biên số – chỉ phân hoạch |
| step.identifier trùng | P1: duy nhất | P2: trùng | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U128-BB-01 | cfp.settings['flow']: P3; plugin response cfp_steps: P1; số step sau khi sắp xếp: P1; step.identifier trùng: P1 | event mới, cfp.settings['flow'] None, không plugin | CfPFlow(event) | config=={}; steps_dict chứa các step mặc định theo priority (info, questions, user, profile...); step[0]._previous None, step[i]._next == step[i+1] | Đúng như kết quả mong đợi | Pass |
| U128-BB-02 | cfp.settings['flow']: P1; plugin response cfp_steps: P2; số step sau khi sắp xếp: P1; step.identifier trùng: P1 | settings['flow']={'steps':{'info':{'title':'X'}}}; plugin đăng ký cfp_steps trả [MyStep] priority=25, identifier 'mystep' | CfPFlow(event) | self.config['steps']['info'] có title 'X'; MyStep nằm giữa các step theo priority; liên kết _previous/_next đúng | Đúng như kết quả mong đợi | Pass |
| U128-BB-03 | cfp.settings['flow']: P2; plugin response cfp_steps: P1; số step sau khi sắp xếp: P1; step.identifier trùng: P1 | settings['flow']='{"steps": {"info": {"title": "X"}}}' (chuỗi JSON) | CfPFlow(event) | Chuỗi được json.loads; self.config['steps']['info'] có title 'X' (giống trường hợp dict) | Đúng như kết quả mong đợi | Pass |
| U128-BB-04 | cfp.settings['flow']: P3; plugin response cfp_steps: P3 | receiver cfp_steps ném RuntimeError('boom') | CfPFlow(event) | Không ném lỗi; LOGGER.warning('boom'); steps chỉ gồm step mặc định | Đúng như kết quả mong đợi | Pass |
| U128-BB-05 | cfp.settings['flow']: P3; plugin response cfp_steps: P2; step.identifier trùng: P2 | plugin thêm step identifier='info' | CfPFlow(event) | Mong đợi từ chối/tránh trùng [NGHI LỖI: steps_dict ghi đè 'info' nhưng danh sách liên kết vẫn chứa cả 2 step] | XFAIL (NGHI LỖI: steps_dict ghi đè 'info' nhưng danh sách liên kết vẫn chứa cả 2 step) | XFAIL |
