"""UI regression scenarios covering catalogue, filters, product, cart, auth, contact, and navigation."""
import re

import pytest
from playwright.sync_api import expect

from pages.account_page import AccountPage
from pages.contact_page import ContactPage
from pages.home_page import HomePage
from pages.login_page import LoginPage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_search_without_matches_shows_empty_state(page):
    """Goal: explain an unsuccessful product search.
    Precondition: the site has loaded its catalogue.
    Expected: a no-results message and an empty product list."""
    home = HomePage(page).open().search("zzz-no-such-tool")
    expect(home.no_results).to_contain_text("There are no products found.")
    expect(home.product_names).to_have_count(0)


@pytest.mark.parametrize("order", ["price,asc", "price,desc"])
def test_catalogue_sorts_prices_in_both_directions(page, order):
    """Goal: sorting rearranges the displayed catalogue.
    Precondition: the catalogue is available.
    Expected: prices follow the selected direction."""
    home = HomePage(page).open().sort_by(order)
    expect(home.sorting_completed).to_be_visible()
    prices = home.prices()
    assert len(prices) > 1, prices
    assert prices == sorted(prices, reverse=order == "price,desc"), prices


def test_product_details_show_the_selected_item(page):
    """Goal: opening a card displays its product details.
    Precondition: the catalogue contains Combination Pliers.
    Expected: matching name, a positive price, and default quantity one."""
    product = HomePage(page).open().open_product("Combination Pliers")
    expect(product.name).to_contain_text("Combination Pliers")
    expect(product.quantity).to_have_value("1")
    assert product.price() > 0


def test_cart_total_matches_the_selected_product_and_quantity(page):
    """Goal: cart displays the correct totals.
    Precondition: a fresh cart and Combination Pliers in the catalogue.
    Expected: the correct product and quantity, with total equal to unit price times two."""
    product = HomePage(page).open().open_product("Combination Pliers")
    unit_price = product.price()
    product.add_to_cart(quantity=2)
    expect(product.cart_quantity).to_have_text("2")
    cart = product.go_to_cart()
    expect(cart.product_titles).to_have_text(["Combination Pliers"])
    expect(cart.quantities).to_have_value("2")
    expect(cart.line_prices).to_have_count(1)
    expect(cart.total).not_to_be_empty()
    assert cart.line_totals() == pytest.approx([unit_price * 2])
    assert cart.total_value() == pytest.approx(unit_price * 2)


def test_empty_login_form_shows_both_required_field_errors(page):
    """Goal: validate the required login fields.
    Precondition: the login form is blank.
    Expected: email and password both show a required field error."""
    login = LoginPage(page).open().login("", "")
    expect(login.email_error).to_have_text("Email is required")
    expect(login.password_error).to_have_text("Password is required")


def test_saved_session_opens_the_users_account(logged_in_page):
    """Goal: a saved session grants access to the account.
    Precondition: the user fixture is authenticated.
    Expected: the account title and the registered user's name appear."""
    account = AccountPage(logged_in_page).open()
    expect(account.title).to_have_text("My account")
    expect(account.nav_menu).to_contain_text("QA Bot")
    expect(account.nav_profile).to_be_visible()


def test_contact_form_rejects_invalid_email(page):
    """Goal: reject an invalid contact email address.
    Precondition: the contact form is available.
    Expected: the email field shows an invalid format error on submit."""
    contact = ContactPage(page).open()
    contact.email.fill("invalid-email")
    contact.submit()
    expect(contact.email_error).to_have_text("Email format is invalid")


def test_price_slider_max_twenty_filters_products_within_budget(page):
    """Goal: filter products by lowering the maximum price slider.
    Precondition: the catalogue is loaded with default price range 1 to 100.
    Expected: slider value becomes 20 and every displayed product costs at most $20."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    expected_names = home.lower_max_price(steps=4)
    expect(home.price_slider_max).to_have_attribute("aria-valuenow", "20")
    expect(home.product_names).to_have_text(expected_names)
    prices = home.prices()
    assert prices, "price filter returned no products"
    assert all(price <= 20 for price in prices), prices


def test_category_filter_pliers_shows_only_matching_products(page):
    """Goal: filter the product grid using a category checkbox.
    Precondition: the catalogue and category filters are visible on the home page.
    Expected: Pliers checkbox is checked, all returned items belong to Pliers, and non-Pliers tools are excluded."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    products = home.filter_by_category("Pliers")
    expected_names = [product["name"] for product in products]
    expect(home.category_checkbox("Pliers")).to_be_checked()
    expect(home.product_names).to_have_text(expected_names)
    displayed_names = home.product_names.all_inner_texts()
    assert products, "category filter returned no products"
    assert all(product["category"]["name"] == "Pliers" for product in products), products
    assert "Combination Pliers" in displayed_names
    assert "Claw Hammer" not in displayed_names


def test_contact_attachment_with_content_is_rejected(page, tmp_path):
    """Goal: upload a file on the contact form and enforce the 0-byte attachment rule.
    Precondition: a non-empty .txt file and valid contact form fields (without submitting spam).
    Expected: submission is rejected with exactly the error 'File should be empty.'."""
    attachment = tmp_path / "note.txt"
    attachment.write_text("not empty", encoding="utf-8")
    contact = (
        ContactPage(page)
        .open()
        .fill_form(
            first="QA",
            last="Bot",
            email="qa@example.com",
            subject="webmaster",
            message="Automated test message from our group, long enough to pass the validation rule.",
        )
        .attach(attachment)
        .submit()
    )
    expect(contact.errors).to_have_text(["File should be empty."])


def test_footer_github_link_opens_repository_in_new_tab(page):
    """Goal: open the Toolshop GitHub repository from the footer in a new browser tab.
    Precondition: the home page footer is rendered.
    Expected: a new tab opens pointing to the practice-software-testing GitHub repository and the shop stays open."""
    home = HomePage(page).open()
    popup = home.open_footer_github()
    try:
        expect(popup).to_have_url(re.compile(r"github\.com/testsmith-io/practice-software-testing"))
        expect(home.product_names.first).to_be_visible()
    finally:
        popup.close()
