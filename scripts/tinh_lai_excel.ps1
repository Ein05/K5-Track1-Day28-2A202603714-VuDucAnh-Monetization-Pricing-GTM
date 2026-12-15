# Tinh lai workbook bang Excel that; khong tu dien cached values.
$ErrorActionPreference = 'Stop'
$workbookPath = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\ngay-28\3-cost-price.xlsx'))
$excel = $null
$workbook = $null
try {
    Write-Output 'Starting Excel to recalculate the lab workbook...'
    $excel = New-Object -ComObject Excel.Application
    $excel.Visible = $false
    $excel.DisplayAlerts = $false
    $excel.AskToUpdateLinks = $false
    $excel.AutomationSecurity = 3
    $workbook = $excel.Workbooks.Open($workbookPath, 0, $false)
    $excel.CalculateFullRebuild()
    $workbook.Save()
    Write-Output ('Calculated and saved: ' + $workbookPath)
} finally {
    if ($null -ne $workbook) {
        $workbook.Close($false)
        [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($workbook) | Out-Null
    }
    if ($null -ne $excel) {
        $excel.Quit()
        [System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($excel) | Out-Null
    }
    [GC]::Collect()
    [GC]::WaitForPendingFinalizers()
}
