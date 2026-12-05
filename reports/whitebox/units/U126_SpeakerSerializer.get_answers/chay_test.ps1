# Chạy lại các test case hộp trắng của U126 (SpeakerSerializer.get_answers) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U126.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U126_SpeakerSerializer_get_answers.py::test_speaker_serializer_get_answers_filters_sorts_and_returns_pks' `
    'Unit/bo_test_c2/test_U126_SpeakerSerializer_get_answers.py::test_speaker_serializer_get_answers_returns_empty_without_questions' `
    'Unit/bo_test_c2/test_U126_SpeakerSerializer_get_answers.py::test_speaker_serializer_get_answers_uses_expanded_serializer'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U126 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
