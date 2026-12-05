# Chạy lại các test case hộp trắng của U318 (ScheduleViewSet.release) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U318.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U318_ScheduleViewSet_release.py::test_schedule_release_raises_validation_error_on_release_error'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U318 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
