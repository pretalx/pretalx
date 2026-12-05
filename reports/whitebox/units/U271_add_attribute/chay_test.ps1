# Chạy lại các test case hộp trắng của U271 (add_attribute) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U271.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_forms_widgets_units.py::test_add_attribute_creates_dict_and_handles_missing_none_and_existing'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U271 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
