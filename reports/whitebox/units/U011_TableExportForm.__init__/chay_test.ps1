# Chạy lại các test case hộp trắng của U011 (TableExportForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U011.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U011_TableExportForm___init.py::test_table_export_form_init_bound_with_built_table_and_filterset' `
    'Unit/bo_test_c2/test_U011_TableExportForm___init.py::test_table_export_form_init_unbound_with_live_table_skips_filterset'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U011 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
