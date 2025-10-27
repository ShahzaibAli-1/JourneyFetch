#!/usr/bin/env python3
"""
Test script to verify Discord scraper installation and basic functionality
"""

import sys
import os

def test_imports():
    """Test if all required packages can be imported"""
    print("Testing package imports...")
    
    try:
        import selenium
        print("+ Selenium imported successfully")
    except ImportError:
        print("- Selenium import failed")
        return False
    
    try:
        import pandas
        print("+ Pandas imported successfully")
    except ImportError:
        print("- Pandas import failed")
        return False
    
    try:
        import requests
        print("+ Requests imported successfully")
    except ImportError:
        print("- Requests import failed")
        return False
    
    try:
        from PIL import Image
        print("+ Pillow imported successfully")
    except ImportError:
        print("- Pillow import failed")
        return False
    
    try:
        from webdriver_manager.chrome import ChromeDriverManager
        print("+ WebDriver Manager imported successfully")
    except ImportError:
        print("- WebDriver Manager import failed")
        return False
    
    return True

def test_csv_reading():
    """Test CSV reading functionality"""
    print("\nTesting CSV reading...")
    
    try:
        import pandas as pd
        
        # Test with sample CSV
        if os.path.exists("sample_prompts.csv"):
            df = pd.read_csv("sample_prompts.csv")
            print(f"+ Successfully read CSV with {len(df)} rows")
            print(f"+ Columns: {list(df.columns)}")
            return True
        else:
            print("- Sample CSV file not found")
            return False
            
    except Exception as e:
        print(f"- CSV reading failed: {str(e)}")
        return False

def test_scraper_class():
    """Test if the scraper class can be instantiated"""
    print("\nTesting scraper class...")
    
    try:
        from discord_scraper import DiscordImageScraper
        
        # Test instantiation
        scraper = DiscordImageScraper("test@email.com", "testpass", "test.csv")
        print("+ DiscordImageScraper class instantiated successfully")
        
        # Test CSV reading method
        if os.path.exists("sample_prompts.csv"):
            prompts = scraper.read_csv_prompts()
            print(f"+ CSV reading method works: {len(prompts)} prompts loaded")
        
        return True
        
    except Exception as e:
        print(f"- Scraper class test failed: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("Discord Scraper Installation Test")
    print("=" * 40)
    
    tests_passed = 0
    total_tests = 3
    
    if test_imports():
        tests_passed += 1
    
    if test_csv_reading():
        tests_passed += 1
    
    if test_scraper_class():
        tests_passed += 1
    
    print("\n" + "=" * 40)
    print(f"Tests passed: {tests_passed}/{total_tests}")
    
    if tests_passed == total_tests:
        print("+ All tests passed! The scraper is ready to use.")
        print("\nTo run the scraper:")
        print("python discord_scraper.py")
    else:
        print("- Some tests failed. Please check the installation.")
        print("\nTo install missing packages:")
        print("pip install -r requirements.txt")

if __name__ == "__main__":
    main()
