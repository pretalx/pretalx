# Chạy lại các test case hộp trắng của U301 (SpeakerAvailabilityForm.save) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U301.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_person_forms_profile_units.py::test_speaker_availability_form_save_persists_availabilities' `
    'Unit/whitebox/test_person_forms_profile_units.py::test_speaker_availability_form_save_returns_none_when_uncleaned_or_missing_field'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U301 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
