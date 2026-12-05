# Chạy lại các test case hộp trắng của U268 (PretalxAdminEmailHandler.emit) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U268.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U268_PretalxAdminEmailHandler_emit.py::test_admin_email_handler_emit_forwards_other_records' `
    'Unit/bo_test_c2/test_U268_PretalxAdminEmailHandler_emit.py::test_admin_email_handler_emit_skips_500_path'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U268 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
