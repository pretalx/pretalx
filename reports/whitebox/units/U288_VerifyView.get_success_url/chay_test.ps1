# Chạy lại các test case hộp trắng của U288 (VerifyView.get_success_url) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U288.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U288_VerifyView_get_success_url.py::test_verify_view_get_success_url_builds_login_redirect_for_other_user' `
    'Unit/bo_test_c2/test_U288_VerifyView_get_success_url.py::test_verify_view_get_success_url_falls_back_to_event_list_for_same_user'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U288 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
