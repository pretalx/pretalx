# Chạy lại các test case hộp trắng của U191 (create_speaker_profile) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U191.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U191_create_speaker_profile.py::test_create_speaker_profile_requires_email_or_name' `
    'Unit/bo_test_c2/test_U191_create_speaker_profile.py::test_create_speaker_profile_saves_and_logs'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U191 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
