# Chạy lại các test case hộp trắng của U319 (SpeakerViewSet.can_change_submissions) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U319.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U319_SpeakerViewSet_can_change_submissions.py::test_speaker_can_change_submissions[False-True-None]' `
    'Unit/bo_test_c2/test_U319_SpeakerViewSet_can_change_submissions.py::test_speaker_can_change_submissions[True-False-False]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U319 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
