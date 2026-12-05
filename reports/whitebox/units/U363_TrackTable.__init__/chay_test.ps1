# Chạy lại các test case hộp trắng của U363 (TrackTable.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U363.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U363_TrackTable___init.py::test_track_table_init_attendee_signup_exclude[False-expected_excluded1]' `
    'Unit/bo_test_c2/test_U363_TrackTable___init.py::test_track_table_init_attendee_signup_exclude[True-expected_excluded0]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U363 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
