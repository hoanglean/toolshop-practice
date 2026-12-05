import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage


@pytest.mark.ui
def test_contact_without_subject_shows_error(page):
    """Goal: contact form requires a subject. Precondition: none. Expected: error message 'Subject is required' appears."""
    contact = ContactPage(page).open()
    contact.first_name.fill("John")
    contact.last_name.fill("Doe")
    contact.email.fill("john.doe@example.com")
    contact.message.fill("Hello, this is a test message that contains more than fifty characters to pass length check.")
    contact.submit()
    expect(contact.subject_error).to_have_text("Subject is required")


@pytest.mark.ui
def test_contact_attachment_with_content_is_rejected(page, tmp_path):
    """Goal: Toolshop only accepts an empty attachment (0 bytes).
    Precondition: a non-empty .txt file and valid contact form fields.
    Expected: the error 'File should be empty.' appears and nothing is sent."""
    note = tmp_path / "note.txt"
    note.write_text("not empty", encoding="utf-8")
    contact = ContactPage(page).open().fill_form(
        "QA",
        "Bot",
        "qa@example.com",
        "webmaster",
        "Automated test message that is long enough to pass validation.",
    )
    contact.attach(note).submit()
    expect(contact.errors).to_have_text(["File should be empty."])
