class SecureAreaPage:
    def __init__(self, page):
        self.page = page
    def logout(self):
        self.page.click("a.button.secondary")
    def get_flash_message(self):
        return self.page.locator("#flash").inner_text()