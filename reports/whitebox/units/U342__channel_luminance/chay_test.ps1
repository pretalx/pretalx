# Chạy lại các test case hộp trắng của U342 (_channel_luminance) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U342.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U342_channel_luminance.py::test_channel_luminance[0.0-0.0]' `
    'Unit/bo_test_c2/test_U342_channel_luminance.py::test_channel_luminance[0.5-0.21404114048223255]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U342 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
