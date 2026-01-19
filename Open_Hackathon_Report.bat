@echo off
REM AGIS Hackathon Report - Quick Launch Script
REM Opens the main hackathon report in default web browser

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║                                                            ║
echo ║        AGIS Hackathon Report - Opening Report...          ║
echo ║                                                            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Get the directory where this script is located
cd /d "%~dp0hackathon_report"

REM Check if the HTML file exists
if exist "AGIS_Hackathon_Report.html" (
    echo [✓] Found: AGIS_Hackathon_Report.html
    echo.
    echo Opening report in default web browser...
    echo.
    
    REM Open the HTML file in default browser
    start "" "AGIS_Hackathon_Report.html"
    
    echo [✓] Report opened successfully!
    echo.
    echo ═════════════════════════════════════════════════════════════
    echo.
    echo 📊 REPORT CONTENTS:
    echo   • Executive Summary with Key Statistics
    echo   • 7 Core Innovations (Detailed Explanations)
    echo   • 10 Professional Data Visualizations
    echo   • Key Insights & Findings
    echo   • Technical Architecture Guide
    echo   • Deployment & Operations Guide
    echo   • Governance Recommendations
    echo.
    echo 📁 Additional Files in hackathon_report\ folder:
    echo   • README.md - Package overview
    echo   • SUBMISSION_SUMMARY.txt - Executive summary
    echo   • PRESENTATION_OUTLINE.md - 16-slide presentation
    echo   • FILE_MANIFEST.txt - Complete file listing
    echo   • 10 PNG chart files (300 DPI, print-ready)
    echo.
    echo ═════════════════════════════════════════════════════════════
    echo.
    echo ✨ Hackathon submission package is READY!
    echo.
    
) else (
    echo [✗] ERROR: AGIS_Hackathon_Report.html not found!
    echo.
    echo Please make sure you're running this script from the d:\uidai\ directory
    echo where the hackathon_report folder is located.
    echo.
    pause
)
