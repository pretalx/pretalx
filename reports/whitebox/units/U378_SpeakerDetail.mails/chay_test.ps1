# Chạy lại các test case hộp trắng của U378 (SpeakerDetail.mails) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U378.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U378_SpeakerDetail_mails.py::test_speaker_detail_mails_filters_sent_mails_when_history_visible' `
    'Unit/bo_test_c2/test_U378_SpeakerDetail_mails.py::test_speaker_detail_mails_returns_empty_when_history_hidden'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U378 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
