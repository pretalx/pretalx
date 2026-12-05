# Chạy lại các test case hộp trắng của U072 (SessionMiddleware.process_response) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U072.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U072_SessionMiddleware_process_response.py::test_process_response_saves_and_sets_cookie_with_expiry_and_update_error' `
    'Unit/bo_test_c2/test_U072_SessionMiddleware_process_response.py::test_process_response_skips_save_on_500_status' `
    'Unit/bo_test_c2/test_U072_SessionMiddleware_process_response.py::test_process_response_accessed_not_modified_patches_vary_only' `
    'Unit/bo_test_c2/test_U072_SessionMiddleware_process_response.py::test_process_response_deletes_cookie_when_session_empty_and_cookie_present'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U072 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
