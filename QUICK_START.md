# Quick Start Guide

## Installation

1. Install Python packages:
```bash
pip install -r requirements.txt
```

2. Test the installation:
```bash
python tests/test_installation.py
```

## Usage

1. Prepare your CSV file with prompts (see `sample_prompts.csv` for format)

2. Run the scraper:
```bash
python discord_scraper.py
```

3. When prompted, enter the path to your CSV file

## What the scraper does:

1. **Opens Chrome browser** and navigates to Discord
2. **Logs in** using the provided credentials:
   - Email: donaldjohnsharing@gmail.com
   - Password: Donald!John*17?*
3. **Finds the abc testing server** and navigates to it
4. **For each prompt in your CSV:**
   - Sends the prompt to the Discord channel
   - Waits for image generation (up to 5 minutes)
   - Clicks U1, U2, U3, U4 buttons to separate variations
   - Downloads all generated images
   - Saves them in organized folders

## Output Structure:

```
your_csv_name_prompt_1/
├── image_1.png
├── image_2.png
├── image_3.png
├── image_4.png
├── image_5.png
├── image_6.png
├── image_7.png
└── image_8.png
```

## Important Notes:

- The scraper keeps the browser open for 30 seconds after completion
- Make sure you have Chrome browser installed
- The scraper will automatically download ChromeDriver
- Discord credentials are hardcoded (change for security if needed)
- Each prompt gets its own folder to avoid confusion

## Troubleshooting:

- **Login fails**: Check Discord credentials and internet connection
- **Server not found**: Make sure you're a member of the abc testing server
- **Images not downloading**: Check if images are actually generated
- **CSV errors**: Make sure your CSV file exists and has the correct format
