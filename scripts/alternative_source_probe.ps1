# E-CAR INTEL - Alternative source connectivity and policy probe
# Run from Windows PowerShell 5.1 or PowerShell 7.
# This script only checks public homepage/robots/policy URLs. It does not extract listings.

$ErrorActionPreference = "Continue"

$sources = @(
    @{
        Name = "EthioDrive"
        Urls = @(
            "https://ethiodrive.com/",
            "https://ethiodrive.com/robots.txt",
            "https://ethiodrive.com/privacy"
        )
    },
    @{
        Name = "CarGebeya"
        Urls = @(
            "https://www.cargebeya.com/",
            "https://www.cargebeya.com/robots.txt",
            "https://www.cargebeya.com/en/p/conditions",
            "https://www.cargebeya.com/en/p/privacy-policy"
        )
    },
    @{
        Name = "Ethiocar"
        Urls = @(
            "https://ethiocar.net/",
            "https://ethiocar.net/robots.txt",
            "https://ethiocar.net/privacy",
            "https://ethiocar.net/faqs"
        )
    }
)

$results = foreach ($source in $sources) {
    Write-Host "`n=== $($source.Name) ===" -ForegroundColor Cyan

    foreach ($url in $source.Urls) {
        try {
            $response = Invoke-WebRequest -Uri $url -Method Get -TimeoutSec 20 -MaximumRedirection 5 -Headers @{
                "User-Agent" = "E-Car-Intel-Academic-Research/1.0 (source-policy-and-connectivity-check)"
            }

            $text = [string]$response.Content
            $title = ""
            if ($text -match "(?is)<title[^>]*>(.*?)</title>") {
                $title = ($Matches[1] -replace "\s+", " ").Trim()
            }

            [pscustomobject]@{
                Source = $source.Name
                URL = $url
                Status = [int]$response.StatusCode
                FinalURL = $response.BaseResponse.ResponseUri.AbsoluteUri
                ContentType = [string]$response.Headers["Content-Type"]
                Bytes = [Text.Encoding]::UTF8.GetByteCount($text)
                Title = $title
                Error = ""
            }
        }
        catch {
            $status = ""
            if ($_.Exception.Response -and $_.Exception.Response.StatusCode) {
                $status = [int]$_.Exception.Response.StatusCode
            }

            [pscustomobject]@{
                Source = $source.Name
                URL = $url
                Status = $status
                FinalURL = ""
                ContentType = ""
                Bytes = 0
                Title = ""
                Error = $_.Exception.Message
            }
        }
    }
}

$results | Format-Table -AutoSize -Wrap

$reportPath = Join-Path (Get-Location) "alternative_source_probe.csv"
$results | Export-Csv -Path $reportPath -NoTypeInformation -Encoding UTF8
Write-Host "`nSaved report: $reportPath" -ForegroundColor Green
Write-Host "This probe does not establish permission to scrape. Review each site's terms and robots.txt before collection." -ForegroundColor Yellow
