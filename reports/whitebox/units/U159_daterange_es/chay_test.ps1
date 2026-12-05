# Chạy lại các test case hộp trắng của U159 (daterange_es) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U159.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_text_daterange_units.py::test_daterange_es_different_year' `
    'Unit/whitebox/test_common_text_daterange_units.py::test_daterange_es_same_day' `
    'Unit/whitebox/test_common_text_daterange_units.py::test_daterange_es_same_month' `
    'Unit/whitebox/test_common_text_daterange_units.py::test_daterange_es_same_year_different_month'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U159 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
