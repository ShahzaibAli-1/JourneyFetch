@echo off
echo Discord Image Scraper
echo ====================
echo.
echo Make sure you have:
echo 1. Chrome browser installed
echo 2. Your CSV file ready
echo 3. Discord credentials configured
echo.
echo Usage: run_scraper.bat your_file.csv
echo.
if "%1"=="" (
    echo No CSV file specified. Using sample_prompts.csv
    python discord_scraper.py sample_prompts.csv
) else (
    echo Using CSV file: %1
    python discord_scraper.py %1
)
echo.
echo Scraper completed. Press any key to exit.
pause
