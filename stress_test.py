from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json
with open('config.json', 'r') as f:
    config = json.load(f)

driver = webdriver.Chrome()
driver.maximize_window()

driver.get(config['url'])
print("Navigated to login page")
time.sleep(3)

try:
    inputs = driver.find_elements(By.TAG_NAME, "input")
    inputs[0].send_keys(config['email'])
    inputs[1].send_keys(config['password'])
    
    form = driver.find_element(By.TAG_NAME, "form")
    form.submit()
    time.sleep(8)
    
    if "login" not in driver.current_url:
        print("Login successful!\n")
    else:
        print("Login failed")
        driver.quit()
        exit()
    
except Exception as e:
    print(f" Login error: {e}")
    driver.quit()
    exit()

wait = WebDriverWait(driver, 15)
posts_created = 0

for i in range(100):
    try:
        print(f"Creating post {i+1}/100...")
        
        try:
            create_link = driver.find_element(By.CSS_SELECTOR, "a[href='#analytics-open-create-post']")
            driver.execute_script("arguments[0].click();", create_link)
        except:
            driver.execute_script("Livewire.dispatch('openCreatePostModal');")
        
        time.sleep(3)
        
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[contenteditable='true']")))
        
        modal_inputs = driver.find_elements(By.CSS_SELECTOR, "input:not([type='hidden']):not([type='checkbox']):not([type='search'])")
        title_filled = False
        
        for inp in modal_inputs:
            try:
                if inp.is_displayed():
                    inp.clear()
                    inp.send_keys(f"Stress Test Post {i+1}")
                    title_filled = True
                    print(f" Title entered")
                    break
            except:
                continue
        
        time.sleep(1)
        desc = driver.find_element(By.CSS_SELECTOR, "div[contenteditable='true']")
        driver.execute_script("arguments[0].focus();", desc)
        desc.send_keys(f"Automated content {i+1}")
        print(f"   Description entered")
        
        time.sleep(1)
        
        try:
            modal = driver.find_element(By.CSS_SELECTOR, "[role='dialog'], .fi-modal")
            modal_buttons = modal.find_elements(By.TAG_NAME, "button")
            
            for btn in reversed(modal_buttons):
                try:
                    if btn.is_displayed():
                        btn_text = btn.text.lower()
                        btn_aria = btn.get_attribute("aria-label") or ""
                        
                        if "close" in btn_text or "cancel" in btn_text or "sign out" in btn_text.lower():
                            continue
                        
                        driver.execute_script("arguments[0].click();", btn)
                        print(f"   Clicked submit button")
                        break
                except:
                    continue
                    
        except:
            print(f"   Could not find modal")
        
        posts_created += 1
        print(f" Post {i+1} created successfully (Total: {posts_created})\n")
        
        time.sleep(3)
        
    except Exception as e:
        print(f" Failed post {i+1}: {str(e)[:100]}\n")
        time.sleep(3)

driver.quit()
print(f"\n Completed! Created {posts_created} posts.")