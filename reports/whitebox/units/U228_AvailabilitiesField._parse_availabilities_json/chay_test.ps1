# Chạy lại các test case hộp trắng của U228 (AvailabilitiesField._parse_availabilities_json) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U228.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U228_AvailabilitiesField__parse_availabilities_json.py::test_availabilities_field_parse_availabilities_json_errors[{"availabilities": "not-a-list"}-invalid_format]' `
    'Unit/bo_test_c2/test_U228_AvailabilitiesField__parse_availabilities_json.py::test_availabilities_field_parse_availabilities_json_errors[[1, 2, 3]-invalid_format]' `
    'Unit/bo_test_c2/test_U228_AvailabilitiesField__parse_availabilities_json.py::test_availabilities_field_parse_availabilities_json_valid'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U228 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
