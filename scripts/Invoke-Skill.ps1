<#
.SYNOPSIS
PowerShell runner for standalone skill repository mfg-fire-safety-pccc-facility.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mfg-fire-safety-pccc-facility'
)

$ErrorActionPreference = 'Stop'
$SkillId = '288'
$SkillSlug = 'mfg-fire-safety-pccc-facility'
$RepoUrl = 'https://github.com/vbc-official/mfg-fire-safety-pccc-facility.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin pháp lý và quy mô cơ sở'; Detail = 'Diện tích nhà xưởng/kho, số tầng, ngành nghề sản xuất, hồ sơ thẩm duyệt thiết kế và văn bản nghiệm thu về PCCC (nếu thuộc diện).' },
    @{ Field = 'Bản vẽ mặt bằng và lối thoát nạn'; Detail = 'Vị trí các cửa thoát hiểm, cầu thang, đèn Exit, đèn chiếu sáng sự cố, điểm tập kết an toàn bên ngoài.' },
    @{ Field = 'Danh mục phương tiện PCCC hiện có'; Detail = 'Số lượng bình chữa cháy xách tay (bột, CO2), họng nước vách tường, hệ thống Sprinkler, tủ báo cháy trung tâm, máy bơm chữa cháy.' },
    @{ Field = 'Danh sách Đội PCCC cơ sở'; Detail = 'Quyết định thành lập đội PCCC cơ sở và danh sách nhân sự đã được huấn luyện nghiệp vụ PCCC.' }
)
$Checklist = @(
    'Bộ hồ sơ pháp lý PCCC & CNCH (Nội quy, Quyết định thành lập Đội PCCC, Bảo hiểm cháy nổ bắt buộc, Hồ sơ thẩm duyệt/nghiệm thu nếu có).',
    'Phương án chữa cháy và Phương án cứu nạn cứu hộ cơ sở kèm sơ đồ thoát nạn dán tại các khu vực xưởng.',
    'Bảng kiểm tra bình chữa cháy, máy bơm, hệ thống báo cháy hàng tháng và Nhật ký chạy thử bơm định kỳ.',
    'Biên bản, hình ảnh diễn tập PCCC & thoát nạn hằng năm và Quy trình cấp phép hàn cắt (Hot Work Permit).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Hoàn thiện hồ sơ Phòng cháy chữa cháy (PCCC) và phương án thoát nạn cơ sở'
            Category = 'Sản xuất, Chất lượng, ISO & An toàn'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
