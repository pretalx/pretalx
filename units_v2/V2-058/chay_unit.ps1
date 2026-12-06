# Chạy kiểm thử tái lập cho V2-058 (CSVSerializer.format_value)
$ErrorActionPreference = 'Stop'
$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$py = Join-Path $root '.venv\Scripts\python.exe'
Push-Location (Join-Path $root 'kiemthu_tests')
try {
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_hop_den/test_V2_058_CSVSerializer_format_value.py -v --no-cov
    $env:COVERAGE_FILE = '..\.wb_cache\.coverage_V2_058'
    & $py -m pytest -c pytest.ini Unit_v2/bo_test_c2/test_V2_058_CSVSerializer_format_value.py -v --cov=pretalx --cov-branch --cov-context=test --cov-fail-under=0 --cov-report=term --cov-report=html:..\units_v2\V2-058\c2_html
    & $py ..\tools\check_unitv2_c2.py ..\.wb_cache\.coverage_V2_058 --unit V2-058
} finally {
    Pop-Location
}
