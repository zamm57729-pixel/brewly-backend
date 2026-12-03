# Memperbarui field daftar isi dan nomor halaman pada dokumen SRS memakai Word.
# Word dipakai karena nomor halaman baru diketahui setelah dokumen ditata.
#
# Jalankan:  powershell -NoProfile -ExecutionPolicy Bypass -File update_toc.ps1

$ErrorActionPreference = "Stop"

$docx = "C:\src\brewly-backend\docs\srs\Brewly_SRS.docx"
$pdf  = "C:\src\brewly-backend\docs\srs\Brewly_SRS-preview.pdf"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($docx, $false, $false)

    # Perbarui seluruh field (TOC, nomor halaman) lalu tata ulang dokumen.
    $doc.Fields.Update() | Out-Null
    foreach ($toc in $doc.TablesOfContents) { $toc.Update() | Out-Null }
    $doc.Repaginate()

    $halaman = $doc.ComputeStatistics(2)   # 2 = wdStatisticPages
    $kata    = $doc.ComputeStatistics(0)   # 0 = wdStatisticWords

    $doc.Save()

    # Simpan salinan PDF untuk pemeriksaan tata letak.
    $doc.ExportAsFixedFormat($pdf, 17)     # 17 = wdExportFormatPDF

    Write-Output "HALAMAN=$halaman"
    Write-Output "KATA=$kata"
    Write-Output "SIMPAN=OK"

    $doc.Close($false)
}
catch {
    Write-Output ("GAGAL: " + $_.Exception.Message)
    exit 1
}
finally {
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
}
