# Chạy lại các test case hộp trắng của U203 (RequestRequire.validate_field_length) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U203.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U203_RequestRequire_validate_field_length.py::test_request_require_validate_field_length_accepts_valid_values[hello-3-10-chars]' `
    'Unit/bo_test_c2/test_U203_RequestRequire_validate_field_length.py::test_request_require_validate_field_length_rejects_out_of_bounds[hi-5-10-chars-You wrote 2 characters.]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U203 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
