# Chạy lại các test case hộp trắng của U341 (render_markdown_plaintext) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U341.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U341_render_markdown_plaintext.py::test_render_markdown_plaintext_empty_returns_empty_string[None]' `
    'Unit/bo_test_c2/test_U341_render_markdown_plaintext.py::test_render_markdown_plaintext_strips_tags_and_whitespace'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U341 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
