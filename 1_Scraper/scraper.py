"""
Project: Cologne Real Estate Analyzer
Component: Web Scraper (Python + Selenium)
Description: 
    Automates data collection from ImmoScout24.
    Handles dynamic pagination, bypasses basic bot detection, and extracts key metrics.
"""

import os
import time
import random
import re
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

# --- Configuration ---
# Target URL for Cologne (Köln) rental apartments
BASE_URL = "https://www.immobilienscout24.de/Suche/de/nordrhein-westfalen/koeln/wohnung-mieten"
# Set max pages (approx. 20 listings per page)
MAX_PAGES = 100 

def extract_details(text):
    """
    Parses raw text string to extract structured data (Price, Area, Rooms).
    Handles German number formatting (e.g., thousands separator '.').
    """
    price, area, rooms = "N/A", "N/A", "N/A"
    
    # Extract Price: Remove currency symbol and normalize separators
    price_match = re.search(r'([\d\.]+)\s*€', text)
    if price_match:
        price = price_match.group(1).replace('.', '')
        
    # Extract Area: Convert decimal comma to dot
    area_match = re.search(r'([\d\.,]+)\s*m²', text)
    if area_match:
        area = area_match.group(1).replace(',', '.')
        
    # Extract Rooms
    rooms_match = re.search(r'([\d\.,]+)\s*Zi', text)
    if rooms_match:
        rooms = rooms_match.group(1).replace(',', '.')

    return price, area, rooms

def start_scraper():
    print("Initializing Scraper Pipeline...")
    
    # --- Browser Configuration ---
    # Setup Chrome options to mimic standard user behavior
    chrome_options = Options()
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    all_data = []
    unique_links = set() 
    
    try:
        # --- Pagination Loop ---
        for page in range(1, MAX_PAGES + 1):
            
            # Construct URL dynamically
            current_url = f"{BASE_URL}?pagenumber={page}"
            print(f"\nProcessing Page {page}/{MAX_PAGES}: {current_url}")
            
            driver.get(current_url)
            
            # --- Anti-Bot Delay ---
            # Randomized wait time to prevent rate-limiting
            sleep_time = 10 if page == 1 else random.uniform(8, 12)
            print(f"Waiting {sleep_time:.1f}s...")
            time.sleep(sleep_time)
            
            # Scroll to load lazy elements
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            
            # Find listing elements
            links = driver.find_elements(By.XPATH, "//a[contains(@href, '/expose/')]")
            print(f"Found {len(links)} elements.")
            
            items_in_page = 0
            for link in links:
                try:
                    href = link.get_attribute('href')
                    raw_text = link.text.strip()
                    
                    # Validate data integrity
                    if href in unique_links or not raw_text or "€" not in raw_text:
                        continue
                        
                    unique_links.add(href)
                    
                    # Data Extraction
                    price, area, rooms = extract_details(raw_text)
                    
                    parts = raw_text.split('\n')
                    location = parts[-1] if len(parts) > 0 else "N/A"

                    # Log output
                    print(f"   [+] {price}EUR | {area}m2 | {location[:20]}...")
                    
                    all_data.append({
                        "Price_EUR": price,
                        "Area_m2": area,
                        "Rooms": rooms,
                        "Location": location,
                        "Link": href
                    })
                    items_in_page += 1
                except:
                    continue
            
            print(f"Page {page} complete. Collected {items_in_page} listings.")

    except Exception as e:
        print(f"Error: {e}")
        
    finally:
        # --- Data Export ---
        print(f"\nSaving {len(all_data)} records to CSV...")
        
        current_script_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_script_dir)
        output_folder = os.path.join(project_root, "0_Data")
        
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)
        
        output_path = os.path.join(output_folder, "cologne_housing.csv")
        
        df = pd.DataFrame(all_data)
        df.to_csv(output_path, index=False, encoding='utf-8-sig')
        
        print(f"File saved successfully: {output_path}")
        driver.quit()

if __name__ == "__main__":
    start_scraper()