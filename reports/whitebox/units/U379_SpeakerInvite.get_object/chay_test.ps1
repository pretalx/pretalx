# Chạy lại các test case hộp trắng của U379 (SpeakerInvite.get_object) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U379.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_orga_views_speaker_units.py::test_speaker_invite_get_object_raises_404_when_user_exists' `
    'Unit/whitebox/test_orga_views_speaker_units.py::test_speaker_invite_get_object_returns_speaker_without_user'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U379 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
