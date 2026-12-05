# Chạy lại các test case hộp trắng của U028 (get_talk_warnings) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U028.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_schedule_domain_warnings_units.py::test_get_talk_warnings_room_and_speaker_paths_with_bulk_maps' `
    'Unit/whitebox/test_schedule_domain_warnings_units.py::test_get_talk_warnings_no_warnings_when_available_and_no_overlaps' `
    'Unit/whitebox/test_schedule_domain_warnings_units.py::test_get_talk_warnings_uses_db_overlap_queries_when_maps_not_provided' `
    'Unit/whitebox/test_schedule_domain_warnings_units.py::test_get_talk_warnings_returns_empty_for_incomplete_talk[overrides0]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U028 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
