# Discord Image Scraper - Organized Project

## 📁 Project Structure

### Main Directory (Essential Files Only)
```
Discord_Image_Scraper/
├── discord_scraper.py          # Main scraper script
├── requirements.txt             # Python dependencies  
├── sample_prompts.csv          # Example CSV with prompts
├── run_scraper.bat             # Windows batch file for easy execution
├── README.md                   # Main documentation
├── QUICK_START.md              # Quick start guide
└── .gitignore                  # Git ignore rules
```

### Tests Directory (All Testing & Debug Files)
```
tests/
├── README.md                   # Tests documentation
├── test_installation.py        # Installation verification
├── test_chromedriver.py        # ChromeDriver testing
├── test_button.py              # Button finding tests
├── test_server_click.py        # Server navigation tests
├── test_imagine.py             # /imagine command tests
├── test_image_download.py      # Image downloading tests
├── test_timing.py              # Timing tests
├── debug_scraper.py            # Comprehensive debugging
└── troubleshoot_chromedriver.py # ChromeDriver diagnostics
```

## 🚀 Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Test installation:**
   ```bash
   python tests/test_installation.py
   ```

3. **Run the scraper:**
   ```bash
   python discord_scraper.py sample_prompts.csv
   ```

## 🧪 Testing

All test files are organized in the `tests/` directory. Run individual tests to debug specific issues:

- `python tests/test_chromedriver.py` - Test ChromeDriver
- `python tests/test_button.py` - Test Discord button finding
- `python tests/debug_scraper.py` - Full debugging with screenshots

## 📋 Features

- ✅ Automated Discord login
- ✅ `/imagine` command support
- ✅ Image generation with proper timing
- ✅ Variation button clicking (U1, U2, U3, U4)
- ✅ High-quality image downloading
- ✅ Organized folder structure
- ✅ Comprehensive testing suite

The project is now clean and organized with only essential files in the main directory and all testing/debugging tools properly organized in the `tests/` folder.
