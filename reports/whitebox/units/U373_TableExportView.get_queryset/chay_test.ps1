# Chạy lại các test case hộp trắng của U373 (TableExportView.get_queryset) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U373.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U373_TableExportView_get_queryset.py::test_table_export_view_get_queryset_filters_by_usable_table_names'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U373 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
