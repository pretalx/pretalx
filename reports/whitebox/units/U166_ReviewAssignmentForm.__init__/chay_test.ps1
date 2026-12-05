# Chạy lại các test case hộp trắng của U166 (ReviewAssignmentForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U166.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U166_ReviewAssignmentForm___init.py::test_review_assignment_form_init_uses_event_defaults_and_groups_teams'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U166 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
