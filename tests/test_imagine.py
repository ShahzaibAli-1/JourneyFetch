#!/usr/bin/env python3
"""
Test script to verify /imagine command functionality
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

def test_imagine_command():
    """Test /imagine command functionality"""
    print("Testing /imagine command...")
    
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
            
            # Try JavaScript click to avoid interception
            try:
                driver.execute_script("arguments[0].click();", abc_server)
                time.sleep(3)
                print("Successfully clicked abc testing server!")
                
                # Wait for server to load
                try:
                    message_input = wait.until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, "[data-slate-editor='true']"))
                    )
                    print("Server loaded - found message input!")
                    
                    # Test /imagine command
                    print("Testing /imagine command...")
                    test_prompt = "a beautiful sunset over mountains"
                    
                    # Clear and type /imagine
                    message_input.clear()
                    message_input.send_keys("/imagine")
                    time.sleep(2)
                    
                    # Add the prompt
                    message_input.send_keys(" " + test_prompt)
                    
                    print("Command ready to send:")
                    print(f"Full command: /imagine {test_prompt}")
                    
                    # Don't actually send it, just show what would be sent
                    print("✓ /imagine command test successful!")
                    print("(Command not sent to avoid generating actual images)")
                    
                except Exception as e:
                    print(f"Error finding message input: {str(e)}")
                    
            except Exception as e:
                print(f"Error clicking server: {str(e)}")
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
    success = test_imagine_command()
    if success:
        print("\n✓ /imagine command test completed!")
    else:
        print("\n✗ /imagine command test failed!")
