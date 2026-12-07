from locators.auth_locator import LoginLocator
from locators.products_locator import ProductsLocator


class ProductsPage:
	# init browser
    def __init__(self, page):
        self.page = page
        
    # close ads jika ada
    def close_ads_if_visible(self):
        # jika url mengandung "#google_vignette", mouse click di halaman luar kotak iklan
        if "#google_vignette" in self.page.url:
            self.page.mouse.click(10, 10)

    # Click on 'Products' button
    def click_button_products(self):
        self.page.get_by_role("listitem").filter(has_text=ProductsLocator.button_products).get_by_role("link").click()
    
    # Verify user is navigated to ALL PRODUCTS page successfully
    def verify_banner_all_products(self):
        return self.page.get_by_role(ProductsLocator.banner_all_products[0], name=ProductsLocator.banner_all_products[1], exact=ProductsLocator.banner_all_products[2])

    # Enter product name in search input
    def fill_product_name(self, search):
        self.page.get_by_placeholder(ProductsLocator.input_search[0], exact=ProductsLocator.input_search[1]).fill(search)
        
    #  Click search button
    def click_button_search(self):
        self.page.locator(ProductsLocator.button_search).click()
    
    #  Verify 'SEARCHED PRODUCTS' is visible
    def verify_banner_searched_products(self):
        return self.page.get_by_role(ProductsLocator.banner_searched_products[0], name=ProductsLocator.banner_searched_products[1], exact=ProductsLocator.banner_searched_products[2])
    
    # Verify all the products related to search are visible
    # 1. arahkan kursor ke product
    def hover_products(self, product_name):
        self.page.locator("div.product-image-wrapper").filter(has_text=product_name).hover()
    # 2. verify nama product    
    def verify_search_results(self, result):
        return self.page.locator("div.product-image-wrapper").filter(has_text=result).get_by_text(result, exact=True).first
    
    # Verify jumlah product yang muncul
    def verify_product_results_count(self):
        return self.page.locator("div.product-image-wrapper").count()