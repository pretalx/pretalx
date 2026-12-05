# Chạy lại các test case hộp trắng của U260 (QuestionViewSet.icon) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U260.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_api_views_question_units.py::test_question_icon_returns_404_when_hidden_or_unknown[False-bsky]' `
    'Unit/whitebox/test_api_views_question_units.py::test_question_icon_returns_svg_for_known_icon'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U260 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
