#!/usr/bin/env python3
"""
Simple test to verify ChromeDriver setup works
"""

import os
import sys
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def test_chromedriver():
    """Test ChromeDriver setup"""
    print("Testing ChromeDriver setup...")
    
    try:
        # Setup Chrome options
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Run in background
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        
        # Install ChromeDriver
        print("Installing ChromeDriver...")
        driver_path = ChromeDriverManager().install()
        print(f"ChromeDriver installed at: {driver_path}")
        
        # Fix Windows path issue
        if os.path.exists(driver_path):
            driver_dir = os.path.dirname(driver_path)
            actual_driver = os.path.join(driver_dir, "chromedriver.exe")
            
            if os.path.exists(actual_driver):
                print(f"Using actual driver: {actual_driver}")
                service = Service(actual_driver)
            else:
                print("Using WebDriver Manager path")
                service = Service(driver_path)
        else:
            service = Service(driver_path)
        
        # Create driver
        print("Creating Chrome driver...")
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        # Test navigation
        print("Testing navigation...")
        driver.get("https://www.google.com")
        title = driver.title
        print(f"Successfully navigated to Google. Page title: {title}")
        
        # Close driver
        driver.quit()
        print("ChromeDriver test PASSED!")
        return True
        
    except Exception as e:
        print(f"ChromeDriver test FAILED: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_chromedriver()
    if success:
        print("\nChromeDriver is working correctly!")
        print("You can now run: python discord_scraper.py sample_prompts.csv")
    else:
        print("\nChromeDriver setup failed. Please check the error above.")
