import re
import time
import pytest
from playwright.sync_api import Page, expect

@pytest.mark.regress
@pytest.mark.tiket
def test_pilih_konser(warticket: Page) -> None:
    # Pilih tiket konser
    warticket.get_by_test_id("konser-harmoni-nusantara").click()

    # Pilih CAT 2
    warticket.get_by_test_id("kategori-cat2").click()
    warticket.get_by_role("radio", name="CAT 2 Sisa 20 Tribun Samping").check()

    # Jumlah 2 tiket
    warticket.get_by_label("Jumlah Tiket").fill("2")

    # Assert : harga sesuai
    expect(warticket.locator("#total")).to_have_text("Rp3.000.000")
    expect(warticket.get_by_test_id("txtCheckoutTotal")).to_be_visible()

@pytest.mark.regress
@pytest.mark.tiket
def test_total_dua_tiket(warticket: Page) -> None:

    # Pilih tiket konser
    warticket.get_by_test_id("konser-harmoni-nusantara").click()

    # Identifikasi radio button CAT 2
    cat2_radio = warticket.locator(
        'input[type="radio"][name="kategori"][value="cat2"]'
    )

    # Pilih kategori CAT 2
    warticket.get_by_text("CAT 2", exact=True).click()

    # Validasi kategori sudah terpilih
    expect(cat2_radio).to_be_checked()

    # Ambil harga dari atribut data-harga
    ticket_price = int(
        cat2_radio.get_attribute("data-harga")
    )

    # Input jumlah tiket
    quantity = 2
    warticket.get_by_label("Jumlah Tiket").fill(str(quantity))
    time.sleep(2)

    # Hitung expected total
    expected_total = ticket_price * quantity

    # Format Rupiah
    expected_total_text = (
        f"Rp{expected_total:,}".replace(",", ".")
    )

    # Assert total harga
    expect(
        warticket.get_by_test_id("txtCheckoutTotal")
    ).to_have_text(expected_total_text, timeout=30000)
