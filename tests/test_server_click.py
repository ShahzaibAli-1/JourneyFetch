#!/usr/bin/env python3
"""
Test script to specifically test clicking on the abc testing server
"""

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def test_server_clicking():
    """Test clicking on abc testing server"""
    print("Testing server clicking...")
    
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
        
        # Go to Discord and login
        print("Opening Discord...")
        driver.get("https://discord.com/login")
        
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
        
        # Click "Find or start a conversation" button
        print("Looking for 'Find or start a conversation' button...")
        find_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Find or start a conversation')]"))
        )
        print("Found button, clicking...")
        find_button.click()
        time.sleep(3)
        
        # Look for abc testing server
        print("Looking for abc testing server...")
        server_elements = driver.find_elements(By.CSS_SELECTOR, "[data-list-item-id*='guild']")
        
        abc_server = None
        for server in server_elements:
            try:
                server_name = server.text.lower()
                if "abc" in server_name and "test" in server_name:
                    print(f"Found abc testing server: {server_name}")
                    abc_server = server
                    break
            except:
                continue
        
        if abc_server:
            print("Attempting to click abc testing server...")
            
            # Try different click methods
            click_methods = [
                ("Regular click", lambda: abc_server.click()),
                ("JavaScript click", lambda: driver.execute_script("arguments[0].click();", abc_server)),
                ("Scroll and click", lambda: (
                    driver.execute_script("arguments[0].scrollIntoView(true);", abc_server),
                    time.sleep(1),
                    driver.execute_script("arguments[0].click();", abc_server)
                ))
            ]
            
            for method_name, click_func in click_methods:
                try:
                    print(f"Trying {method_name}...")
                    click_func()
                    time.sleep(3)
                    
                    # Check if server loaded
                    try:
                        message_input = driver.find_element(By.CSS_SELECTOR, "[data-slate-editor='true']")
                        print(f"✓ {method_name} SUCCESS! Server loaded - found message input")
                        break
                    except:
                        print(f"✗ {method_name} failed - server did not load")
                        continue
                        
                except Exception as e:
                    print(f"✗ {method_name} failed with error: {str(e)}")
                    continue
            else:
                print("All click methods failed")
        else:
            print("Could not find abc testing server")
        
        # Keep browser open for inspection
        print("\nBrowser will stay open for 30 seconds...")
        time.sleep(30)
        
        driver.quit()
        return True
        
    except Exception as e:
        print(f"Test failed: {str(e)}")
        return False

if __name__ == "__main__":
    success = test_server_clicking()
    if success:
        print("\n✓ Server clicking test completed!")
    else:
        print("\n✗ Server clicking test failed!")
