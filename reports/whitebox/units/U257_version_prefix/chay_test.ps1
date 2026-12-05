# Chạy lại các test case hộp trắng của U257 (version_prefix) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U257.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U257_version_prefix.py::test_version_prefix_branches[-current_schedule1-2.0]' `
    'Unit/bo_test_c2/test_U257_version_prefix.py::test_version_prefix_branches[1.5-current_schedule2-1.5]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U257 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
