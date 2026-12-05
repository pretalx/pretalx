# Chạy lại các test case hộp trắng của U266 (check_admin_email) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U266.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U266_check_admin_email.py::test_check_admin_email_ok_when_admins_configured' `
    'Unit/bo_test_c2/test_U266_check_admin_email.py::test_check_admin_email_skips_when_app_configs_given' `
    'Unit/bo_test_c2/test_U266_check_admin_email.py::test_check_admin_email_warns_when_admins_empty'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U266 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
