import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture
def page():
    with sync_playwright() as p:  
        p.selectors.set_test_id_attribute("data-qa") #konfigurasi data-qa
        browser = p.chromium.launch(headless=False,slow_mo=300) 
        # browser = p.chromium.launch(headless=True) 
        page = browser.new_page()
        yield page
        browser.close()