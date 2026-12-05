# Chạy lại các test case hộp trắng của U205 (TableExport.config) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U205.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_models_exports_units.py::test_table_export_config_defaults_falsy_collections' `
    'Unit/whitebox/test_common_models_exports_units.py::test_table_export_config_returns_copied_populated_fields'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U205 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
