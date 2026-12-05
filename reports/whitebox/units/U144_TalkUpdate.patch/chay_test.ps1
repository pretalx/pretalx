# Chạy lại các test case hộp trắng của U144 (TalkUpdate.patch) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U144.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_views_schedule_units.py::test_talk_update_patch_moves_break_skips_empty_description' `
    'Unit/whitebox/test_orga_views_schedule_units.py::test_talk_update_patch_moves_break_updates_nonempty_description' `
    'Unit/whitebox/test_orga_views_schedule_units.py::test_talk_update_patch_moves_submission_without_touching_description' `
    'Unit/whitebox/test_orga_views_schedule_units.py::test_talk_update_patch_returns_400_when_room_missing' `
    'Unit/whitebox/test_orga_views_schedule_units.py::test_talk_update_patch_unschedules_when_start_missing'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U144 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
