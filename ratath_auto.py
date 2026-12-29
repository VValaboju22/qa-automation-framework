import time
from playwright.sync_api import sync_playwright

URL = "https://ratath.com"
WAIT_SECONDS = 10


def click_matching_element(page, text: str) -> None:
    target = page.get_by_role("button", name=text, exact=False)
    if target.count() == 0:
        target = page.get_by_role("link", name=text, exact=False)
    if target.count() == 0:
        target = page.get_by_text(text, exact=False)

    target.first.scroll_into_view_if_needed()
    target.first.click()


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        try:
            page.goto(URL, wait_until="domcontentloaded")

            # 1. Wait 10 seconds, then click "Get in touch"
            time.sleep(WAIT_SECONDS)
            click_matching_element(page, "Get in touch")

            # 2. Wait 10 seconds, then click "Services"
            time.sleep(WAIT_SECONDS)
            click_matching_element(page, "Services")

            # 3. Wait 10 seconds, then click "About"
            time.sleep(WAIT_SECONDS)
            click_matching_element(page, "About")

            # 4. Wait 10 seconds, then click "Contact"
            time.sleep(WAIT_SECONDS)
            click_matching_element(page, "Contact")

            # 5. Wait 10 seconds before closing
            time.sleep(WAIT_SECONDS)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
