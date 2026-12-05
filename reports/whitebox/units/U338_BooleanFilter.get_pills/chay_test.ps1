# Chạy lại các test case hộp trắng của U338 (BooleanFilter.get_pills) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U338.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U338_BooleanFilter_get_pills.py::test_boolean_filter_get_pills_maps_bool_to_choice_pill[False-false-Featured: No]' `
    'Unit/bo_test_c2/test_U338_BooleanFilter_get_pills.py::test_boolean_filter_get_pills_maps_bool_to_choice_pill[True-true-Featured: Yes]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U338 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
