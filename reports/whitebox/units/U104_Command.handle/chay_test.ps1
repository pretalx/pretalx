# Chạy lại các test case hộp trắng của U104 (Command.handle) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U104.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_cmd_init_units.py::test_handle_non_interactive_validation_error_exits' `
    'Unit/whitebox/test_common_cmd_init_units.py::test_handle_interactive_retries_validation_error_and_succeeds' `
    'Unit/whitebox/test_common_cmd_init_units.py::test_handle_non_interactive_missing_env_var_exits'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U104 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
