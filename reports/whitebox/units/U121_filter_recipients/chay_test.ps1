# Chạy lại các test case hộp trắng của U121 (filter_recipients) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U121.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U121_filter_recipients.py::test_filter_recipients_handles_str_empties_and_debug_modes'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U121 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
