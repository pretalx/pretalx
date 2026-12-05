# Chạy lại các test case hộp trắng của U160 (Button.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U160.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U160_Button___init.py::test_button_init_with_custom_arguments_and_none_icon' `
    'Unit/bo_test_c2/test_U160_Button___init.py::test_button_init_uses_defaults'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U160 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
