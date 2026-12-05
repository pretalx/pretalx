# Chạy lại các test case hộp trắng của U148 (SpeakerView.get_context_data) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U148.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U148_SpeakerView_get_context_data.py::test_speaker_view_get_context_data_classifies_answers_and_sets_avatar'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U148 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
