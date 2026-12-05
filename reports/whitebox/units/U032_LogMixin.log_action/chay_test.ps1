# Chạy lại các test case hộp trắng của U032 (LogMixin.log_action) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U032.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U032_LogMixin_log_action.py::test_log_action_creates_log_with_changes_when_data_is_none' `
    'Unit/bo_test_c2/test_U032_LogMixin_log_action.py::test_log_action_merges_changes_into_existing_data_and_masks_sensitive_keys' `
    'Unit/bo_test_c2/test_U032_LogMixin_log_action.py::test_log_action_raises_type_error_for_non_dict_data' `
    'Unit/bo_test_c2/test_U032_LogMixin_log_action.py::test_log_action_returns_early_for_relative_action_without_prefix' `
    'Unit/bo_test_c2/test_U032_LogMixin_log_action.py::test_log_action_returns_early_when_diff_has_no_changes_and_no_data' `
    'Unit/bo_test_c2/test_U032_LogMixin_log_action.py::test_log_action_returns_early_when_unsaved_or_non_int_pk[False-None]' `
    'Unit/bo_test_c2/test_U032_LogMixin_log_action.py::test_log_action_with_empty_changes_and_truthy_data_skips_changes_key' `
    'Unit/bo_test_c2/test_U032_LogMixin_log_action.py::test_log_action_without_data_or_diff_creates_log_with_none_data'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U032 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
