# Chạy lại các test case hộp trắng của U007 (form_media) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U007.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/whitebox/test_common_tt_form_media_units.py::test_form_media_collects_formsets_forms_media_and_lists' `
    'Unit/whitebox/test_common_tt_form_media_units.py::test_form_media_table_media_with_filterset_config_export_and_extras' `
    'Unit/whitebox/test_common_tt_form_media_units.py::test_form_media_table_media_without_table_or_optional_features' `
    'Unit/whitebox/test_common_tt_form_media_units.py::test_form_media_is_noop_when_already_rendered'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U007 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
