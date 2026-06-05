param(
    [string]$Path = ""
)

$ErrorActionPreference = "Continue"
$OriginalOutputEncodingName = $OutputEncoding.EncodingName
$OriginalConsoleOutputEncodingName = [Console]::OutputEncoding.EncodingName
$Utf8NoBom = New-Object System.Text.UTF8Encoding($false)
[Console]::OutputEncoding = $Utf8NoBom
$OutputEncoding = $Utf8NoBom

function Run-External {
    param([string]$FilePath, [string[]]$Arguments)
    try {
        $output = & $FilePath @Arguments 2>&1
        $text = ($output | Out-String).Trim()
        if (-not $text -and $LASTEXITCODE -ne 0) {
            return "exit code $LASTEXITCODE with no output"
        }
        return $text
    } catch {
        return "unavailable: $($_.Exception.Message)"
    }
}

function Get-PythonEncoding {
    $python = $null
    foreach ($candidate in @("python.exe", "python", "py.exe", "py")) {
        $command = Get-Command $candidate -ErrorAction SilentlyContinue
        if ($command) {
            $python = $candidate
            break
        }
    }
    if (-not $python) {
        return "unavailable: python command not found"
    }

    $tmp = [System.IO.Path]::Combine([System.IO.Path]::GetTempPath(), "wincn-python-encoding-$([System.Guid]::NewGuid().ToString('N')).py")
    $code = @"
import locale
import sys
print(sys.getdefaultencoding())
print(locale.getpreferredencoding(False))
print(sys.stdout.encoding)
"@
    try {
        [System.IO.File]::WriteAllText($tmp, $code, [System.Text.Encoding]::ASCII)
        if ($python -like "py*") {
            return (Run-External -FilePath $python -Arguments @("-3", $tmp))
        }
        return (Run-External -FilePath $python -Arguments @($tmp))
    } finally {
        if (Test-Path -LiteralPath $tmp) {
            Remove-Item -LiteralPath $tmp -Force
        }
    }
}

$info = [ordered]@{
    timestamp = (Get-Date).ToString("s")
    currentDirectory = (Get-Location).Path
    inputPath = $Path
    inputPathExists = $(if ($Path) { Test-Path -LiteralPath $Path } else { $null })
    resolvedInputPath = $(if ($Path -and (Test-Path -LiteralPath $Path)) { (Resolve-Path -LiteralPath $Path).Path } else { $null })
    psVersion = $PSVersionTable.PSVersion.ToString()
    psEdition = $PSVersionTable.PSEdition
    originalOutputEncoding = $OriginalOutputEncodingName
    originalConsoleOutputEncoding = $OriginalConsoleOutputEncodingName
    scriptOutputEncoding = $OutputEncoding.EncodingName
    scriptConsoleOutputEncoding = [Console]::OutputEncoding.EncodingName
    culture = [System.Globalization.CultureInfo]::CurrentCulture.Name
    uiCulture = [System.Globalization.CultureInfo]::CurrentUICulture.Name
    chcp = (Run-External -FilePath "cmd.exe" -Arguments @("/c", "chcp"))
    gitQuotepath = (Run-External -FilePath "git.exe" -Arguments @("config", "--get", "core.quotepath"))
    pythonEncoding = (Get-PythonEncoding)
    nodeVersion = (Run-External -FilePath "node.exe" -Arguments @("--version"))
}

$info | ConvertTo-Json -Depth 4
