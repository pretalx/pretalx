# Chạy lại các test case hộp trắng của U248 (get_field_label) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U248.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_views_cfp_units.py::test_get_field_label_branches'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U248 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
