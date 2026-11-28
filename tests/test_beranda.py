import re

import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
def test_judul_beranda(warticket: Page) -> None:
    """Memastikan halaman beranda WarTicket memiliki judul yang benar."""
    expect(warticket).to_have_title(re.compile("WarTicket"))
