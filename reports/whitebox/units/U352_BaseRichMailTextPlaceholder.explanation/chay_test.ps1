# Chạy lại các test case hộp trắng của U352 (BaseRichMailTextPlaceholder.explanation) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U352.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U352_BaseRichMailTextPlaceholder_explanation.py::test_base_rich_mail_text_placeholder_explanation[None-]' `
    'Unit/bo_test_c2/test_U352_BaseRichMailTextPlaceholder_explanation.py::test_base_rich_mail_text_placeholder_explanation[Speaker display name-Speaker display name]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U352 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
