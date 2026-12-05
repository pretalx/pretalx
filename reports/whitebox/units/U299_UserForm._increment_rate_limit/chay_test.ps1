# Chạy lại các test case hộp trắng của U299 (UserForm._increment_rate_limit) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U299.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U299_UserForm__increment_rate_limit.py::test_user_form_increment_rate_limit_increments_existing_key' `
    'Unit/bo_test_c2/test_U299_UserForm__increment_rate_limit.py::test_user_form_increment_rate_limit_without_key'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U299 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
