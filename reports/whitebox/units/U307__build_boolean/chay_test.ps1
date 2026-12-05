# Chạy lại các test case hộp trắng của U307 (_build_boolean) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U307.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U307_build_boolean.py::test_build_boolean_sets_required_attr_and_initial[False---False-None]' `
    'Unit/bo_test_c2/test_U307_build_boolean.py::test_build_boolean_sets_required_attr_and_initial[True-True--True-required]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U307 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
