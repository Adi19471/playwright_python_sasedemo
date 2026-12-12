
from pages.login_page import LoginPage

def test_valid_login(page):

    login = LoginPage(page)

    login.open_application()

    login.login("standard_user", "secret_sauce")

    assert "inventory.html" in page.url

    print("Login successful!")
