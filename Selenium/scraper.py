import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
import random
import json
import os

def start_driver():
    options = uc.ChromeOptions()
    options.add_argument("--incognito")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36")
    driver = uc.Chrome(
        options=options,
        driver_executable_path=r"C:\Users\athar\Desktop\Selenium\chromedriver.exe",
        version_main=146,
        use_subprocess=True
    )
    driver.maximize_window()
    return driver

def scrape_pexels():
    driver = start_driver()
    wait = WebDriverWait(driver, 30)
    data = {}
    
    try:
        print("🔍 Navigating to Pexels...")
        driver.get("https://www.pexels.com/search/Industrial%20Cyberpunk/")
        time.sleep(random.uniform(5, 8))
        
        print("📸 Selecting the first image...")
        selectors = ["div[class*='GridLayout_item'] a", "article a[href*='/photo/']"]
        first_img_link = None
        for selector in selectors:
            try:
                first_img_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))
                if first_img_link: break
            except: continue
        
        if not first_img_link: raise Exception("Index page load failed.")
        driver.execute_script("arguments[0].click();", first_img_link)
        
        print("⏳ Loading photo page...")
        time.sleep(random.uniform(5, 7))
        
        # EXTRACT DATA
        print("✍️ Extracting metadata...")
        
        # 1. Alt Text (from image or H1)
        try:
            img = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "img.photo-page__img, [class*='AbstractPhoto'] img")))
            data['alt_text'] = img.get_attribute("alt")
        except:
            data['alt_text'] = driver.title.split('|')[0].strip()

        # 2. Photographer
        try:
            photog = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="photographer-name"] a, a[href*="/@"]')))
            data['photographer'] = photog.text
        except:
            data['photographer'] = "Unknown"

        # 3. Tags (Scroll down to see them)
        print("📜 Scrolling for tags...")
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
        time.sleep(2)
        tag_elements = driver.find_elements(By.CSS_SELECTOR, 'a[href*="/search/"], [data-testid="tag-list"] a')
        tags = list(set([t.text for t in tag_elements if t.text and len(t.text) > 2]))
        data['tags'] = tags[:10] # Top 10 tags
        
        print(f"✅ Extracted: {data['alt_text']} by {data['photographer']}")
        with open('metadata.json', 'w') as f:
            json.dump(data, f, indent=4)
        print("💾 metadata.json saved.")

    except Exception as e:
        print(f"❌ Scraper error: {str(e)}")
        driver.save_screenshot("scraper_error.png")
    finally:
        driver.quit()

if __name__ == "__main__":
    scrape_pexels()
