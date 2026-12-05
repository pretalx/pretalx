# Chạy lại các test case hộp trắng của U128 (CfPFlow.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U128.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U128_CfPFlow___init.py::test_cfp_flow_init_links_default_and_signal_steps_and_logs_errors'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U128 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
