# Chạy lại các test case hộp trắng của U061 (RequestRequire.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U061.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U061_RequestRequire___init.py::test_request_require_init_handles_max_only_no_limits_and_no_tags_field' `
    'Unit/bo_test_c2/test_U061_RequestRequire___init.py::test_request_require_init_configures_visibility_lengths_and_tags'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U061 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
