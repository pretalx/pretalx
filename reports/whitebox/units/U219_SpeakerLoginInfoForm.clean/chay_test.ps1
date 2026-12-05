# Chạy lại các test case hộp trắng của U219 (SpeakerLoginInfoForm.clean) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U219.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U219_SpeakerLoginInfoForm_clean.py::test_speaker_login_info_form_clean[changed_data0-cleaned0-existing_errors0-False]' `
    'Unit/bo_test_c2/test_U219_SpeakerLoginInfoForm_clean.py::test_speaker_login_info_form_clean[changed_data3-cleaned3-existing_errors3-True]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U219 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
