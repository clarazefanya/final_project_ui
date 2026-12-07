from playwright.sync_api import expect

from data.products_data import SEARCH_DATA
from pages.products_page import ProductsPage

# Test Case 9: Search Product
def test_valid_search_product(home):
    # fixture home page (step 1-3)
    search = ProductsPage(home)
    # 4. Click on 'Products' button
    search.click_button_products()
    # 5. Verify user is navigated to ALL PRODUCTS page successfully
    search.close_ads_if_visible()
    expect(search.verify_banner_all_products()).to_be_visible()
    # 6. Enter product name in search input and click search button
    search.fill_product_name(SEARCH_DATA["valid_product"]["search"])
    search.click_button_search()
    # 7. Verify 'SEARCHED PRODUCTS' is visible
    search.close_ads_if_visible()
    expect(search.verify_banner_searched_products()).to_be_visible()
    # 8. Verify all the products related to search are visible
    search.hover_products(SEARCH_DATA["valid_product"]["results"])
    expect(search.verify_search_results(SEARCH_DATA["valid_product"]["results"])).to_be_visible()

    
def test_invalid_search_product(home):
    # fixture home page (step 1-3)
    search = ProductsPage(home)
    # 4. Click on 'Products' button
    search.click_button_products()
    # 5. Verify user is navigated to ALL PRODUCTS page successfully
    search.close_ads_if_visible()
    expect(search.verify_banner_all_products()).to_be_visible()
    # 6. Enter product name in search input and click search button
    search.fill_product_name(SEARCH_DATA["invalid_product"]["search"])
    search.click_button_search()
    # 7. Verify 'SEARCHED PRODUCTS' is visible
    search.close_ads_if_visible()
    expect(search.verify_banner_searched_products()).to_be_visible()
    # 8. Verify all the products related to search are visible
    assert search.verify_product_results_count() == 0
    
def test_keyword_search_product(home):
    # fixture home page (step 1-3)
    search = ProductsPage(home)
    # 4. Click on 'Products' button
    search.click_button_products()
    # 5. Verify user is navigated to ALL PRODUCTS page successfully
    search.close_ads_if_visible()
    expect(search.verify_banner_all_products()).to_be_visible()
    # 6. Enter product name in search input and click search button
    search.fill_product_name(SEARCH_DATA["keyword_product"]["search"])
    search.click_button_search()
    # 7. Verify 'SEARCHED PRODUCTS' is visible
    search.close_ads_if_visible()
    expect(search.verify_banner_searched_products()).to_be_visible()
    # 8. Verify all the products related to search are visible
    for result in SEARCH_DATA["keyword_product"]["results"]:
        search.hover_products(result)
        expect(search.verify_search_results(result)).to_be_visible()