
from pages import home_page
from pages.products_page import ProductsPage

def test_products_page(home_page):
    products_page = ProductsPage(home_page.page)
    # Click on the "Products" link
    home_page.click_products_links()

    # Verify that the "Products" page is loaded
    products_page.verify_products_page_loaded()

    # Verify that products are displayed on the Products page
    products_page.verify_products_displayed()

    # Click on the "View Product" button for the first product
    products_page.click_product_view_button()

    # Verify that the Product Details page is loaded
    products_page.verify_product_details_page_loaded()

    # Verify that product details are displayed correctly
    products_page.verify_product_details()

def test_search_products(home_page):
    
    products_page = ProductsPage(home_page.page)



    # Click on the "Products" link
    home_page.click_products_links()

    # Verify that the "Products" page is loaded
    products_page.verify_products_page_loaded()

    # Search for a product by name
    products_page.search_product_by_name("Blue")


    # Verify that the searched products header is visble
    products_page.verify_searched_products_header_visibility()

    # Verify that the searched products names are properly displayed
    products_page.verify_search_results_contains("Blue")
   