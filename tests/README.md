# Tests Directory

This directory contains all testing and debugging scripts for the Discord Image Scraper.

## Test Files

### Core Tests
- **`test_installation.py`** - Tests if all required packages are installed correctly
- **`test_chromedriver.py`** - Tests ChromeDriver setup and basic functionality
- **`test_timing.py`** - Tests timing intervals for image generation

### Discord-Specific Tests
- **`test_button.py`** - Tests finding and clicking the "Find or start a conversation" button
- **`test_server_click.py`** - Tests clicking on Discord servers
- **`test_imagine.py`** - Tests the `/imagine` command functionality
- **`test_image_download.py`** - Tests image downloading functionality

### Debug Tools
- **`debug_scraper.py`** - Comprehensive debugging tool with screenshots
- **`troubleshoot_chromedriver.py`** - ChromeDriver troubleshooting and diagnostics

## Usage

Run individual tests to verify specific functionality:

```bash
# Test installation
python tests/test_installation.py

# Test ChromeDriver
python tests/test_chromedriver.py

# Test Discord button finding
python tests/test_button.py

# Test server navigation
python tests/test_server_click.py

# Test /imagine command
python tests/test_imagine.py

# Test image downloading
python tests/test_image_download.py

# Debug server navigation
python tests/debug_scraper.py

# Troubleshoot ChromeDriver issues
python tests/troubleshoot_chromedriver.py
```

## Notes

- All test files use the same Discord credentials as the main scraper
- Tests are designed to be run individually for debugging specific issues
- Some tests keep the browser open for manual inspection
- Screenshots are saved in the main directory for debugging purposes
