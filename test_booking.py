"""Run from the repository root with Python and Playwright installed."""
import os
from playwright.sync_api import sync_playwright


def test_quote():
    with sync_playwright() as runtime:
        browser = runtime.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        page = browser.new_page()
        page.goto("http://127.0.0.1:8080/book-now.html")
        for key, value in {
            "name": "Demo Guest", "email": "guest@example.org", "mobile": "1234567890",
            "startDate": "2030-06-01", "endDate": "2030-06-03",
        }.items():
            page.fill("#" + key, value)
        page.check('[name="roomType"][value="100"]')
        page.check('[name="extras"][value="15"]')
        page.click("#submit")
        assert page.inner_text("#quote-total") == "$230.00"
        assert page.locator("#summary").is_visible()
        if os.getenv("CAPTURE_QUOTE"):
            page.screenshot(path="docs/quote.png", full_page=True)
        page.fill("#endDate", "2030-06-01")
        assert page.locator("#summary").is_hidden()
        assert not page.eval_on_selector("#bookForm", "form => form.checkValidity()")
        browser.close()


if __name__ == "__main__":
    test_quote()
