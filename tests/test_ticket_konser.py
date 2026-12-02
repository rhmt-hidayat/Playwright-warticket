# Penerapan POM object
import pytest
from playwright.sync_api import Page, expect
from pages.halaman_konser import HalamanKonser

@pytest.mark.regress
def test_total_dua_tiket(sudah_login: Page) -> None:
    konser = HalamanKonser(sudah_login)
    konser.buka("harmoni-nusantara")
    konser.pilih_kategori("cat2")
    konser.ubah_jumlah("2")
    expect(konser.total).to_have_text("Rp3.000.000")