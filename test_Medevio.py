import re
import pytest
from playwright.sync_api import Page, expect


# 1. TEST: Integrita navigačního menu
def test_navigation_links_integrity(page: Page):
    """Ověří, že hlavní navigační odkazy jsou viditelné a odkazují na správné URL."""
    expected_links = [
        ("Pacienti", "/pro-pacienty"),
        ("Lékaři", "/pro-lekare-new"),
        ("Ceník", "/cenik"),
    ]
    for name, href in expected_links:
        link = page.get_by_role("link", name=name, exact=True).first
        expect(link).to_be_visible()
        expect(link).to_have_attribute("href", href)


# 2. TEST: Validace povinných polí kontaktního formuláře
@pytest.mark.parametrize("name, phone, expected_error", [
    ("", "", "Vyplňte prosím jméno a příjmení"),
    ("Jan Novák", "", "Vyplňte prosím telefonní číslo"),
])
def test_contact_form_required_fields(page: Page, name: str, phone: str, expected_error: str):
    """Ověří, že formulář zobrazí správnou chybovou hlášku při chybějícím povinném poli."""
    page.goto("https://www.medevio.cz/#contact-form")
    if name:
        page.get_by_label("Jméno a příjmení").fill(name)
    page.get_by_role("button", name="Odeslat").click()
    expect(page.get_by_text(expected_error)).to_be_visible()


# 3. TEST: Přechod na stránku Pro lékaře
def test_navigate_to_pro_lekare(page: Page):
    """Ověří přechod na stránku pro lékaře a přítomnost klíčového CTA tlačítka."""
    page.get_by_role("link", name="Lékaři", exact=True).first.click()
    expect(page).to_have_url(re.compile(r"/pro-lekare-new"))
    expect(page.get_by_role("link", name="Chci 15min ukázku").first).to_be_visible()
