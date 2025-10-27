#!/usr/bin/env python3
"""
Quick test to check if we can find the "Find or start a conversation" button
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import os

def test_button_finding():
    """Test finding the button"""
    print("Testing button finding...")
    
    # Setup Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    
    try:
        # Install ChromeDriver
        driver_path = ChromeDriverManager().install()
        
        # Fix Windows path issue
        if os.path.exists(driver_path):
            driver_dir = os.path.dirname(driver_path)
            actual_driver = os.path.join(driver_dir, "chromedriver.exe")
            
            if os.path.exists(actual_driver):
                service = Service(actual_driver)
            else:
                service = Service(driver_path)
        else:
            service = Service(driver_path)
        
        driver = webdriver.Chrome(service=service, options=chrome_options)
        wait = WebDriverWait(driver, 10)
        
        # Go to Discord
        print("Opening Discord...")
        driver.get("https://discord.com/login")
        
        # Login
        print("Logging in...")
        email_input = wait.until(EC.presence_of_element_located((By.NAME, "email")))
        email_input.send_keys("donaldjohnsharing@gmail.com")
        
        password_input = wait.until(EC.presence_of_element_located((By.NAME, "password")))
        password_input.send_keys("Donald!John*17?*")
        
        login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
        login_button.click()
        
        # Wait for login
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[data-list-id='guildsnav']")))
        print("Logged in successfully!")
        
        # Look for the button
        print("Looking for 'Find or start a conversation' button...")
        
        # Try different selectors
        button_selectors = [
            "//button[contains(., 'Find or start a conversation')]",
            "//button[contains(text(), 'Find or start a conversation')]",
            "//button[contains(@class, 'button') and contains(., 'Find')]",
            "//div[contains(., 'Find or start a conversation')]//button",
            "//button[contains(@class, 'lookFilled')]"
        ]
        
        button_found = False
        for i, selector in enumerate(button_selectors):
            try:
                print(f"Trying selector {i+1}: {selector}")
                button = driver.find_element(By.XPATH, selector)
                print(f"✓ Found button with selector {i+1}")
                print(f"Button text: '{button.text}'")
                print(f"Button classes: '{button.get_attribute('class')}'")
                button_found = True
                break
            except:
                print(f"✗ Selector {i+1} failed")
        
        if not button_found:
            print("Button not found with any selector")
            print("Looking for all buttons on page...")
            buttons = driver.find_elements(By.TAG_NAME, "button")
            print(f"Found {len(buttons)} buttons total")
            
            for i, button in enumerate(buttons[:5]):
                try:
                    text = button.text
                    if text and len(text) > 5:  # Only show buttons with substantial text
                        print(f"Button {i+1}: '{text}'")
                except:
                    pass
        
        # Keep browser open for inspection
        print("\nBrowser will stay open for 30 seconds...")
        time.sleep(30)
        
        driver.quit()
        return button_found
        
    except Exception as e:
        print(f"Test failed: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_button_finding()
    if success:
        print("\n✓ Button finding test PASSED!")
    else:
        print("\n✗ Button finding test FAILED!")
