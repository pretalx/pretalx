# Chạy lại các test case hộp trắng của U348 (Filterable.filterset) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U348.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U348_Filterable_filterset.py::test_filterable_filterset_builds_table_filterset' `
    'Unit/bo_test_c2/test_U348_Filterable_filterset.py::test_filterable_filterset_returns_none_when_no_filters'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U348 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
