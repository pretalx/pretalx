# Chạy lại các test case hộp trắng của U265 (SubmissionsEditView.signup_enabled) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U265.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U265_SubmissionsEditView_signup_enabled.py::test_submissions_edit_view_signup_enabled[True-False-accepted-False]' `
    'Unit/bo_test_c2/test_U265_SubmissionsEditView_signup_enabled.py::test_submissions_edit_view_signup_enabled[False-True-accepted-False]' `
    'Unit/bo_test_c2/test_U265_SubmissionsEditView_signup_enabled.py::test_submissions_edit_view_signup_enabled[True-True-accepted-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U265 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
