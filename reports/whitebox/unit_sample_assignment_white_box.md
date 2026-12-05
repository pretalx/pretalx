# Phân công kiểm thử hộp trắng cho 400 unit

**Nguồn:** [`unit_branch_sample_400.csv`](./unit_branch_sample_400.csv). Danh sách gồm **400 function/method có CC > 1**; thứ tự các dòng được giữ nguyên như trong CSV.

Ô trống hiển thị bằng `-`. Cột `white_box_target_C1_or_C2` ghi mức coverage mục tiêu cho từng unit. Sau khi chạy test, điền `coverage_actual`, các dòng/nhánh còn thiếu vào `missing_lines_or_branches`, và đường dẫn bằng chứng vào `coverage_evidence`.

## Thống kê mẫu

### Theo loại unit

| Loại unit | Số lượng | Tỷ lệ |
| --- | ---: | ---: |
| function | 137 | 34,25% |
| method | 263 | 65,75% |
| **Tổng** | **400** | **100%** |

### Theo nhóm CC

| Nhóm CC | Số lượng | Tỷ lệ |
| --- | ---: | ---: |
| CC 2-5 | 200 | 50% |
| CC 6-10 | 100 | 25% |
| CC 11+ | 100 | 25% |
| **Tổng** | **400** | **100%** |

### Theo complexity rank

| Rank | Số lượng | Tỷ lệ |
| --- | ---: | ---: |
| A | 200 | 50% |
| B | 100 | 25% |
| C | 84 | 21% |
| D | 14 | 3,5% |
| E | 2 | 0,5% |
| **Tổng** | **400** | **100%** |

CC trong mẫu từ **2 đến 38**, trung bình **7,42**. CC dùng để nhận diện unit phức tạp, không phải số test case hoặc số nhánh cần kiểm tra.

## Mục tiêu coverage

- **C1 - statement/line coverage:** các câu lệnh có thể thực thi trong unit được chạy ít nhất một lần.
- **C2 - branch coverage:** mỗi nhánh của các quyết định trong unit được đi qua; với điều kiện Boolean, kiểm tra cả kết quả đúng và sai khi phù hợp.
- Chọn C1 hoặc C2 theo yêu cầu môn học/nhóm và ghi vào `white_box_target_C1_or_C2`. Không coi CC là số test cần viết hoặc là bằng chứng coverage.

## Quy trình thực hiện

1. Phân công unit qua cột `member`; nên cân bằng số lượng/nhóm CC và gom các unit cùng `source_file` khi thuận tiện.
2. Đọc mã nguồn trong `source_file` tại `line_start`-`line_end`; liệt kê các câu lệnh/quyết định cần chạy. Thiết kế đầu vào để đạt mục tiêu coverage, đồng thời giữ kết quả phù hợp với hành vi mong đợi.
3. Viết test trong `test_file`; chạy test với coverage cho module liên quan. Ví dụ lệnh (thay module và test path theo unit):

   ```powershell
   uv run pytest src/tests/path/to/test_module.py --cov=pretalx.module --cov-branch --cov-report=term-missing
   ```

4. Kiểm tra báo cáo line/branch và các dòng/nhánh còn thiếu; bổ sung test nếu cần. Cập nhật `status` (ví dụ `Todo`, `In progress`, `Review`, `Done`). Coverage theo module cần được đối chiếu với các unit trong danh sách, không tự động chứng minh từng unit đạt mục tiêu.

## Thống kê tiến độ

| Chỉ số | Cách tính/ghi nhận |
| --- | --- |
| Unit đã phân công | Số dòng có `member` |
| Unit đã có test | Số dòng có `test_file` |
| Unit đã chọn mục tiêu C1/C2 | Số dòng có `white_box_target_C1_or_C2` |
| Unit đã xác nhận đạt mục tiêu | Số unit có bằng chứng coverage tương ứng |
| Kết quả coverage thực tế | Ghi C1/line hoặc C2/branch và số đo tương ứng trong `coverage_actual` |
| Dòng/nhánh còn thiếu | Ghi vị trí chưa được thực thi trong `missing_lines_or_branches`; ghi `-` nếu đã đạt |
| Bằng chứng coverage | Lưu đường dẫn báo cáo hoặc bằng chứng chạy trong `coverage_evidence` |
| Line coverage | Ghi phần trăm theo module/báo cáo pytest-cov; dùng để đánh giá C1 |
| Branch coverage | Ghi phần trăm theo module/báo cáo pytest-cov; dùng để đánh giá C2 |

Số unit, số test case và phần trăm coverage là các chỉ số khác nhau. Ghi riêng số test case và kết quả chạy; không suy ra coverage chỉ từ CC hoặc số unit. Coverage do pytest-cov báo theo module cần được đối chiếu với từng unit; không ghi một số tổng module như thể đó là coverage riêng của mỗi unit.

## Danh sách unit

| member | unit_type | qualified_name | source_file | line_start | line_end | cyclomatic_complexity | complexity_rank | complexity_band | white_box_target_C1_or_C2 | test_file | coverage_actual | missing_lines_or_branches | coverage_evidence | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | method | SpeakerProfileForm.__init__ | src/pretalx/person/interfaces/forms/profile.py | 31 | 150 | 38 | E | CC 11+ | - | - | - | - | - | - |
| - | function | copy_event_data | src/pretalx/event/domain/event.py | 154 | 336 | 33 | E | CC 11+ | - | - | - | - | - | - |
| - | method | SubmissionOrgaForm.__init__ | src/pretalx/submission/interfaces/forms/submission.py | 320 | 417 | 30 | D | CC 11+ | - | - | - | - | - | - |
| - | function | build_widget_data | src/pretalx/schedule/interfaces/widget.py | 9 | 145 | 29 | D | CC 11+ | - | - | - | - | - | - |
| - | function | _deserialize_changes | src/pretalx/schedule/domain/changes.py | 63 | 163 | 28 | D | CC 11+ | - | - | - | - | - | - |
| - | method | ReviewTable.__init__ | src/pretalx/orga/tables/submission.py | 606 | 709 | 27 | D | CC 11+ | - | - | - | - | - | - |
| - | function | form_media | src/pretalx/common/templatetags/form_media.py | 33 | 93 | 26 | D | CC 11+ | - | - | - | - | - | - |
| - | method | SubmissionContent.form_valid | src/pretalx/orga/views/submission.py | 675 | 746 | 26 | D | CC 11+ | - | - | - | - | - | - |
| - | method | SubmitWizard.dispatch | src/pretalx/cfp/views/wizard.py | 51 | 112 | 25 | D | CC 11+ | - | - | - | - | - | - |
| - | function | change_row | src/pretalx/common/templatetags/history.py | 64 | 141 | 25 | D | CC 11+ | - | - | - | - | - | - |
| - | method | TableExportForm.__init__ | src/pretalx/common/forms/exports.py | 27 | 104 | 24 | D | CC 11+ | - | - | - | - | - | - |
| - | function | bulk_create_drafts | src/pretalx/mail/domain/queue.py | 62 | 151 | 24 | D | CC 11+ | - | - | - | - | - | - |
| - | method | WriteSessionMailForm.clean | src/pretalx/mail/interfaces/forms/compose.py | 169 | 248 | 24 | D | CC 11+ | - | - | - | - | - | - |
| - | method | ScheduleData.data | src/pretalx/schedule/interfaces/exporters.py | 65 | 147 | 23 | D | CC 11+ | - | - | - | - | - | - |
| - | function | nav_typeahead | src/pretalx/orga/views/typeahead.py | 84 | 224 | 22 | D | CC 11+ | - | - | - | - | - | - |
| - | method | TablePreferencesForm.__init__ | src/pretalx/common/forms/tables.py | 25 | 90 | 21 | D | CC 11+ | - | - | - | - | - | - |
| - | function | render_diff | src/pretalx/common/text/diff.py | 88 | 154 | 20 | C | CC 11+ | - | - | - | - | - | - |
| - | function | get_mail_context | src/pretalx/mail/domain/context.py | 85 | 121 | 20 | C | CC 11+ | - | - | - | - | - | - |
| - | function | merge_speaker_profiles | src/pretalx/person/domain/profile.py | 172 | 244 | 20 | C | CC 11+ | - | - | - | - | - | - |
| - | function | draw_grid_for_day | src/pretalx/agenda/views/ascii.py | 185 | 234 | 19 | C | CC 11+ | - | - | - | - | - | - |
| - | method | ApiPermission._has_permission | src/pretalx/api/permissions.py | 29 | 85 | 19 | C | CC 11+ | - | - | - | - | - | - |
| - | function | resolve_log_changes | src/pretalx/common/log.py | 193 | 251 | 19 | C | CC 11+ | - | - | - | - | - | - |
| - | method | XLSXSerializer.render | src/pretalx/common/tables/export.py | 249 | 331 | 19 | C | CC 11+ | - | - | - | - | - | - |
| - | function | check_access_permissions | src/pretalx/event/validators/organiser.py | 9 | 74 | 19 | C | CC 11+ | - | - | - | - | - | - |
| - | function | missing_questions_for_speaker | src/pretalx/submission/domain/queries/question.py | 137 | 182 | 19 | C | CC 11+ | - | - | - | - | - | - |
| - | method | InfoStep.done | src/pretalx/cfp/flow/steps.py | 218 | 287 | 18 | C | CC 11+ | - | - | - | - | - | - |
| - | method | QuestionColumn.value | src/pretalx/common/tables/columns.py | 527 | 557 | 18 | C | CC 11+ | - | - | - | - | - | - |
| - | function | get_talk_warnings | src/pretalx/schedule/domain/warnings.py | 20 | 135 | 18 | C | CC 11+ | - | - | - | - | - | - |
| - | method | SubmissionsEditView.form_valid | src/pretalx/cfp/views/user.py | 582 | 630 | 17 | C | CC 11+ | - | - | - | - | - | - |
| - | method | TableExportForm._get_columns | src/pretalx/common/forms/exports.py | 139 | 161 | 17 | C | CC 11+ | - | - | - | - | - | - |
| - | method | EventMiddleware.__call__ | src/pretalx/common/middleware/event.py | 59 | 112 | 17 | C | CC 11+ | - | - | - | - | - | - |
| - | method | LogMixin.log_action | src/pretalx/common/models/mixins.py | 71 | 119 | 17 | C | CC 11+ | - | - | - | - | - | - |
| - | method | PretalxTable._apply_ordering | src/pretalx/common/tables/table.py | 435 | 501 | 17 | C | CC 11+ | - | - | - | - | - | - |
| - | function | etag_cache_page | src/pretalx/common/views/cache.py | 87 | 137 | 17 | C | CC 11+ | - | - | - | - | - | - |
| - | function | orga_events | src/pretalx/orga/context_processors.py | 23 | 82 | 17 | C | CC 11+ | - | - | - | - | - | - |
| - | method | ReviewTable._load_all_scores | src/pretalx/orga/tables/submission.py | 770 | 816 | 17 | C | CC 11+ | - | - | - | - | - | - |
| - | method | SpeakerMergeForm.__init__ | src/pretalx/person/interfaces/forms/profile.py | 250 | 315 | 17 | C | CC 11+ | - | - | - | - | - | - |
| - | method | Submission.editable | src/pretalx/submission/models/submission.py | 353 | 393 | 17 | C | CC 11+ | - | - | - | - | - | - |
| - | function | talk_card | src/pretalx/agenda/views/ascii.py | 41 | 108 | 16 | C | CC 11+ | - | - | - | - | - | - |
| - | method | SubmitWizard.done | src/pretalx/cfp/views/wizard.py | 114 | 161 | 16 | C | CC 11+ | - | - | - | - | - | - |
| - | method | ProfilePictureField.clean | src/pretalx/common/forms/fields.py | 291 | 350 | 16 | C | CC 11+ | - | - | - | - | - | - |
| - | method | CfPEditorMixin._build_field_data | src/pretalx/orga/views/cfp.py | 975 | 1025 | 16 | C | CC 11+ | - | - | - | - | - | - |
| - | method | FrabJsonExporter._get_data | src/pretalx/schedule/interfaces/exporters.py | 199 | 310 | 16 | C | CC 11+ | - | - | - | - | - | - |
| - | method | ProfilePictureWidget.get_context | src/pretalx/common/forms/widgets.py | 747 | 786 | 15 | C | CC 11+ | - | - | - | - | - | - |
| - | function | activitylog_object_parts | src/pretalx/common/log.py | 504 | 560 | 15 | C | CC 11+ | - | - | - | - | - | - |
| - | method | Command.handle | src/pretalx/common/management/commands/shell.py | 59 | 141 | 15 | C | CC 11+ | - | - | - | - | - | - |
| - | method | ActionsColumn.render | src/pretalx/common/tables/columns.py | 376 | 418 | 15 | C | CC 11+ | - | - | - | - | - | - |
| - | function | build_changelog | src/pretalx/schedule/domain/changelog.py | 11 | 62 | 15 | C | CC 11+ | - | - | - | - | - | - |
| - | function | set_submission_state | src/pretalx/submission/domain/submission.py | 190 | 264 | 15 | C | CC 11+ | - | - | - | - | - | - |
| - | method | TalkSlotViewSet.get_queryset | src/pretalx/api/views/schedule.py | 312 | 379 | 14 | C | CC 11+ | - | - | - | - | - | - |
| - | function | get_font_css | src/pretalx/common/fonts.py | 63 | 101 | 14 | C | CC 11+ | - | - | - | - | - | - |
| - | function | process_image | src/pretalx/common/image.py | 124 | 184 | 14 | C | CC 11+ | - | - | - | - | - | - |
| - | method | EventDashboardView.get_attention_items | src/pretalx/orga/views/dashboard.py | 205 | 297 | 14 | C | CC 11+ | - | - | - | - | - | - |
| - | method | UserSettings.post | src/pretalx/orga/views/person.py | 81 | 128 | 14 | C | CC 11+ | - | - | - | - | - | - |
| - | method | ReviewDashboard.post | src/pretalx/orga/views/review.py | 143 | 212 | 14 | C | CC 11+ | - | - | - | - | - | - |
| - | function | calculate_schedule_changes | src/pretalx/schedule/domain/changes.py | 166 | 243 | 14 | C | CC 11+ | - | - | - | - | - | - |
| - | function | _handle_submission_move | src/pretalx/schedule/domain/changes.py | 246 | 286 | 14 | C | CC 11+ | - | - | - | - | - | - |
| - | function | apply_uploaded_options | src/pretalx/submission/domain/question.py | 42 | 90 | 14 | C | CC 11+ | - | - | - | - | - | - |
| - | function | draw_dt_line | src/pretalx/agenda/views/ascii.py | 127 | 182 | 13 | C | CC 11+ | - | - | - | - | - | - |
| - | method | AnswerViewSet.perform_create | src/pretalx/api/views/question.py | 285 | 322 | 13 | C | CC 11+ | - | - | - | - | - | - |
| - | method | RequestRequire.__init__ | src/pretalx/cfp/forms.py | 103 | 158 | 13 | C | CC 11+ | - | - | - | - | - | - |
| - | method | FormLoggingMixin.form_valid | src/pretalx/common/views/generic.py | 134 | 168 | 13 | C | CC 11+ | - | - | - | - | - | - |
| - | method | AsyncFileDownloadMixin._check_task_status | src/pretalx/common/views/mixins.py | 587 | 630 | 13 | C | CC 11+ | - | - | - | - | - | - |
| - | method | QuestionView.form_valid | src/pretalx/orga/views/cfp.py | 415 | 462 | 13 | C | CC 11+ | - | - | - | - | - | - |
| - | method | EventDashboardView.get_context_data | src/pretalx/orga/views/dashboard.py | 314 | 466 | 13 | C | CC 11+ | - | - | - | - | - | - |
| - | function | create_submission | src/pretalx/submission/domain/submission.py | 36 | 103 | 13 | C | CC 11+ | - | - | - | - | - | - |
| - | method | SubmissionOrgaForm._configure_attendee_signup_required | src/pretalx/submission/interfaces/forms/submission.py | 419 | 454 | 13 | C | CC 11+ | - | - | - | - | - | - |
| - | method | Answer.answer_string | src/pretalx/submission/models/question.py | 533 | 556 | 13 | C | CC 11+ | - | - | - | - | - | - |
| - | method | ProfileView.post | src/pretalx/cfp/views/user.py | 141 | 199 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | method | HierarkeyMixin.save | src/pretalx/common/forms/mixins.py | 113 | 147 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | method | ProfilePictureWidget.picture_options | src/pretalx/common/forms/widgets.py | 700 | 745 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | method | SessionMiddleware.process_response | src/pretalx/common/middleware/domains.py | 29 | 69 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | method | LogMixin.get_instance_data | src/pretalx/common/models/mixins.py | 128 | 169 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | method | XLSXSerializer.format_value | src/pretalx/common/tables/export.py | 226 | 247 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | function | log_initial | src/pretalx/common/text/console.py | 91 | 136 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | function | update_check | src/pretalx/common/update_check.py | 65 | 118 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | function | save_draft | src/pretalx/mail/domain/queue.py | 25 | 59 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | function | resolve_envelope | src/pretalx/mail/domain/smtp.py | 102 | 127 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | method | MailSettingsForm.clean | src/pretalx/mail/interfaces/forms/config.py | 92 | 142 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | method | User.get_permissions_for_event | src/pretalx/person/models/user.py | 334 | 371 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | function | _serialize_changes | src/pretalx/schedule/domain/changes.py | 16 | 60 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | function | _overlapping_pks | src/pretalx/schedule/domain/warnings.py | 239 | 261 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | function | available_submission_types_for_submitter | src/pretalx/submission/domain/submission.py | 685 | 724 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | method | ReviewScoreCategoryForm.clean | src/pretalx/submission/interfaces/forms/review.py | 196 | 219 | 12 | C | CC 11+ | - | - | - | - | - | - |
| - | function | widget_data | src/pretalx/agenda/views/widget.py | 85 | 127 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | method | ReviewViewSet.get_queryset | src/pretalx/api/views/review.py | 109 | 161 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | function | check_system_email | src/pretalx/common/checks.py | 119 | 158 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | method | Command.build_cfp_stage | src/pretalx/common/management/commands/create_test_event.py | 168 | 229 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | method | EventMiddleware._handle_domain | src/pretalx/common/middleware/event.py | 186 | 228 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | method | PretalxTable.order_by | src/pretalx/common/tables/table.py | 306 | 335 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | method | PretalxTable._set_columns | src/pretalx/common/tables/table.py | 385 | 413 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | method | PretalxTable._merge_ordering | src/pretalx/common/tables/table.py | 518 | 528 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | method | PretalxTable.configure | src/pretalx/common/tables/table.py | 530 | 578 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | function | shortlink_view | src/pretalx/common/views/shortlink.py | 18 | 46 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | function | _scan_markdown_state | src/pretalx/mail/domain/preview.py | 27 | 41 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | function | send_draft | src/pretalx/mail/domain/send.py | 53 | 108 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | method | MailDetailForm.save | src/pretalx/mail/interfaces/forms/queued_mail.py | 48 | 76 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | method | QuestionView.base_search_url | src/pretalx/orga/views/cfp.py | 362 | 381 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | method | BulkTagging.post | src/pretalx/orga/views/review.py | 409 | 450 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | function | get_all_talk_warnings | src/pretalx/schedule/domain/warnings.py | 171 | 236 | 11 | C | CC 11+ | - | - | - | - | - | - |
| - | function | get_line_parts | src/pretalx/agenda/views/ascii.py | 111 | 124 | 10 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | ScheduleView.get | src/pretalx/agenda/views/schedule.py | 143 | 172 | 10 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | get_font_definitions | src/pretalx/common/fonts.py | 23 | 60 | 10 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | Command.handle | src/pretalx/common/management/commands/init.py | 56 | 128 | 10 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | EventPluginSignal._is_active | src/pretalx/common/signals.py | 40 | 58 | 10 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | EventForm.__init__ | src/pretalx/event/interfaces/forms/event.py | 191 | 248 | 10 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | PreferencesView.post | src/pretalx/orga/views/person.py | 185 | 235 | 10 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | questions_for_user | src/pretalx/submission/domain/queries/question.py | 53 | 90 | 10 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | _resolve_fonts | src/pretalx/submission/interfaces/cards.py | 165 | 201 | 10 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | QuestionOrgaForm.clean_options | src/pretalx/submission/interfaces/forms/question.py | 463 | 482 | 10 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | SubmissionInfoForm._prefill_initial | src/pretalx/submission/interfaces/forms/submission.py | 78 | 94 | 10 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | AnswerSerializer.validate | src/pretalx/api/serializers/question.py | 274 | 297 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | SubmissionSerializer.get_resources | src/pretalx/api/serializers/submission.py | 280 | 289 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | generic_event_prefetch | src/pretalx/common/domain/queries/log.py | 14 | 45 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | EnhancedSelectMixin.create_option | src/pretalx/common/forms/widgets.py | 311 | 328 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | settings_snapshot | src/pretalx/common/log.py | 152 | 174 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | EventMiddleware._select_locale | src/pretalx/common/middleware/event.py | 269 | 294 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | RejectInvalidInputMiddleware.process_request | src/pretalx/common/middleware/security.py | 31 | 52 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | form_errors | src/pretalx/common/templatetags/form_errors.py | 28 | 52 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | Event.clean | src/pretalx/event/models/event.py | 465 | 478 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | filter_recipients | src/pretalx/mail/domain/smtp.py | 79 | 99 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | serialize_slot | src/pretalx/orga/views/schedule.py | 243 | 277 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | QuestionAnswerFilter.filter | src/pretalx/submission/interfaces/filters.py | 120 | 136 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | QuestionOrgaForm._get_pending_option_count | src/pretalx/submission/interfaces/forms/question.py | 484 | 495 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | ReviewScoreCategoryForm.save | src/pretalx/submission/interfaces/forms/review.py | 221 | 239 | 9 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | SpeakerSerializer.get_answers | src/pretalx/api/serializers/speaker.py | 67 | 79 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | SubmissionViewSet.get_queryset | src/pretalx/api/views/submission.py | 258 | 295 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | CfPFlow.__init__ | src/pretalx/cfp/flow/flow.py | 45 | 65 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | CfPFlow.update_field_config | src/pretalx/cfp/flow/flow.py | 149 | 168 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | LocaleSet.get | src/pretalx/cfp/views/locale.py | 17 | 42 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | parse_attributes | src/pretalx/common/components.py | 91 | 113 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | get_language_from_query | src/pretalx/common/middleware/locale.py | 22 | 38 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | _remap_filter | src/pretalx/common/receivers.py | 65 | 83 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | EventPluginSignal.send | src/pretalx/common/signals.py | 60 | 88 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | CSVSerializer.format_value | src/pretalx/common/tables/export.py | 136 | 148 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | QuestionColumnMixin._load_all_answers | src/pretalx/common/tables/table.py | 77 | 105 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | PretalxTable.has_event_permission | src/pretalx/common/tables/table.py | 163 | 171 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | PretalxTable.as_values | src/pretalx/common/tables/table.py | 249 | 257 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | CRUDView.get_url_pattern | src/pretalx/common/views/generic.py | 629 | 640 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | post_create_event | src/pretalx/event/domain/event.py | 54 | 84 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | EventWizardPluginForm.__init__ | src/pretalx/event/interfaces/forms/event.py | 701 | 734 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | get_used_placeholders | src/pretalx/mail/domain/placeholders.py | 372 | 384 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | CfPEditorMixin._get_ordered_field_keys | src/pretalx/orga/views/cfp.py | 961 | 973 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | TalkUpdate.patch | src/pretalx/orga/views/schedule.py | 385 | 415 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | _signup_capacity_warnings | src/pretalx/schedule/domain/warnings.py | 138 | 166 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | reorder_speakers | src/pretalx/submission/domain/submission.py | 526 | 549 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | get_option_count_help_text | src/pretalx/submission/validators/question.py | 11 | 28 | 8 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | SpeakerView.get_context_data | src/pretalx/agenda/views/speaker.py | 72 | 98 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | CfPFormMixin._update_cfp_texts | src/pretalx/cfp/forms.py | 77 | 90 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | PretalxCeleryExceptionReporter.get_extra_intro | src/pretalx/common/exceptions.py | 89 | 99 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | JsonSubfieldMixin.__init__ | src/pretalx/common/forms/mixins.py | 42 | 56 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | FunctionOrderMixin.__init__ | src/pretalx/common/tables/columns.py | 62 | 85 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | TemplateColumn.render | src/pretalx/common/tables/columns.py | 174 | 216 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | ActionsColumn._render_button | src/pretalx/common/tables/columns.py | 330 | 354 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | ChoiceFilter._grouped_choices | src/pretalx/common/tables/filters.py | 311 | 321 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | TableFilterSet.values | src/pretalx/common/tables/filters.py | 507 | 522 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | task_cleanup_file | src/pretalx/common/tasks.py | 55 | 88 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | datetimerange | src/pretalx/common/templatetags/datetimerange.py | 49 | 73 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | daterange_es | src/pretalx/common/text/daterange.py | 37 | 59 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | Button.__init__ | src/pretalx/common/ui.py | 23 | 54 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | OrgaTableMixin.get_paginate_by | src/pretalx/common/views/generic.py | 672 | 685 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | OrgaTableMixin.get_table_pagination | src/pretalx/common/views/generic.py | 712 | 728 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | AsyncFileDownloadMixin.handle_async_download | src/pretalx/common/views/mixins.py | 548 | 566 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | AsyncTaskProgressMixin._check_task_progress | src/pretalx/common/views/mixins.py | 719 | 748 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | custom_domain_points_to_site | src/pretalx/event/validators/event.py | 114 | 146 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | ReviewAssignmentForm.__init__ | src/pretalx/orga/forms/review.py | 36 | 70 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | AddSpeakerForm.__init__ | src/pretalx/orga/forms/submission.py | 96 | 133 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | AddSpeakerForm._resolve_speaker | src/pretalx/orga/forms/submission.py | 241 | 256 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | QuestionView.get_context_data | src/pretalx/orga/views/cfp.py | 383 | 413 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | EventLive.post | src/pretalx/orga/views/event.py | 229 | 253 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | BulkReview.post | src/pretalx/orga/views/review.py | 342 | 374 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | TalkList.post | src/pretalx/orga/views/schedule.py | 311 | 338 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | UserEventPreferences._retrieve_parent | src/pretalx/person/models/preferences.py | 46 | 71 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | merged_speaker_availabilities | src/pretalx/schedule/domain/availability.py | 24 | 53 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | build_slot_vevent | src/pretalx/schedule/domain/ical.py | 25 | 51 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | TalkSlot.clean | src/pretalx/schedule/models/slot.py | 138 | 154 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | validate_slot_within_event | src/pretalx/schedule/validators/slot.py | 8 | 14 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | InfoForm.clean_additional_speaker | src/pretalx/submission/interfaces/forms/submission.py | 284 | 308 | 7 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | SpeakerOrgaSerializer.__init__ | src/pretalx/api/serializers/speaker.py | 115 | 124 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | SubmissionSerializer.get_tags | src/pretalx/api/serializers/submission.py | 269 | 277 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | FeedbackViewSet.get_queryset | src/pretalx/api/views/feedback.py | 72 | 91 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | RequestRequire.get_help_text | src/pretalx/cfp/forms.py | 161 | 181 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | RequestRequire.validate_tag_count | src/pretalx/cfp/forms.py | 218 | 225 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | TableExportForm._get_ordering | src/pretalx/common/forms/exports.py | 163 | 170 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | LogMixin.delete | src/pretalx/common/models/mixins.py | 181 | 192 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | PretalxTable._validate_ordering | src/pretalx/common/tables/table.py | 422 | 433 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | validate_key | src/pretalx/common/text/css.py | 112 | 128 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | validate_attendee_signup_settings | src/pretalx/event/validators/event.py | 26 | 39 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | assert_rendered | src/pretalx/mail/domain/render.py | 24 | 41 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | HtmlExportDownloadView.get | src/pretalx/orga/views/exports.py | 368 | 376 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | create_speaker_profile | src/pretalx/person/domain/profile.py | 21 | 41 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | shred_user | src/pretalx/person/domain/user.py | 105 | 131 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | get_client_ip | src/pretalx/person/interfaces/forms/auth.py | 41 | 58 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | update_review_phase | src/pretalx/submission/domain/review.py | 94 | 112 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | QuestionsForm.save | src/pretalx/submission/interfaces/forms/question.py | 361 | 388 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | SubmissionInfoForm._configure_submission_types | src/pretalx/submission/interfaces/forms/submission.py | 139 | 156 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | SubmissionOrgaForm.clean | src/pretalx/submission/interfaces/forms/submission.py | 474 | 499 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | Submission.active_resources | src/pretalx/submission/models/submission.py | 636 | 643 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | method | Submission.requires_signup | src/pretalx/submission/models/submission.py | 684 | 694 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | validate_option_count | src/pretalx/submission/validators/question.py | 31 | 38 | 6 | B | CC 6-10 | - | - | - | - | - | - |
| - | function | event_talk_urls | src/pretalx/agenda/html_export.py | 83 | 90 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ProfileStep.set_data | src/pretalx/cfp/flow/steps.py | 427 | 437 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | RequestRequire.validate_field_length | src/pretalx/cfp/forms.py | 184 | 195 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | I18nLabelMixin.id_for_label | src/pretalx/common/forms/widgets.py | 230 | 241 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TableExport.config | src/pretalx/common/models/exports.py | 65 | 72 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | StaleTolerantGenericForeignKeyDescriptor.__get__ | src/pretalx/common/models/fields.py | 44 | 54 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | filters_to_querydict | src/pretalx/common/tables/export.py | 366 | 373 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | PretalxTable._reflect_data_ordering | src/pretalx/common/tables/table.py | 277 | 288 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | PretalxTable._is_model_field | src/pretalx/common/tables/table.py | 503 | 512 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | task_process_image | src/pretalx/common/tasks.py | 18 | 30 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | apply_date_edit | src/pretalx/event/domain/event.py | 361 | 390 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | user_teams_in_organiser | src/pretalx/event/domain/queries/team.py | 54 | 66 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | can_view_speaker_names | src/pretalx/orga/rules.py | 8 | 17 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | QuestionView.order_handler | src/pretalx/orga/views/cfp.py | 261 | 277 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ReviewSubmission.form_valid | src/pretalx/orga/views/review.py | 679 | 691 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ReviewSubmission.post | src/pretalx/orga/views/review.py | 693 | 706 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ScheduleAvailabilities.get | src/pretalx/orga/views/schedule.py | 358 | 371 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmissionContent._formset | src/pretalx/orga/views/submission.py | 576 | 595 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SpeakerLoginInfoForm.clean | src/pretalx/person/interfaces/forms/auth.py | 185 | 200 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | search_submissions | src/pretalx/submission/domain/queries/submission.py | 91 | 115 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ReviewForm.clean | src/pretalx/submission/interfaces/forms/review.py | 328 | 345 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | validate_resource_link_xor_file | src/pretalx/submission/validators/resource.py | 8 | 14 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | validate_unique_track_name | src/pretalx/submission/validators/track.py | 8 | 19 | 5 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | is_agenda_visible | src/pretalx/agenda/rules.py | 39 | 45 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ScheduleMixin.get_object | src/pretalx/agenda/views/schedule.py | 59 | 72 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TiebreakerOrderingFilter.get_ordering | src/pretalx/api/filters/ordering.py | 11 | 18 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | InfoStep.get_form_initial | src/pretalx/cfp/flow/steps.py | 65 | 75 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | AvailabilitiesField._parse_availabilities_json | src/pretalx/common/forms/fields.py | 574 | 598 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | JsonSubfieldMixin._apply_json_subfields | src/pretalx/common/forms/mixins.py | 58 | 67 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TablePreferencesForm._is_configurable | src/pretalx/common/forms/tables.py | 92 | 99 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | settings_keys | src/pretalx/common/log.py | 96 | 106 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | drop_sensitive_keys | src/pretalx/common/models/mixins.py | 29 | 36 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | PretalxTable.export_columns | src/pretalx/common/tables/table.py | 241 | 246 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | PretalxTable.current_ordering | src/pretalx/common/tables/table.py | 362 | 371 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | task_generate_thumbnails | src/pretalx/common/tasks.py | 34 | 50 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | times | src/pretalx/common/templatetags/times.py | 11 | 20 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | detect_markdown | src/pretalx/common/text/diff.py | 32 | 36 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | CRUDView.get_success_url | src/pretalx/common/views/generic.py | 455 | 460 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | GenericVerifyView.render_result | src/pretalx/common/views/verification.py | 131 | 138 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | build_session_mail_task_data | src/pretalx/mail/domain/compose.py | 37 | 50 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | MailContext.render_placeholder | src/pretalx/mail/domain/context.py | 54 | 67 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | _validate_safe_extra_context | src/pretalx/mail/domain/context.py | 124 | 136 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | mail_backend_for_event | src/pretalx/mail/domain/smtp.py | 39 | 57 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | MailTemplateForm.__init__ | src/pretalx/mail/interfaces/forms/template.py | 19 | 29 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | task_create_mails_for_template | src/pretalx/mail/tasks.py | 148 | 176 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmissionValuesMixin.get_filter_options | src/pretalx/orga/tables/submission.py | 178 | 183 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ReviewTable.get_can_see_all_reviews | src/pretalx/orga/tables/submission.py | 712 | 715 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | get_field_label | src/pretalx/orga/views/cfp.py | 839 | 847 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | MailDetail.form_valid | src/pretalx/orga/views/mails.py | 329 | 348 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | Anonymise.form_valid | src/pretalx/orga/views/submission.py | 888 | 897 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | is_only_reviewer | src/pretalx/person/rules.py | 29 | 35 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | is_deletable_speaker_profile | src/pretalx/person/rules.py | 45 | 55 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | Availability.union | src/pretalx/schedule/models/availability.py | 144 | 161 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | set_pending_state | src/pretalx/submission/domain/submission.py | 407 | 419 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmissionCard.draw | src/pretalx/submission/interfaces/cards.py | 107 | 161 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | _build_datetime | src/pretalx/submission/interfaces/forms/question.py | 193 | 210 | 4 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | version_prefix | src/pretalx/agenda/views/widget.py | 65 | 71 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | AnswerCreateSerializer.__init__ | src/pretalx/api/serializers/question.py | 338 | 352 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TalkSlotOrgaSerializer.validate_description | src/pretalx/api/serializers/schedule.py | 136 | 141 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | QuestionViewSet.icon | src/pretalx/api/views/question.py | 138 | 146 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | RoomViewSet.get_unversioned_serializer_class | src/pretalx/api/views/room.py | 62 | 65 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TemplateFlowStep.get_context_data | src/pretalx/cfp/flow/base.py | 113 | 126 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ProfileView.profile_form | src/pretalx/cfp/views/user.py | 103 | 114 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmissionConfirmView.dispatch | src/pretalx/cfp/views/user.py | 336 | 343 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmissionsEditView.signup_enabled | src/pretalx/cfp/views/user.py | 499 | 503 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | check_admin_email | src/pretalx/common/checks.py | 103 | 115 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | check_pillow_webp | src/pretalx/common/checks.py | 247 | 266 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | PretalxAdminEmailHandler.emit | src/pretalx/common/exceptions.py | 110 | 114 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | CssField.has_changed | src/pretalx/common/forms/fields.py | 238 | 242 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | DateTimeField.to_python | src/pretalx/common/forms/fields.py | 377 | 386 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | add_attribute | src/pretalx/common/forms/widgets.py | 28 | 33 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | Command.build_room | src/pretalx/common/management/commands/create_test_event.py | 134 | 143 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | _score_prefix | src/pretalx/common/receivers.py | 29 | 33 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | generate_script_tag | src/pretalx/common/templatetags/vite.py | 27 | 33 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | get_database_info | src/pretalx/common/update_check.py | 35 | 46 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | error_view | src/pretalx/common/views/errors.py | 106 | 123 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | OrgaTableMixin.get_queryset | src/pretalx/common/views/generic.py | 662 | 670 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ActionConfirmMixin.action_back_url | src/pretalx/common/views/mixins.py | 435 | 441 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ActionConfirmMixin.get_context_data | src/pretalx/common/views/mixins.py | 449 | 458 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | LargeResultSetPaginator.page | src/pretalx/common/views/pagination.py | 56 | 63 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | _is_samesite_referer | src/pretalx/common/views/redirect.py | 17 | 28 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | EventWizardOrganiserForm.submitted_organiser | src/pretalx/event/interfaces/forms/event.py | 504 | 512 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | can_change_any_organiser_settings | src/pretalx/event/rules.py | 67 | 69 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | render_to_mail | src/pretalx/mail/domain/render.py | 61 | 101 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | MailSettingsForm.__init__ | src/pretalx/mail/interfaces/forms/config.py | 86 | 90 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmissionValuesMixin._anonymisable | src/pretalx/orga/tables/submission.py | 131 | 134 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TestMailView.post | src/pretalx/orga/views/admin.py | 69 | 106 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | VerifyView.get_success_url | src/pretalx/orga/views/auth.py | 83 | 87 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | QuestionView.get_generic_title | src/pretalx/orga/views/cfp.py | 279 | 287 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TeamMemberDelete.post | src/pretalx/orga/views/organiser.py | 289 | 304 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | OrganiserDetail.get_context_data | src/pretalx/orga/views/organiser.py | 336 | 343 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ReviewSubmission.qform | src/pretalx/orga/views/review.py | 622 | 630 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ReviewAssignment.form_type | src/pretalx/orga/views/review.py | 823 | 827 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | RoomHide.perform_action | src/pretalx/orga/views/schedule.py | 550 | 558 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SpeakerCreate.form_valid | src/pretalx/orga/views/speaker.py | 81 | 91 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmissionDelete.action_text | src/pretalx/orga/views/submission.py | 337 | 346 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmissionSpeakersReorder.post | src/pretalx/orga/views/submission.py | 421 | 431 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | set_verification_state | src/pretalx/person/domain/verification.py | 304 | 320 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | UserForm._increment_rate_limit | src/pretalx/person/interfaces/forms/auth.py | 348 | 353 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | UserForm._clean_register | src/pretalx/person/interfaces/forms/auth.py | 377 | 397 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SpeakerAvailabilityForm.save | src/pretalx/person/interfaces/forms/profile.py | 200 | 209 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | get_full_notifications | src/pretalx/schedule/domain/notifications.py | 37 | 47 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TalkSlot.signup_status | src/pretalx/schedule/models/slot.py | 201 | 206 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | redeem_access_code | src/pretalx/submission/domain/access_code.py | 24 | 36 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | submission_state_facets | src/pretalx/submission/domain/queries/submission.py | 196 | 215 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmitterAccessCodeForm.__init__ | src/pretalx/submission/interfaces/forms/access_code.py | 17 | 30 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | _build_boolean | src/pretalx/submission/interfaces/forms/question.py | 70 | 77 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ReviewScoreCategory.clean | src/pretalx/submission/models/review.py | 60 | 65 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | Submission.integer_uuid | src/pretalx/submission/models/submission.py | 508 | 529 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | validate_speakers_within_limit | src/pretalx/submission/validators/speaker.py | 11 | 34 | 3 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | event_uses_feedback | src/pretalx/agenda/rules.py | 88 | 90 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | draw_ascii_schedule | src/pretalx/agenda/views/ascii.py | 249 | 252 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SignupMixin.dispatch | src/pretalx/agenda/views/talk.py | 319 | 326 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | FeedbackWriteSerializer.__init__ | src/pretalx/api/serializers/feedback.py | 26 | 30 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | MailTemplateSerializer.validate_subject | src/pretalx/api/serializers/mail.py | 22 | 25 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | AnswerOptionViewSet.get_queryset | src/pretalx/api/views/question.py | 184 | 194 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | AnswerOptionViewSet.get_unversioned_serializer_class | src/pretalx/api/views/question.py | 196 | 199 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ScheduleViewSet.release | src/pretalx/api/views/schedule.py | 174 | 198 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SpeakerViewSet.can_change_submissions | src/pretalx/api/views/speaker.py | 95 | 97 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SpeakerViewSet.get_serializer_context | src/pretalx/api/views/speaker.py | 117 | 130 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TeamViewSet.invite | src/pretalx/api/views/team.py | 107 | 121 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | EventStartpage.access_code | src/pretalx/cfp/views/event.py | 51 | 55 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | DeleteAccountView.post | src/pretalx/cfp/views/user.py | 635 | 642 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ImageField.validate | src/pretalx/common/forms/fields.py | 181 | 185 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | CssField.clean | src/pretalx/common/forms/fields.py | 214 | 220 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | _save_image_as_webp | src/pretalx/common/image.py | 76 | 103 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | get_thumbnail_field_name | src/pretalx/common/image.py | 187 | 191 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SessionValidityMiddleware.__call__ | src/pretalx/common/middleware/security.py | 64 | 65 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SessionValidityMiddleware.login_url | src/pretalx/common/middleware/security.py | 95 | 97 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | CachedFile.session_key_for_request | src/pretalx/common/models/file.py | 44 | 46 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ActivityLog.json_data | src/pretalx/common/models/log.py | 62 | 64 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ColourColumn.value | src/pretalx/common/tables/columns.py | 145 | 148 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | QuestionColumn.apply_custom_ordering | src/pretalx/common/tables/columns.py | 497 | 507 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TableSerializer.__init__ | src/pretalx/common/tables/export.py | 47 | 49 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | render_export | src/pretalx/common/tables/export.py | 414 | 421 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TableFilter.field | src/pretalx/common/tables/filters.py | 125 | 126 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TableFilter.template_name | src/pretalx/common/tables/filters.py | 133 | 135 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | BooleanFilter.get_pills | src/pretalx/common/tables/filters.py | 403 | 404 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TableFilterSet.filtered_count | src/pretalx/common/tables/filters.py | 602 | 605 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | title_segment | src/pretalx/common/templatetags/page_title.py | 10 | 13 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | render_markdown_plaintext | src/pretalx/common/templatetags/rich_text.py | 377 | 382 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | _channel_luminance | src/pretalx/common/ui.py | 112 | 113 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | CreateOrUpdateView.get_log_action | src/pretalx/common/views/generic.py | 190 | 191 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | CRUDView.permission_object | src/pretalx/common/views/generic.py | 520 | 523 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | CRUDView.get_back_button | src/pretalx/common/views/generic.py | 540 | 541 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | OrgaTableMixin._clamp_page_size | src/pretalx/common/views/generic.py | 688 | 693 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | OrgaTableMixin.get_table_kwargs | src/pretalx/common/views/generic.py | 704 | 710 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | Filterable.filterset | src/pretalx/common/views/mixins.py | 84 | 93 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | EventForm._init_attendee_signup_fields | src/pretalx/event/interfaces/forms/event.py | 250 | 266 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | BaseEventExtraLinkFormSet.save_new | src/pretalx/event/interfaces/forms/event.py | 429 | 434 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TrustedPlainMailTextPlaceholder.render | src/pretalx/mail/domain/placeholders.py | 165 | 166 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | BaseRichMailTextPlaceholder.explanation | src/pretalx/mail/domain/placeholders.py | 196 | 197 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | render_template_to_mail | src/pretalx/mail/domain/render.py | 119 | 148 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | deliver_payload | src/pretalx/mail/domain/smtp.py | 202 | 238 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | expire_stale_mails_periodic | src/pretalx/mail/receivers.py | 15 | 20 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | task_send_outbox_mails | src/pretalx/mail/tasks.py | 181 | 198 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ReviewAssignImportForm.clean_import_file | src/pretalx/orga/forms/review.py | 243 | 249 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | RemoveSpeakerForm.__init__ | src/pretalx/orga/forms/submission.py | 45 | 48 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | AddSpeakerForm._render_invite | src/pretalx/orga/forms/submission.py | 135 | 151 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | add_html_below_session_pages | src/pretalx/orga/receivers.py | 37 | 45 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmitterAccessCodeTable.render_maximum_uses | src/pretalx/orga/tables/cfp.py | 77 | 78 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmitterAccessCodeTable.value_submission_types | src/pretalx/orga/tables/cfp.py | 83 | 85 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TrackTable.__init__ | src/pretalx/orga/tables/cfp.py | 181 | 185 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SpeakerInformationTable.__init__ | src/pretalx/orga/tables/speaker.py | 63 | 67 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SpeakerTable.value_has_arrived | src/pretalx/orga/tables/speaker.py | 285 | 288 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SpeakerTable.render_speaker_type | src/pretalx/orga/tables/speaker.py | 318 | 321 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ReviewTable._raw_score | src/pretalx/orga/tables/submission.py | 506 | 507 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | RecoverView.dispatch | src/pretalx/orga/views/auth.py | 126 | 131 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | CfPTextDetail.form_valid | src/pretalx/orga/views/cfp.py | 158 | 179 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | QuestionView.target_tables | src/pretalx/orga/views/cfp.py | 250 | 251 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | AccessCodeView.get_context_data | src/pretalx/orga/views/cfp.py | 766 | 774 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | EventReviewSettings.scores_formset | src/pretalx/orga/views/event.py | 423 | 438 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TableExportView.get_queryset | src/pretalx/orga/views/exports.py | 58 | 64 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TableExportView.table_picker_form | src/pretalx/orga/views/exports.py | 91 | 94 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ExportDownloadMixin.get_async_download_filename | src/pretalx/orga/views/exports.py | 205 | 209 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ReviewDashboard.can_accept_submissions | src/pretalx/orga/views/review.py | 102 | 106 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | BulkReview._build_row | src/pretalx/orga/views/review.py | 300 | 307 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SpeakerDetail.mails | src/pretalx/orga/views/speaker.py | 162 | 169 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SpeakerInvite.get_object | src/pretalx/orga/views/speaker.py | 276 | 280 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmissionDelete.action_object_name | src/pretalx/orga/views/submission.py | 331 | 334 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | UserForm.__init__ | src/pretalx/person/interfaces/forms/auth.py | 281 | 303 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SpeakerProfileForm.clean_locale | src/pretalx/person/interfaces/forms/profile.py | 155 | 156 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ProfilePictureMixin.avatar_url | src/pretalx/person/models/picture.py | 42 | 50 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | validate_username | src/pretalx/person/models/user.py | 63 | 69 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | User.get_initials | src/pretalx/person/models/user.py | 204 | 205 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | active_schedule_pks | src/pretalx/schedule/domain/room.py | 35 | 39 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | Schedule.previous_schedule | src/pretalx/schedule/models/schedule.py | 114 | 118 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TalkSlot.event | src/pretalx/schedule/models/slot.py | 157 | 158 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | TalkSlot.frab_slug | src/pretalx/schedule/models/slot.py | 233 | 241 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | talks_for_event | src/pretalx/submission/domain/queries/submission.py | 178 | 185 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | recalculate_event_scores | src/pretalx/submission/domain/review.py | 47 | 51 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | propagate_default_duration | src/pretalx/submission/domain/submission_type.py | 9 | 13 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | question_scope_filters | src/pretalx/submission/interfaces/filters.py | 261 | 285 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | ResourcesFilter.filter | src/pretalx/submission/interfaces/filters.py | 392 | 396 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | _locale_choices | src/pretalx/submission/interfaces/filters.py | 406 | 410 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | CfP.tag_limits | src/pretalx/submission/models/cfp.py | 208 | 210 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | method | SubmissionType.default_duration_display | src/pretalx/submission/models/type.py | 87 | 91 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | reviewer_can_create_tags | src/pretalx/submission/rules.py | 12 | 16 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | can_be_removed | src/pretalx/submission/rules.py | 81 | 82 | 2 | A | CC 2-5 | - | - | - | - | - | - |
| - | function | can_view_reviewer_names | src/pretalx/submission/rules.py | 114 | 117 | 2 | A | CC 2-5 | - | - | - | - | - | - |
