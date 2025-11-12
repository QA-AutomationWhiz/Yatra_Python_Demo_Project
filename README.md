Yatra Flight Price Scraper
Overview
This Python script uses Selenium WebDriver to automate browsing on Yatra.com and scrape flight prices from the interactive calendar for departure dates. It opens the site's homepage, dismisses any pop-up ads, 
clicks the departure date selector to reveal the calendar, and then extracts prices for available dates across visible months. 
For each month, it identifies the minimum and maximum prices along with their corresponding dates.
Note: This is a web scraping tool intended for educational or personal use. Always respect the website's terms of service, robots.txt, and rate limits to avoid being blocked. Yatra.com may change their UI, breaking the script—regular maintenance may be required.
Features

Automates Chrome browser interaction with explicit waits for reliability.
Handles pop-up ad dismissal.
Parses calendar months and extracts date-price pairs using regex for price cleaning.
Outputs min/max prices per month to the console.
Graceful error handling for missing elements.

Requirements

Python 3.6+
Selenium library
Chrome browser installed
ChromeDriver (matching your Chrome version) in your system's PATH

Installation

Install Selenium:textpip install selenium
Download ChromeDriver from chromedriver.chromium.org and ensure it's in your PATH.

Usage

Save the script as yatra_scraper.py.
Run it from the command line:textpython yatra_scraper.py
The script will:
Launch Chrome and navigate to Yatra.com.
Close any initial ad pop-up.
Click the departure date button to open the calendar.
Wait for prices to load and print results for each month (e.g., min/max prices and dates).


Example output:
textCalendar opened.

 Month: November 2025
  Found 15 price span elements in November 2025
    15 November 2025 --> ₹4,500
    16 November 2025 --> ₹3,800
    ...
  Min Price: ₹3,800 on 16 November 2025
  Max Price: ₹6,200 on 30 November 2025

 Month: December 2025
  ...
The script assumes a one-way trip search; adjust the date button XPath if searching for round-trip or specific routes (e.g., add city selectors before clicking the calendar).
Code Structure

Imports: Selenium modules for driver, waits, and element selection; re for price parsing; time for sleeps.
Setup: Initializes Chrome driver, maximizes window, and loads Yatra.com.
Ad Handling: Uses XPath to close pop-up (with try-except for optional failure).
Calendar Interaction: Clicks departure date button and waits for month containers.
Price Extraction Loop:
Iterates over month containers.
Gets month title.
Waits for price spans (custom-day-content).
For each span: Extracts price (strips non-digits), gets date from aria-label, stores in list.
Computes and prints min/max if data found.

Cleanup: Quits the driver.

Key Selectors (may need updates):

Ad close: //*[@id='__next']/div/div[1]/div[1]/div[2]/div/section[2]/span/img
Date button: //*[@id='__next']/div/div[1]/div[2]/div[3]/div[2]/div[1]/div[2]/div/div[1]/div[2]
Month container: div.react-datepicker__month-container
Month title: span.react-datepicker__current-month
Price span: span.custom-day-content
Day parent: div[contains(@class,'react-datepicker__day')]

Limitations

Dynamic Content: Prices load asynchronously; the script waits but may miss delays.
Site Changes: Relies on specific XPaths/CSS—test periodically.
No Search Params: Doesn't select from/to cities; manually navigate to a search page first or extend the script.
Headless Mode: Not implemented; add options.add_argument('--headless') for background runs.
Error Prone: If calendar doesn't open or prices don't load, it exits early.

Troubleshooting

Element Not Found: Increase wait time (e.g., WebDriverWait(driver, 30)) or inspect Yatra's DOM for updated selectors using browser dev tools.
ChromeDriver Issues: Ensure version match; use webdriver-manager for auto-handling: pip install webdriver-manager.
No Prices: Yatra may require a search initiation (e.g., enter cities) before calendar prices appear—modify script accordingly.
Timeouts: Network issues? Add retries with exponential backoff.

Contributing
Feel free to fork and submit pull requests for improvements like multi-city support, data export to CSV, or headless mode.
License
MIT License—use at your own risk. No affiliation with Yatra.com.
