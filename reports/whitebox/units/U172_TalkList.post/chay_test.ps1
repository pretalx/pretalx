# Chạy lại các test case hộp trắng của U172 (TalkList.post) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U172.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_views_schedule_units.py::test_talk_list_post_creates_slot_with_dict_room_and_explicit_times' `
    'Unit/whitebox/test_orga_views_schedule_units.py::test_talk_list_post_returns_400_when_room_unavailable[payload0]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U172 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
