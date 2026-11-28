import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage


@pytest.mark.ui
def test_contact_without_subject_shows_error(page):
    """AI draft: test contact form validation without subject."""
    contact = ContactPage(page).open()
    contact.first_name.fill("John")
    contact.last_name.fill("Doe")
    contact.email.fill("john.doe@example.com")
    contact.message.fill("Hello, this is a test message that contains more than fifty characters to pass length check.")
    contact.submit()
    expect(contact.subject_error).to_be_visible()
