# Chạy lại các test case hộp trắng của U204 (I18nLabelMixin.id_for_label) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U204.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U204_I18nLabelMixin_id_for_label.py::test_i18n_label_mixin_id_for_label[locales0-enabled_locales0-id_title-]' `
    'Unit/bo_test_c2/test_U204_I18nLabelMixin_id_for_label.py::test_i18n_label_mixin_id_for_label[locales3-enabled_locales3-id_title-id_title_1]'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U204 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
