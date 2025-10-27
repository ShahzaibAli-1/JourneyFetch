#!/usr/bin/env python3
"""
Debug version of Discord scraper to help troubleshoot server navigation
"""

import os
import time
import csv
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import pandas as pd

class DiscordDebugScraper:
    def __init__(self, email, password):
        self.email = email
        self.password = password
        self.driver = None
        self.wait = None
        
    def setup_driver(self):
        """Setup Chrome driver with debugging options"""
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Debug options - keep browser visible
        chrome_options.add_argument("--disable-web-security")
        chrome_options.add_argument("--allow-running-insecure-content")
        chrome_options.add_argument("--disable-gpu")
        
        try:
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
            
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            self.wait = WebDriverWait(self.driver, 20)
            print("Chrome driver setup successful!")
            
        except Exception as e:
            print(f"Error setting up ChromeDriver: {str(e)}")
            raise Exception("Could not setup ChromeDriver. Please ensure Chrome browser is installed.")
        
    def login_to_discord(self):
        """Login to Discord using provided credentials"""
        try:
            print("Opening Discord login page...")
            self.driver.get("https://discord.com/login")
            
            # Wait for email input field
            email_input = self.wait.until(
                EC.presence_of_element_located((By.NAME, "email"))
            )
            email_input.clear()
            email_input.send_keys(self.email)
            
            # Wait for password input field
            password_input = self.wait.until(
                EC.presence_of_element_located((By.NAME, "password"))
            )
            password_input.clear()
            password_input.send_keys(self.password)
            
            # Click login button
            login_button = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
            )
            login_button.click()
            
            # Wait for login to complete
            print("Waiting for login to complete...")
            self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "[data-list-id='guildsnav']"))
            )
            print("Successfully logged in to Discord!")
            return True
            
        except TimeoutException:
            print("Login failed - timeout waiting for elements")
            return False
        except Exception as e:
            print(f"Login failed with error: {str(e)}")
            return False
    
    def debug_server_navigation(self):
        """Debug server navigation with detailed output"""
        try:
            print("\n=== DEBUGGING SERVER NAVIGATION ===")
            
            # Take a screenshot for debugging
            self.driver.save_screenshot("discord_after_login.png")
            print("Screenshot saved as 'discord_after_login.png'")
            
            # Look for the "Find or start a conversation" button
            print("\n1. Looking for 'Find or start a conversation' button...")
            try:
                find_button = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Find or start a conversation')]"))
                )
                print("✓ Found 'Find or start a conversation' button")
                print(f"Button text: '{find_button.text}'")
                print(f"Button classes: '{find_button.get_attribute('class')}'")
                
                print("Clicking the button...")
                find_button.click()
                time.sleep(3)
                
                # Take another screenshot
                self.driver.save_screenshot("discord_after_find_button.png")
                print("Screenshot saved as 'discord_after_find_button.png'")
                
            except TimeoutException:
                print("✗ 'Find or start a conversation' button not found")
            
            # Look for all possible server elements
            print("\n2. Looking for server elements...")
            
            server_selectors = [
                "[data-list-item-id*='guild']",
                "[class*='guild']",
                "[class*='server']",
                "div[role='listitem']",
                "[class*='listItem']",
                "[class*='item']"
            ]
            
            all_servers = []
            for selector in server_selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    if elements:
                        print(f"✓ Found {len(elements)} elements with selector: {selector}")
                        all_servers.extend(elements)
                    else:
                        print(f"✗ No elements found with selector: {selector}")
                except Exception as e:
                    print(f"✗ Error with selector {selector}: {str(e)}")
            
            # Remove duplicates
            unique_servers = []
            seen = set()
            for server in all_servers:
                try:
                    server_id = server.get_attribute("outerHTML")[:100]  # Use first 100 chars as ID
                    if server_id not in seen:
                        seen.add(server_id)
                        unique_servers.append(server)
                except:
                    unique_servers.append(server)
            
            print(f"\n3. Found {len(unique_servers)} unique server elements")
            
            # Analyze each server
            for i, server in enumerate(unique_servers[:10]):  # Analyze first 10
                try:
                    print(f"\nServer {i+1}:")
                    print(f"  Tag: {server.tag_name}")
                    print(f"  Classes: {server.get_attribute('class')}")
                    print(f"  Text: '{server.text}'")
                    print(f"  Aria-label: '{server.get_attribute('aria-label')}'")
                    print(f"  Title: '{server.get_attribute('title')}'")
                    print(f"  Data attributes: {[attr for attr in server.get_attribute('outerHTML').split() if attr.startswith('data-')]}")
                    
                    # Check if this looks like a server
                    text = server.text.lower()
                    if any(keyword in text for keyword in ['server', 'guild', 'channel', 'abc', 'test']):
                        print(f"  *** This might be a server! ***")
                        
                except Exception as e:
                    print(f"  Error analyzing server {i+1}: {str(e)}")
            
            # Keep browser open for manual inspection
            print("\n=== DEBUG COMPLETE ===")
            print("Browser will stay open for 60 seconds for manual inspection...")
            print("Check the screenshots:")
            print("- discord_after_login.png")
            print("- discord_after_find_button.png")
            
            time.sleep(60)
            return True
            
        except Exception as e:
            print(f"Debug error: {str(e)}")
            return False
        
        finally:
            if self.driver:
                self.driver.quit()

def main():
    """Run debug scraper"""
    email = "donaldjohnsharing@gmail.com"
    password = "Donald!John*17?*"
    
    scraper = DiscordDebugScraper(email, password)
    
    try:
        scraper.setup_driver()
        
        if scraper.login_to_discord():
            scraper.debug_server_navigation()
        else:
            print("Login failed, cannot debug server navigation")
            
    except Exception as e:
        print(f"Debug scraper error: {str(e)}")

if __name__ == "__main__":
    main()
