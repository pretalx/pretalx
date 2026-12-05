# Chạy lại các test case hộp trắng của U264 (SubmissionConfirmView.dispatch) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U264.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U264_SubmissionConfirmView_dispatch.py::test_submission_confirm_view_dispatch_with_perm_calls_super' `
    'Unit/bo_test_c2/test_U264_SubmissionConfirmView_dispatch.py::test_submission_confirm_view_dispatch_anonymous_redirects' `
    'Unit/bo_test_c2/test_U264_SubmissionConfirmView_dispatch.py::test_submission_confirm_view_dispatch_without_perm_renders_error'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U264 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
