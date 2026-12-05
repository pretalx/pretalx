# Chạy lại các test case hộp trắng của U046 (Command.handle) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U046.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_cmd_shell_units.py::test_handle_interactive_ipython_style_and_cleanup' `
    'Unit/whitebox/test_common_cmd_shell_units.py::test_handle_unsafe_disable_scopes_and_print_sql' `
    'Unit/whitebox/test_common_cmd_shell_units.py::test_handle_interactive_python_interface_and_missing_startup_file' `
    'Unit/whitebox/test_common_cmd_shell_units.py::test_handle_missing_event_flag_exits' `
    'Unit/whitebox/test_common_cmd_shell_units.py::test_handle_skips_startup_when_no_startup_is_true' `
    'Unit/whitebox/test_common_cmd_shell_units.py::test_handle_unknown_event_exits'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U046 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
