# Chạy lại các test case hộp trắng của U075 (log_initial) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U075.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_text_console_units.py::test_log_initial_with_plugins_and_debug_and_non_root' `
    'Unit/whitebox/test_common_text_console_units.py::test_log_initial_skips_when_config_files_missing'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U075 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
