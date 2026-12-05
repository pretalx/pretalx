# Chạy lại các test case hộp trắng của U118 (RejectInvalidInputMiddleware.process_request) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U118.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U118_RejectInvalidInputMiddleware_process_request.py::test_reject_invalid_input_allows_clean_get_and_post' `
    'Unit/bo_test_c2/test_U118_RejectInvalidInputMiddleware_process_request.py::test_reject_invalid_input_blocks_null_bytes_in_form_post' `
    'Unit/bo_test_c2/test_U118_RejectInvalidInputMiddleware_process_request.py::test_reject_invalid_input_blocks_null_bytes_in_path_or_query[/hello-a=1%002]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U118 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
