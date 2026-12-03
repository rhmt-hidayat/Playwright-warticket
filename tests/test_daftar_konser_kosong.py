# Penerapan page route
import pytest
from playwright.sync_api import Page, Route, expect

WARTICKET = "https://padepokanqa.com/warticket"

@pytest.mark.dummy
def test_daftar_konser_kosong(page: Page) -> None:
    def kosong(route: Route) -> None:
        route.fulfill(status=200, json={"data": []})

    page.route("**/api/warticket/v2/concerts*", kosong)
    page.goto(WARTICKET)
    expect(page.get_by_text("Tidak ada konser")).to_be_visible()