# Chạy lại các test case hộp trắng của U382 (SpeakerProfileForm.clean_locale) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U382.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U382_SpeakerProfileForm_clean_locale.py::test_speaker_profile_form_clean_locale[-None]' `
    'Unit/bo_test_c2/test_U382_SpeakerProfileForm_clean_locale.py::test_speaker_profile_form_clean_locale[de-de]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U382 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
