import re

import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
def test_judul_beranda(page: Page) -> None:
    """Memastikan halaman beranda WarTicket memiliki judul yang benar."""

    # Membuka halaman WarTicket
    page.goto(
        "https://padepokanqa.com/warticket?ruang=p57955d7yvan"
    )

    expect(page).to_have_title(re.compile("WarTicket"))
