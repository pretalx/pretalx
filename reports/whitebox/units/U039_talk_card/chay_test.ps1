# Chạy lại các test case hộp trắng của U039 (talk_card) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U039.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U039_talk_card.py::test_talk_card_adds_spacing_on_tall_card_with_speaker' `
    'Unit/bo_test_c2/test_U039_talk_card.py::test_talk_card_without_submission' `
    'Unit/bo_test_c2/test_U039_talk_card.py::test_talk_card_joins_speaker_and_locale_when_card_is_short' `
    'Unit/bo_test_c2/test_U039_talk_card.py::test_talk_card_truncates_title_and_speaker' `
    'Unit/bo_test_c2/test_U039_talk_card.py::test_talk_card_without_speaker_still_shows_locale'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U039 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
