# Chạy lại các test case hộp trắng của U001 (SpeakerProfileForm.__init__) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U001.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U001_SpeakerProfileForm___init.py::test_speaker_profile_form_init_orga_locale_fallback_and_empty_suggestions' `
    'Unit/bo_test_c2/test_U001_SpeakerProfileForm___init.py::test_speaker_profile_form_init_orga_with_locale_email_and_field_configuration' `
    'Unit/bo_test_c2/test_U001_SpeakerProfileForm___init.py::test_speaker_profile_form_init_without_email_or_locale_and_with_suggestions' `
    'Unit/bo_test_c2/test_U001_SpeakerProfileForm___init.py::test_speaker_profile_form_init_without_instance_or_event_and_with_existing_email_help' `
    'Unit/bo_test_c2/test_U001_SpeakerProfileForm___init.py::test_speaker_profile_form_init_resets_invalid_availabilities_on_bound_form'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U001 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
