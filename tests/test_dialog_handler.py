from playwright.sync_api import sync_playwright


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://www.w3schools.com/jsref/tryit.asp?filename=tryjsref_alert")

        def handle_dialog(dialog):
            print(f"Dialog message:{dialog.message}")
            dialog.accept()

        page.on("dialog", handle_dialog)
        frame = page.frame_locator("#iframeResult")
        frame.locator("text=Try it").click()

        context.close()
        browser.close()


if __name__ == "__main__":
    main()