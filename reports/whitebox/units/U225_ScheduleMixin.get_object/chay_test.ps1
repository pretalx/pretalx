# Chạy lại các test case hộp trắng của U225 (ScheduleMixin.get_object) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U225.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U225_ScheduleMixin_get_object.py::test_schedule_mixin_get_object_falls_back_when_version_not_found' `
    'Unit/bo_test_c2/test_U225_ScheduleMixin_get_object.py::test_schedule_mixin_get_object_returns_none_without_version_or_current'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U225 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
