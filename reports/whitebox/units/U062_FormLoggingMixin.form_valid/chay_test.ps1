# Chạy lại các test case hộp trắng của U062 (FormLoggingMixin.form_valid) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U062.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U062_FormLoggingMixin_form_valid.py::test_form_logging_mixin_form_valid_logs_old_and_new_data_with_super' `
    'Unit/bo_test_c2/test_U062_FormLoggingMixin_form_valid.py::test_form_logging_mixin_form_valid_logs_without_instance_data' `
    'Unit/bo_test_c2/test_U062_FormLoggingMixin_form_valid.py::test_form_logging_mixin_form_valid_skip_logging_with_super' `
    'Unit/bo_test_c2/test_U062_FormLoggingMixin_form_valid.py::test_form_logging_mixin_form_valid_without_super_without_message_and_no_log' `
    'Unit/bo_test_c2/test_U062_FormLoggingMixin_form_valid.py::test_form_logging_mixin_form_valid_skip_logging_without_super'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U062 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
