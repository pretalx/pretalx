# Chạy kiểm thử tái lập cho V2-031 (JSONSerializer.format_value)
$ErrorActionPreference = 'Stop'
$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$py = Join-Path $root '.venv\Scripts\python.exe'
Push-Location (Join-Path $root 'kiemthu_tests')
try {
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_phan_hoach/test_V2_031_JSONSerializer_format_value.py -v --no-cov
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_bien/test_V2_031_JSONSerializer_format_value.py -v --no-cov
    $env:COVERAGE_FILE = '..\.wb_cache\.coverage_V2_031'
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_c2/test_V2_031_JSONSerializer_format_value.py -v --cov=pretalx --cov-branch --cov-fail-under=0 --cov-report=term
    & $py ..\tools\check_unitv2_c2.py ..\.wb_cache\.coverage_V2_031 --unit V2-031
} finally {
    Pop-Location
}
