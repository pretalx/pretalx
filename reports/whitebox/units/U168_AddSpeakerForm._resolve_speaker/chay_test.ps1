# Chạy lại các test case hộp trắng của U168 (AddSpeakerForm._resolve_speaker) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U168.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U168_AddSpeakerForm__resolve_speaker.py::test_add_speaker_form_resolve_speaker_creates_new_profile' `
    'Unit/bo_test_c2/test_U168_AddSpeakerForm__resolve_speaker.py::test_add_speaker_form_resolve_speaker_returns_existing_by_email' `
    'Unit/bo_test_c2/test_U168_AddSpeakerForm__resolve_speaker.py::test_add_speaker_form_resolve_speaker_returns_selected_profile'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U168 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
