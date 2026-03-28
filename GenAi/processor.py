import sys
import os
import json
import time
import random
from google import genai
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service

# Load environment variables
print("🚀 PROCESSOR STARTING...", flush=True)
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
print(f"🔑 API Key found: {'Yes' if api_key else 'No'}", flush=True)

def get_ai_content(metadata):
    """Uses the latest google-genai SDK to generate SEO Title and Marketing Description."""
    client = genai.Client(api_key=api_key)
    
    prompt = f"""
    Based on the following image metadata, generate:
    1. A 5-word SEO Title.
    2. A 20-word Marketing Description.

    Metadata:
    - Alt Text: {metadata.get('alt_text')}
    - Tags: {', '.join(metadata.get('tags', []))}
    
    Return the response in JSON format like this:
    {{
        "seo_title": "...",
        "marketing_description": "..."
    }}
    """
    
    # Find an available flash model
    all_models = [m.name for m in client.models.list()]
    flash_models = [name for name in all_models if "flash" in name.lower() and "preview" not in name.lower()]
    # Fallback to preview if no stable flash found
    if not flash_models:
        flash_models = [name for name in all_models if "flash" in name.lower()]
    
    target_model = flash_models[0] if flash_models else "models/gemini-2.0-flash"
    
    print(f"🤖 Prompting {target_model}...", flush=True)
    # Simple retry for 429 rate limits
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=target_model,
                contents=prompt
            )
            break
        except Exception as e:
            if "429" in str(e) and attempt < 2:
                print(f"⏳ Rate limited. Retrying in 65s... (Attempt {attempt+1}/3)")
                time.sleep(65)
            else:
                raise e
    
    # Clean up response
    text = response.text.strip().replace('```json', '').replace('```', '')
    return json.loads(text)

def clean_and_type(element, text):
    """Clears field using CTRL+A + BACKSPACE, then types."""
    element.send_keys(Keys.CONTROL + 'a')
    element.send_keys(Keys.BACKSPACE)
    time.sleep(0.5)
    element.send_keys(text)

def process_and_input():
    if not os.path.exists('metadata.json'):
        print("❌ metadata.json not found.", flush=True)
        return
    
    with open('metadata.json', 'r') as f:
        metadata = json.load(f)
    
    try:
        ai_data = get_ai_content(metadata)
        print(f"✨ AI Generated Title: {ai_data['seo_title']}", flush=True)
    except Exception as e:
        print(f"❌ AI Generation failed: {e}", flush=True)
        return

    print("🚀 Launching OrangeHRM Automation...", flush=True)
    service = Service(executable_path='./chromedriver.exe')
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    wait = WebDriverWait(driver, 30)
    
    try:
        driver.get("https://opensource-demo.orangehrmlive.com/")
        print("🔑 Logging in...", flush=True)
        wait.until(EC.presence_of_element_located((By.NAME, "username"))).send_keys("Admin")
        driver.find_element(By.NAME, "password").send_keys("admin123")
        driver.find_element(By.CSS_SELECTOR, "button.orangehrm-login-button").click()
        
        print("📁 Navigating to My Info...", flush=True)
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='/pim/viewMyDetails']"))).click()
        time.sleep(4)
        
        print("📝 Updating Personal Details...", flush=True)
        # First Name
        first_name_field = wait.until(EC.presence_of_element_located((By.NAME, "firstName")))
        clean_and_type(first_name_field, ai_data['seo_title'])
        
        # Nickname
        nickname_field = wait.until(EC.presence_of_element_located((By.XPATH, "//label[text()='Nickname']/parent::div/following-sibling::div/input")))
        clean_and_type(nickname_field, ai_data['marketing_description'])
        
        print("💾 Saving...", flush=True)
        save_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        driver.execute_script("arguments[0].click();", save_button)
        
        time.sleep(4)
        print("🎉 Task Completed Successfully!", flush=True)

    except Exception as e:
        print(f"❌ Automation error: {e}", flush=True)
        driver.save_screenshot("processor_error.png")
    finally:
        driver.quit()

if __name__ == "__main__":
    process_and_input()
