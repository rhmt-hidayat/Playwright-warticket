import re

import pytest
from playwright.sync_api import Page, expect

@pytest.mark.smoke
@pytest.mark.beranda
def test_judul_beranda(page: Page) -> None:
    """Memastikan halaman beranda WarTicket memiliki judul yang benar."""

    # Membuka halaman WarTicket
    page.goto(
        "https://padepokanqa.com/warticket?ruang=p57955d7yvan"
    )

    expect(page).to_have_title(re.compile("WarTicket"))

# Penerapan confest login
@pytest.mark.smoke
@pytest.mark.beranda
def test_buka_detail_konser(sudah_login: Page) -> None:
    # Arrange: beranda sudah terbuka lewat fixture warticket

    # Act: klik kartu konser
    sudah_login.get_by_test_id("konser-harmoni-nusantara").click()

    # Assert: validasi judul konser
    expect(
        sudah_login.get_by_role("heading", level=1)
    ).to_have_text("Konser Harmoni Nusantara 2026")

@pytest.mark.beranda
def test_pesanan_saya_terbuka(sudah_login: Page) -> None:
    sudah_login.get_by_role("link", name="Pesanan Saya").click()
    expect(sudah_login.get_by_role("heading", name="Pesanan Saya")).to_be_visible()
