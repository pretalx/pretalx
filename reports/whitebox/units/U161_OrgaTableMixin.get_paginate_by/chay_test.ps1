# Chạy lại các test case hộp trắng của U161 (OrgaTableMixin.get_paginate_by) và đo C2 cho riêng unit này.
$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..\..")).Path
$py = Join-Path $root ".venv\Scripts\python.exe"
$data = Join-Path $env:TEMP "wb_U161.coverage"
$env:COVERAGE_FILE = $data
Push-Location (Join-Path $root "kiemthu_tests")
try {
    & $py -m pytest -q --cov=pretalx --cov-config=../pyproject.toml --cov-branch --cov-report= --cov-fail-under=0 `
    'Unit/bo_test_c2/test_U161_OrgaTableMixin_get_paginate_by.py::test_orga_table_mixin_get_paginate_by_falls_back_to_paginate_by_and_default' `
    'Unit/bo_test_c2/test_U161_OrgaTableMixin_get_paginate_by.py::test_orga_table_mixin_get_paginate_by_prefers_requested_size_over_saved' `
    'Unit/bo_test_c2/test_U161_OrgaTableMixin_get_paginate_by.py::test_orga_table_mixin_get_paginate_by_returns_none_when_table_class_without_saved_size'
    & $py (Join-Path $root "tools\whitebox\wb_check_unit.py") U161 $data
} finally {
    Pop-Location
    Remove-Item Env:COVERAGE_FILE
}
