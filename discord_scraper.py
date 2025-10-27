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
from PIL import Image
import io
from dotenv import load_dotenv  

load_dotenv()
class DiscordImageScraper:
    def __init__(self, email, password, csv_file_path):
        self.email = email
        self.password = password
        self.csv_file_path = csv_file_path
        self.driver = None
        self.wait = None
        
    def setup_driver(self):
        """Setup Chrome driver with necessary options"""
        chrome_options = Options()
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Keep browser open for debugging
        chrome_options.add_argument("--disable-web-security")
        chrome_options.add_argument("--allow-running-insecure-content")
        
        # Windows-specific fixes
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--remote-debugging-port=9222")
        
        try:
            # Try to install ChromeDriver with specific version
            print("Installing ChromeDriver...")
            driver_path = ChromeDriverManager().install()
            print(f"ChromeDriver installed at: {driver_path}")
            
            # Fix Windows path issue - find the actual chromedriver.exe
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
            print("Trying alternative approach...")
            
            # Alternative approach - try without explicit service
            try:
                self.driver = webdriver.Chrome(options=chrome_options)
                self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
                self.wait = WebDriverWait(self.driver, 20)
                print("Chrome driver setup successful with alternative method!")
            except Exception as e2:
                print(f"Alternative method also failed: {str(e2)}")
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
            
            # Wait for login to complete (check for Discord main interface)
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
    
    def navigate_to_abc_testing_server(self):
        """Navigate to the abc testing server"""
        try:
            print("Looking for 'Find or start a conversation' button...")
            
            # First, try to find and click the "Find or start a conversation" button
            try:
                find_button = self.wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Find or start a conversation')]"))
                )
                print("Found 'Find or start a conversation' button, clicking...")
                find_button.click()
                time.sleep(3)  # Wait for the interface to load
                
                # Check for and close any overlays that might appear
                self.close_overlays()
                
            except TimeoutException:
                print("'Find or start a conversation' button not found, trying alternative approach...")
            
            # Now look for the abc testing server in the server list
            print("Looking for abc testing server...")
            
            # Try multiple selectors for server elements
            server_selectors = [
                "[data-list-item-id*='guild']",
                "[class*='guild']",
                "[class*='server']",
                "div[role='listitem']"
            ]
            
            server_elements = []
            for selector in server_selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    if elements:
                        server_elements = elements
                        print(f"Found {len(elements)} server elements using selector: {selector}")
                        break
                except:
                    continue
            
            if not server_elements:
                print("No server elements found with any selector")
                return False
            
            # Look for server with "abc" in the name
            for server in server_elements:
                try:
                    # Try multiple ways to get server name
                    server_name = ""
                    
                    # Method 1: Look for text content
                    try:
                        server_name = server.text.lower()
                    except:
                        pass
                    
                    # Method 2: Look for aria-label
                    if not server_name:
                        try:
                            server_name = server.get_attribute("aria-label").lower()
                        except:
                            pass
                    
                    # Method 3: Look for title attribute
                    if not server_name:
                        try:
                            server_name = server.get_attribute("title").lower()
                        except:
                            pass
                    
                    print(f"Checking server: '{server_name}'")
                    
                    # Check for abc testing server (case-insensitive, partial match)
                    if server_name and ("abc" in server_name and "test" in server_name):
                        print(f"Found abc testing server: {server_name}")
                        try:
                            # Try regular click first
                            server.click()
                            time.sleep(2)
                            return True
                        except Exception as click_error:
                            print(f"Regular click failed: {str(click_error)}")
                            try:
                                # Try JavaScript click
                                print("Trying JavaScript click...")
                                self.driver.execute_script("arguments[0].click();", server)
                                time.sleep(2)
                                return True
                            except Exception as js_error:
                                print(f"JavaScript click failed: {str(js_error)}")
                                try:
                                    # Try scrolling to element and clicking
                                    print("Trying scroll and click...")
                                    self.driver.execute_script("arguments[0].scrollIntoView(true);", server)
                                    time.sleep(1)
                                    self.driver.execute_script("arguments[0].click();", server)
                                    time.sleep(2)
                                    
                                    # Wait for server to load
                                    if self.wait_for_server_load():
                                        return True
                                    else:
                                        print("Server did not load properly")
                                        continue
                                except Exception as scroll_error:
                                    print(f"Scroll and click failed: {str(scroll_error)}")
                                    continue
                    elif server_name and "abc" in server_name:
                        print(f"Found server with 'abc': {server_name}")
                        try:
                            # Try regular click first
                            server.click()
                            time.sleep(2)
                            return True
                        except Exception as click_error:
                            print(f"Regular click failed: {str(click_error)}")
                            try:
                                # Try JavaScript click
                                print("Trying JavaScript click...")
                                self.driver.execute_script("arguments[0].click();", server)
                                time.sleep(2)
                                return True
                            except Exception as js_error:
                                print(f"JavaScript click failed: {str(js_error)}")
                                continue
                        
                except Exception as e:
                    print(f"Error checking server: {str(e)}")
                    continue
            
            print("Could not find abc testing server")
            print("Available servers:")
            for i, server in enumerate(server_elements[:5]):  # Show first 5 servers
                try:
                    name = server.text or server.get_attribute("aria-label") or server.get_attribute("title") or "Unknown"
                    print(f"  {i+1}. {name}")
                except:
                    print(f"  {i+1}. Unknown server")
            
            # Try to click the first server as fallback
            if server_elements:
                print("Trying to click the first available server as fallback...")
                try:
                    server_elements[0].click()
                    time.sleep(2)
                    print("Successfully clicked first server")
                    return True
                except Exception as e:
                    print(f"Failed to click first server: {str(e)}")
            
            return False
            
        except Exception as e:
            print(f"Error navigating to server: {str(e)}")
            return False
    
    def close_overlays(self):
        """Close any overlays or modals that might be blocking clicks"""
        try:
            print("Checking for overlays...")
            
            # Common overlay/modal close selectors
            overlay_selectors = [
                "[class*='scrim']",
                "[class*='overlay']",
                "[class*='modal']",
                "[class*='backdrop']",
                "[role='dialog']",
                "[aria-modal='true']"
            ]
            
            for selector in overlay_selectors:
                try:
                    overlays = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for overlay in overlays:
                        if overlay.is_displayed():
                            print(f"Found overlay: {selector}")
                            # Try to click outside the overlay or press Escape
                            try:
                                self.driver.execute_script("arguments[0].style.display = 'none';", overlay)
                                print("Hidden overlay")
                            except:
                                pass
                except:
                    continue
            
            # Try pressing Escape key to close any modals
            try:
                from selenium.webdriver.common.keys import Keys
                self.driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
                time.sleep(1)
                print("Pressed Escape key")
            except:
                pass
                
        except Exception as e:
            print(f"Error closing overlays: {str(e)}")
    
    def wait_for_server_load(self, timeout=10):
        """Wait for the server to load properly"""
        try:
            print("Waiting for server to load...")
            
            # Look for indicators that the server has loaded
            indicators = [
                "[data-slate-editor='true']",  # Message input box
                "[class*='channel']",          # Channel elements
                "[class*='message']",          # Message elements
                "[class*='chat']"              # Chat elements
            ]
            
            for indicator in indicators:
                try:
                    element = WebDriverWait(self.driver, timeout).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, indicator))
                    )
                    if element:
                        print(f"Server loaded - found: {indicator}")
                        return True
                except TimeoutException:
                    continue
            
            print("Server load timeout")
            return False
            
        except Exception as e:
            print(f"Error waiting for server load: {str(e)}")
            return False
    
    def send_prompt(self, prompt):
        """Send a prompt to the Discord channel with /imagine command"""
        try:
            # Find the message input box
            message_input = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "[data-slate-editor='true']"))
            )
            
            # Clear and type the /imagine command first
            message_input.clear()
            message_input.send_keys("/imagine")
            
            # Wait a moment for the command to be recognized
            time.sleep(2)
            
            # Now add the prompt after /imagine
            message_input.send_keys(" " + prompt)
            
            # Send the message (Enter key)
            message_input.send_keys("\n")
            
            print(f"Sent /imagine command with prompt: {prompt[:50]}...")
            time.sleep(20)  # Wait longer for image generation to start
            return True
            
        except Exception as e:
            print(f"Error sending prompt: {str(e)}")
            return False
    
    def wait_for_image_generation(self, timeout=600):
        """Wait for image generation to complete"""
        print("Waiting for image generation...")
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            try:
                # Look for generated images in the chat
                images = self.driver.find_elements(By.CSS_SELECTOR, "img[src*='cdn.discordapp.com']")
                
                # Also look for image containers or embeds
                image_containers = self.driver.find_elements(By.CSS_SELECTOR, "[class*='image'], [class*='embed'], [class*='attachment']")
                
                # Check if any images are recent (within last 30 seconds)
                for img in images[-4:]:  # Check last 4 images
                    try:
                        # Check if image is visible and loaded
                        if img.is_displayed() and img.get_attribute("src"):
                            print("Found generated image!")
                            return True
                    except:
                        continue
                
                # Check image containers for new content
                for container in image_containers[-2:]:  # Check last 2 containers
                    try:
                        if container.is_displayed():
                            # Look for loading indicators or new images
                            if "loading" not in container.get_attribute("class").lower():
                                print("Found image container!")
                                return True
                    except:
                        continue
                        
            except Exception as e:
                print(f"Error checking for images: {str(e)}")
            
            # Show progress every 30 seconds
            elapsed = int(time.time() - start_time)
            if elapsed % 30 == 0 and elapsed > 0:
                print(f"Still waiting for images... ({elapsed}s elapsed)")
            
            time.sleep(5)
        
        print(f"Timeout waiting for image generation after {timeout} seconds")
        return False
    
    def click_image_variations(self):
        """Click on U1, U2, U3, U4 buttons to separate images"""
        try:
            print("Looking for variation buttons...")
            
            # Look for buttons with U1, U2, U3, U4 text
            variation_buttons = []
            buttons = self.driver.find_elements(By.CSS_SELECTOR, "button")
            
            for button in buttons:
                try:
                    button_text = button.text.strip()
                    if button_text in ["U1", "U2", "U3", "U4"]:
                        variation_buttons.append(button)
                except:
                    continue
            
            if len(variation_buttons) >= 4:
                print(f"Found {len(variation_buttons)} variation buttons")
                
                # Click each button one by one
                for i, button in enumerate(variation_buttons[:4]):
                    try:
                        print(f"Clicking U{i+1} button...")
                        self.driver.execute_script("arguments[0].click();", button)
                        time.sleep(3)  # Wait between clicks
                    except Exception as e:
                        print(f"Error clicking U{i+1}: {str(e)}")
                
                return True
            else:
                print(f"Only found {len(variation_buttons)} variation buttons")
                return False
                
        except Exception as e:
            print(f"Error clicking variation buttons: {str(e)}")
            return False
    
    def download_images(self, folder_name):
        """Download all generated images to specified folder"""
        try:
            # Create folder if it doesn't exist
            if not os.path.exists(folder_name):
                os.makedirs(folder_name)
                print(f"Created folder: {folder_name}")
            
            # Find all images in the chat
            images = self.driver.find_elements(By.CSS_SELECTOR, "img[src*='cdn.discordapp.com']")
            
            downloaded_count = 0
            for i, img in enumerate(images[-8:]):  # Get last 8 images (4 original + 4 variations)
                try:
                    img_src = img.get_attribute("src")
                    if img_src and "cdn.discordapp.com" in img_src:
                        # Download image
                        response = requests.get(img_src)
                        if response.status_code == 200:
                            # Save image
                            filename = f"image_{i+1}.png"
                            filepath = os.path.join(folder_name, filename)
                            
                            with open(filepath, 'wb') as f:
                                f.write(response.content)
                            
                            print(f"Downloaded: {filename}")
                            downloaded_count += 1
                            
                except Exception as e:
                    print(f"Error downloading image {i+1}: {str(e)}")
            
            print(f"Successfully downloaded {downloaded_count} images to {folder_name}")
            return downloaded_count > 0
            
        except Exception as e:
            print(f"Error downloading images: {str(e)}")
            return False
    
    def read_csv_prompts(self):
        """Read prompts from CSV file"""
        try:
            prompts = []
            
            # Try to read as CSV first
            try:
                df = pd.read_csv(self.csv_file_path)
                if 'prompt' in df.columns:
                    prompts = df['prompt'].tolist()
                elif len(df.columns) == 1:
                    prompts = df.iloc[:, 0].tolist()
                else:
                    print("CSV format not recognized. Using first column as prompts.")
                    prompts = df.iloc[:, 0].tolist()
            except:
                # Fallback to manual CSV reading
                with open(self.csv_file_path, 'r', encoding='utf-8') as file:
                    csv_reader = csv.reader(file)
                    for row in csv_reader:
                        if row and row[0].strip():
                            prompts.append(row[0].strip())
            
            print(f"Loaded {len(prompts)} prompts from CSV")
            return prompts
            
        except Exception as e:
            print(f"Error reading CSV file: {str(e)}")
            return []
    
    def run_scraper(self):
        """Main scraper workflow"""
        try:
            # Setup driver
            self.setup_driver()
            
            # Login to Discord
            if not self.login_to_discord():
                return False
            
            # Navigate to abc testing server
            if not self.navigate_to_abc_testing_server():
                return False
            
            # Read prompts from CSV
            prompts = self.read_csv_prompts()
            if not prompts:
                print("No prompts found in CSV file")
                return False
            
            # Get folder name from CSV filename
            folder_name = os.path.splitext(os.path.basename(self.csv_file_path))[0]
            
            # Process each prompt
            for i, prompt in enumerate(prompts):
                print(f"\nProcessing prompt {i+1}/{len(prompts)}")
                
                # Send prompt
                if not self.send_prompt(prompt):
                    continue
                
                # Wait for image generation
                if not self.wait_for_image_generation():
                    print("Skipping this prompt due to timeout")
                    continue
                
                # Click variation buttons
                self.click_image_variations()
                time.sleep(15)  # Wait longer for variations to load
                
                # Download images
                prompt_folder = f"{folder_name}_prompt_{i+1}"
                self.download_images(prompt_folder)
                
                # Wait before next prompt
                time.sleep(30)  # Wait longer between prompts
            
            print("\nScraping completed successfully!")
            return True
            
        except Exception as e:
            print(f"Scraper error: {str(e)}")
            return False
        
        finally:
            if self.driver:
                print("Keeping browser open for 30 seconds for manual inspection...")
                time.sleep(30)
                self.driver.quit()

def main():
    """Main function with command line argument support"""
    import sys
    
    # Discord credentials
    email = os.getenv('DISCORD_EMAIL')  
    password = os.getenv('DISCORD_PASSWORD')  
    
    if not email or not password:
        print("Error: DISCORD_EMAIL and DISCORD_PASSWORD must be set in .env file")
        print("Please create a .env file with your Discord credentials:")
        print("DISCORD_EMAIL=your_email@example.com")
        print("DISCORD_PASSWORD=your_password")
        return
    # Get CSV file path from command line or input
    if len(sys.argv) > 1:
        csv_file_path = sys.argv[1]
    else:
        try:
            csv_file_path = input("Enter the path to your CSV file: ").strip()
        except EOFError:
            # If no input available, use default
            csv_file_path = "sample_prompts.csv"
            print(f"Using default CSV file: {csv_file_path}")
    
    if not os.path.exists(csv_file_path):
        print(f"CSV file not found: {csv_file_path}")
        return
    
    # Create and run scraper
    scraper = DiscordImageScraper(email, password, csv_file_path)
    scraper.run_scraper()

if __name__ == "__main__":
    main()
