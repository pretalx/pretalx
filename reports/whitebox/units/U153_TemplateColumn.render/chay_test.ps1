# Chạy lại các test case hộp trắng của U153 (TemplateColumn.render) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U153.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U153_TemplateColumn_render.py::test_template_column_render_inline_template_with_dict_context_and_callable' `
    'Unit/bo_test_c2/test_U153_TemplateColumn_render.py::test_template_column_render_cached_template_and_empty_placeholder'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U153 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
