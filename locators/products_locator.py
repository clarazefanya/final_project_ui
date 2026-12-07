class ProductsLocator:
    button_products = " Products"  #page.get_by_role("listitem").filter(has_text=" Products").get_by_role("link")
    banner_all_products = ("heading", "All Products", True) #page.get_by_role("heading", name="All Products", exact=True)
    input_search = ("Search Product", True)  #page.get_by_placeholder("Search Product", exact=True)
    button_search = "#submit_search" #page.locator("#submit_search")
    banner_searched_products = ("heading", "Searched Products", True) #page.get_by_role("heading", name="Searched Products", exact=True)
