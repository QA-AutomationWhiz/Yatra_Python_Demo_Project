from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re
import time

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.yatra.com")

wait = WebDriverWait(driver, 20)

# close popup
try:
    ad_close_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//*[@id='__next']/div/div[1]/div[1]/div[2]/div/section[2]/span/img")))
    ad_close_btn.click()
except:
    pass

# click calendar
try:
    departure_date_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//*[@id='__next']/div/div[1]/div[2]/div[3]/div[2]/div[1]/div[2]/div/div[1]/div[2]")))
    departure_date_btn.click()
    print("Calendar opened.")
except Exception as e:
    print("Calendar open error:", e)
    driver.quit()
    exit()

time.sleep(2)   

try:
    month_containers = wait.until(EC.presence_of_all_elements_located(
        (By.CSS_SELECTOR, "div.react-datepicker__month-container")))
    print(f"Found {len(month_containers)} month calendars.")
except Exception as e:
    print("Error finding month containers:", e)
    driver.quit()
    exit()

for month in month_containers:
    title = "Unknown"
    try:
        title = month.find_element(By.CSS_SELECTOR, "span.react-datepicker__current-month").text.strip()
    except:
        pass
    print(f"\n📅 Month: {title}")

    # WAIT for at least one price to appear in this month
    try:
        wait.until(lambda d: month.find_elements(By.CSS_SELECTOR, "span.custom-day-content"))
    except:
        print("  No price spans appeared after wait.")

    price_spans = month.find_elements(By.CSS_SELECTOR, "span.custom-day-content")
    print(f"  Found {len(price_spans)} price span elements in {title}")

    date_prices = []
    for span in price_spans:
        try:
            price_text = span.text.strip()
            if not price_text:
                continue
            price_num_str = re.sub(r"[^\d]", "", price_text)
            if not price_num_str:
                continue
            price = int(price_num_str)
            # get date from ancestor day div
            parent_day = span.find_element(By.XPATH, "./ancestor::div[contains(@class,'react-datepicker__day')]")
            date_label = parent_day.get_attribute("aria-label")
            date_prices.append((price, date_label))
            print(f"    {date_label} --> {price_text}")
        except Exception as e:
            print("    Error with one span:", e)

    if date_prices:
        min_price = min(date_prices, key=lambda x: x[0])
        max_price = max(date_prices, key=lambda x: x[0])
        print(f"  Min Price: ₹{min_price[0]} on {min_price[1]}")
        print(f"  Max Price: ₹{max_price[0]} on {max_price[1]}")
    else:
        print("  ❌ No price data found for this month.")

driver.quit()
