from pages.base_page import BasePage


class ProductsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        # Locators
        self.products_locator = "div.single-products"
        self.product_view_button_locator = "a[href='/product_details/1']"
        self.product_name = "div.product-information h2"
        self.product_category = "div.product-information p:has-text('Tops')"
        self.product_price = ".product-information > span > span"
        self.availability = "p:has-text('Availability:')"
        self.condition= "p:has-text('Condition:')"
        self.brand = "p:has-text('Brand:')"
        self.search_input = "input[name='search']"
        self.search_button = "button[id='submit_search']"
        self.search_products = "h2:has-text('SEARCHED PRODUCTS')"
        self.product_names =".productinfo p"
        self.add_cart =".product-overlay a.add-to-cart"

    def verify_products_page_loaded(self):
        self.logger.info(
            "Verifying Products page loaded"
        )
        assert "/products" in self.page.url

    def verify_products_displayed(self):
        product_count = self.get_locator_count(self.products_locator)
        assert product_count > 0, "No products are displayed on the Products page"

    def click_product_view_button(self):
        self.click(self.product_view_button_locator)

    def verify_product_details_page_loaded(self):
        self.logger.info(
            "Verifying Product Details page loaded"
        )
        assert "/product_details/1" in self.page.url

    def verify_product_details(self):
        self.verify_visibility(self.product_name)
        self.verify_visibility(self.product_category)
        self.verify_visibility(self.product_price)
        self.verify_visibility(self.availability)
        self.verify_visibility(self.condition)
        self.verify_visibility(self.brand)

    def search_product_by_name(self, product_name):
        self.logger.info(f"Searching for product by name: {product_name}")
        self.fill(self.search_input, product_name)
        self.click(self.search_button)
    def verify_searched_products_header_visibility(self):
        self.logger.info("Verifying searched products are displayed")
        self.verify_visibility(self.search_products)

    def verify_search_results_contains(self,search_term):
        self.logger.info(f"Verifying search results contain: {search_term}")
        product_names = self.get_all_texts(self.product_names)
        assert len(product_names) > 0, ("No search results found")
        for name in product_names:
            assert search_term.lower() in name.lower(), f"Search term '{search_term}' not found in product name '{name}'"

    def add_first_product_to_cart(self):
        self.logger.info("Adding first product to cart")
        first_product = self.page.locator(self.products_locator).first
        first_product.hover()
        first_product.locator(self.add_cart).click()


       
    
      
      