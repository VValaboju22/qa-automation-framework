import time
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
  # Launch browser (headless=False lets you watch the actions)
  browser = p.chromium.launch(headless=False)
  page = browser.new_page()

  # 1. Open the website
  page.goto("https://ratath.com")

  # 2. Wait 10 seconds
  time.sleep(10)

  # 3. Click on "Get in touch" button
  page.get_by_role("button", name="Get in touch").or_(
      page.get_by_role("link", name="Get in touch")
  ).first.click()

  # 4. Wait 10 seconds
  time.sleep(10)

  # 5. Click on "Service" button on the top right corner
  page.get_by_role("link", name="Service").or_(
      page.get_by_role("button", name="Service")
  ).first.click()

  # Optional: pause briefly to see the result before closing
  time.sleep(5)
  browser.close()