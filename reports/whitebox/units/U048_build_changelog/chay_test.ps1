# Chạy lại các test case hộp trắng của U048 (build_changelog) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U048.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U048_build_changelog.py::test_build_changelog_hydrates_schedules_without_limit' `
    'Unit/bo_test_c2/test_U048_build_changelog.py::test_build_changelog_applies_limit_while_keeping_previous_schedule' `
    'Unit/bo_test_c2/test_U048_build_changelog.py::test_build_changelog_returns_empty_when_no_schedules'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U048 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
