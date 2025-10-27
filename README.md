# Discord Image Scraper

This tool automates the process of logging into Discord, sending prompts to generate images, and downloading the generated images with their variations.

## Features

- Automatically logs into Discord using provided credentials
- Reads prompts from CSV files
- Sends `/imagine` command followed by prompts to the abc testing server
- Waits 20 seconds after sending `/imagine` command for image generation to start
- Waits up to 10 minutes for image generation to complete
- Shows progress updates every 30 seconds
- Waits 15 seconds after clicking variation buttons
- Waits 30 seconds between prompts
- Clicks U1, U2, U3, U4 buttons to separate image variations
- Downloads all generated images to organized folders

## Project Structure

```
Discord_Image_Scraper/
├── discord_scraper.py          # Main scraper script
├── requirements.txt             # Python dependencies
├── sample_prompts.csv          # Example CSV with prompts
├── run_scraper.bat             # Windows batch file for easy execution
├── README.md                   # This file
├── QUICK_START.md              # Quick start guide
├── .gitignore                  # Git ignore rules
└── tests/                      # Testing and debugging scripts
    ├── README.md               # Tests documentation
    ├── test_installation.py    # Installation verification
    ├── test_chromedriver.py    # ChromeDriver testing
    ├── test_button.py          # Button finding tests
    ├── test_server_click.py   # Server navigation tests
    ├── test_imagine.py         # /imagine command tests
    ├── test_image_download.py # Image downloading tests
    ├── debug_scraper.py       # Comprehensive debugging
    └── troubleshoot_chromedriver.py # ChromeDriver diagnostics
```

## Setup

1. **Join the Midjourney Discord Server**
2. **Configure Environment Variables**
   - Create a `.env` file in the project root
   - Add your Discord credentials:
     ```
     DISCORD_EMAIL=your_email@example.com
     DISCORD_PASSWORD=your_password
     ```

3. Install required packages:
```bash
pip install -r requirements.txt
```

4. Prepare your CSV file with prompts. The CSV should have a column named "prompt" or just contain prompts in the first column.

## Usage

1. Run the scraper:
```bash
python discord_scraper.py
```

2. When prompted, enter the path to your CSV file containing the prompts.

3. The scraper will:
   - Open Chrome browser
   - Log into Discord
   - Navigate to the abc testing server
   - Process each prompt from your CSV with `/imagine` command
   - Generate images and download them

## CSV Format

Your CSV file should contain just the prompts (without `/imagine` - it's added automatically):

```csv
prompt
"Your first prompt here"
"Your second prompt here"
"Your third prompt here"
```

Or simply:

```csv
"Your first prompt here"
"Your second prompt here"
"Your third prompt here"
```

## Output

- Images will be saved in folders named after your CSV file
- Each prompt gets its own folder: `{csv_name}_prompt_{number}`
- Images are saved as `image_1.png`, `image_2.png`, etc.

## Notes

- The scraper keeps the browser open for 30 seconds after completion for manual inspection
- Make sure you have Chrome browser installed
- The scraper will automatically download ChromeDriver if needed
- Discord credentials are hardcoded in the script (you may want to change this for security)

## Troubleshooting

- If login fails, check your Discord credentials
- If the abc testing server is not found, make sure you're a member of that server
- If image generation times out, the scraper will skip to the next prompt
- Make sure your CSV file path is correct and accessible

### Windows-Specific Issues

If you get `[WinError 193] %1 is not a valid Win32 application`:

1. **Run the troubleshooting script:**
   ```bash
   python tests/troubleshoot_chromedriver.py
   ```

2. **Test ChromeDriver setup:**
   ```bash
   python tests/test_chromedriver.py
   ```

3. **The scraper now automatically fixes Windows ChromeDriver path issues**

### Quick Run Options

1. **Command line:**
   ```bash
   python discord_scraper.py your_file.csv
   ```

2. **Windows batch file:**
   ```bash
   run_scraper.bat your_file.csv
   ```

3. **Interactive mode:**
   ```bash
   python discord_scraper.py
   # Then enter your CSV file path when prompted
   ```
