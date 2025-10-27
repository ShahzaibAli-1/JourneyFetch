#!/usr/bin/env python3
"""
ChromeDriver Troubleshooting Script
"""

import os
import sys
import subprocess
import platform

def check_chrome_installation():
    """Check if Chrome is installed"""
    print("Checking Chrome installation...")
    
    system = platform.system()
    chrome_paths = []
    
    if system == "Windows":
        chrome_paths = [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
            os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
        ]
    elif system == "Darwin":  # macOS
        chrome_paths = [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        ]
    else:  # Linux
        chrome_paths = [
            "/usr/bin/google-chrome",
            "/usr/bin/google-chrome-stable",
            "/usr/bin/chromium-browser"
        ]
    
    for path in chrome_paths:
        if os.path.exists(path):
            print(f"+ Chrome found at: {path}")
            return path
    
    print("- Chrome not found in standard locations")
    return None

def check_chrome_version():
    """Check Chrome version"""
    print("\nChecking Chrome version...")
    
    try:
        chrome_path = check_chrome_installation()
        if not chrome_path:
            print("- Cannot check Chrome version - Chrome not found")
            return None
        
        # Try to get version
        result = subprocess.run([chrome_path, "--version"], 
                              capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            version = result.stdout.strip()
            print(f"+ Chrome version: {version}")
            return version
        else:
            print("- Could not get Chrome version")
            return None
            
    except Exception as e:
        print(f"- Error checking Chrome version: {str(e)}")
        return None

def test_webdriver_manager():
    """Test WebDriver Manager"""
    print("\nTesting WebDriver Manager...")
    
    try:
        from webdriver_manager.chrome import ChromeDriverManager
        
        print("Installing ChromeDriver...")
        driver_path = ChromeDriverManager().install()
        print(f"+ ChromeDriver installed at: {driver_path}")
        
        # Check if the driver file exists and is executable
        if os.path.exists(driver_path):
            print(f"+ Driver file exists: {driver_path}")
            
            # Check file size
            file_size = os.path.getsize(driver_path)
            print(f"+ Driver file size: {file_size} bytes")
            
            if file_size < 1000:  # Suspiciously small
                print("- WARNING: Driver file seems too small")
                return False
            
            return True
        else:
            print("- Driver file does not exist after installation")
            return False
            
    except Exception as e:
        print(f"- WebDriver Manager error: {str(e)}")
        return False

def test_selenium_basic():
    """Test basic Selenium functionality"""
    print("\nTesting basic Selenium...")
    
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Run in background
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        
        print("Attempting to create Chrome driver...")
        driver = webdriver.Chrome(options=chrome_options)
        
        print("Testing basic navigation...")
        driver.get("https://www.google.com")
        title = driver.title
        print(f"+ Successfully navigated to Google. Page title: {title}")
        
        driver.quit()
        print("+ Selenium test passed!")
        return True
        
    except Exception as e:
        print(f"- Selenium test failed: {str(e)}")
        return False

def suggest_fixes():
    """Suggest fixes for common issues"""
    print("\n" + "="*50)
    print("SUGGESTED FIXES:")
    print("="*50)
    
    print("\n1. Update Chrome browser:")
    print("   - Go to chrome://settings/help")
    print("   - Update to the latest version")
    
    print("\n2. Clear WebDriver Manager cache:")
    print("   - Delete the .wdm folder in your user directory")
    print("   - Run: pip uninstall webdriver-manager")
    print("   - Run: pip install webdriver-manager")
    
    print("\n3. Try manual ChromeDriver installation:")
    print("   - Download ChromeDriver from: https://chromedriver.chromium.org/")
    print("   - Extract to a folder in your PATH")
    
    print("\n4. Check Windows compatibility:")
    print("   - Ensure you're using 64-bit Python on 64-bit Windows")
    print("   - Try running as administrator")
    
    print("\n5. Alternative approach:")
    print("   - Use Firefox instead: pip install selenium geckodriver-autoinstaller")
    print("   - Or use Edge: pip install msedge-selenium-tools")

def main():
    """Run all diagnostic tests"""
    print("ChromeDriver Troubleshooting Tool")
    print("="*40)
    
    tests_passed = 0
    total_tests = 4
    
    if check_chrome_installation():
        tests_passed += 1
    
    if check_chrome_version():
        tests_passed += 1
    
    if test_webdriver_manager():
        tests_passed += 1
    
    if test_selenium_basic():
        tests_passed += 1
    
    print("\n" + "="*40)
    print(f"Tests passed: {tests_passed}/{total_tests}")
    
    if tests_passed < total_tests:
        suggest_fixes()
    else:
        print("\n+ All tests passed! ChromeDriver should work correctly.")

if __name__ == "__main__":
    main()
