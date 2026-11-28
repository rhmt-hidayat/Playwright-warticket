import re

import pytest
from playwright.sync_api import Page, expect


@pytest.mark.regress
def test_buka_detail_konser(warticket: Page) -> None:
    # Arrange: beranda sudah terbuka lewat fixture warticket

    # Act: klik kartu konser
    warticket.get_by_test_id("konser-harmoni-nusantara").click()

    # Assert: validasi judul konser
    expect(
        warticket.get_by_role("heading", level=1)
    ).to_have_text("Konser Harmoni Nusantara 2026")