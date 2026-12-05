# Chạy lại các test case hộp trắng của U029 (SubmissionsEditView.form_valid) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U029.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py::test_submissions_edit_view_form_valid_dedraft_redirects_to_restart[None-/restart/ev/SUB1/]' `
    'Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py::test_submissions_edit_view_form_valid_dedraft_blocked_by_limit' `
    'Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py::test_submissions_edit_view_form_valid_dedraft_redirects_to_restart[access_code0-/restart/ev/SUB1/?access_code=VIP]' `
    'Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py::test_submissions_edit_view_form_valid_logs_changes_for_non_draft' `
    'Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py::test_submissions_edit_view_form_valid_returns_get_on_invalid_formset' `
    'Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py::test_submissions_edit_view_form_valid_skips_log_when_unchanged'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U029 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
