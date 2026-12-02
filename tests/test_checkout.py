
import re
import time
import pytest
from playwright.sync_api import Page, expect

@pytest.mark.regress
@pytest.mark.checkout
def test_bayar_tunggu(warticket: Page) -> None:

    # Klik tombol masuk
    expect(
        warticket.get_by_test_id("btnHeaderLogin")
    ).to_be_visible()
    warticket.get_by_test_id("btnHeaderLogin").click()

    # Login menggunakan akun valid
    warticket.get_by_role("link", name="Masuk").click()
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    warticket.get_by_test_id("inputLoginPassword").fill("Budi12345")
    warticket.get_by_role("button", name="Masuk").click()

    # Verifikasi login berhasil
    expect(warticket.get_by_test_id("btnHeaderLogin")).not_to_be_visible()

    # Pilih tiket konser
    warticket.get_by_test_id("konser-harmoni-nusantara").click()

    # Identifikasi radio button CAT 3
    cat3_radio = warticket.locator('input[type="radio"][name="kategori"][value="cat3"]')

    # Pilih kategori CAT 3
    warticket.get_by_text("CAT 3", exact=True).click()

    # Validasi kategori terpilih
    expect(cat3_radio).to_be_checked()

    # Verifikasi checkout summary
    expect(warticket.get_by_test_id("txtCheckoutSummary")).to_be_visible()

    # Input jumlah tiket
    quantity = 2
    warticket.get_by_test_id("inputCheckoutQuantity").fill(str(quantity))

    # note : perbaikan get info harga sama jumlah tiket trus harga dikali jumlah tiket samain sama total bayar
    # Verifikasi total checkout
    expect(warticket.get_by_test_id("txtCheckoutTotal")).to_be_visible()

    # Klik tombol checkout
    warticket.get_by_test_id("btnCheckoutSubmit").click()

    # Validasi pesanan dibuat
    expect(warticket.get_by_role(
            "link",
            name="Lihat Pesanan Saya →"
        )).to_be_visible()

    # Lihat pesanan saya
    warticket.get_by_role(
        "link",
        name="Lihat Pesanan Saya →"
    ).click()

    # Validasi halaman Pesanan Saya
    expect(
        warticket.get_by_role(
            "heading",
            name="Pesanan Saya"
        )
    ).to_be_visible()

    expect(
        warticket.get_by_role(
            "heading",
            name="Daftar Pesanan"
        )
    ).to_be_visible(timeout=30000)

    # Ambil pesanan terbaru secara dinamis
    order_cards = warticket.locator(
        '[data-testid^="pesanan-"]'
    )

    expect(order_cards.first).to_be_visible(timeout=30000)

    latest_order = order_cards.first

    # Ambil ID pesanan
    order_test_id = latest_order.get_attribute("data-testid")

    print(f"Order terbaru: {order_test_id}")

    # Verifikasi status pembayaran "Menunggu pembayaran"
    order_status = latest_order.get_by_test_id(
        "badgeOrderStatus"
    )

    expect(order_status).to_be_visible()
    expect(order_status).to_have_text("Menunggu Pembayaran")

    # Verifikasi timer pembayaran
    payment_timer = latest_order.get_by_test_id("timer")

    expect(payment_timer).to_be_visible()
    expect(payment_timer).to_have_text(
        re.compile(r"^\d{2}:[0-5]\d$")
    )

    # Verifikasi countdown berjalan
    timer_before = payment_timer.inner_text()

    expect(payment_timer).not_to_have_text(
        timer_before,
        timeout=5000
    )


@pytest.mark.regress
@pytest.mark.checkout
def test_bayar_lunas(warticket: Page) -> None:
    # Klik tombol masuk
    expect(
        warticket.get_by_test_id("btnHeaderLogin")
    ).to_be_visible()
    warticket.get_by_test_id("btnHeaderLogin").click()

    # Login menggunakan akun valid
    warticket.get_by_role("link", name="Masuk").click()
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    warticket.get_by_test_id("inputLoginPassword").fill("Budi12345")
    warticket.get_by_role("button", name="Masuk").click()

    # Verifikasi login berhasil
    expect(warticket.get_by_test_id("btnHeaderLogin")).not_to_be_visible()

    # Pilih tiket konser
    warticket.get_by_test_id("konser-harmoni-nusantara").click()

    # Identifikasi radio button CAT 3
    cat3_radio = warticket.locator('input[type="radio"][name="kategori"][value="cat3"]')

    # Pilih kategori CAT 3
    warticket.get_by_text("CAT 3", exact=True).click()

    # Validasi kategori terpilih
    expect(cat3_radio).to_be_checked()

    # Verifikasi checkout summary
    expect(warticket.get_by_test_id("txtCheckoutSummary")).to_be_visible()

    # Input jumlah tiket
    quantity = 2
    warticket.get_by_test_id("inputCheckoutQuantity").fill(str(quantity))

    # Verifikasi total checkout
    expect(warticket.get_by_test_id("txtCheckoutTotal")).to_be_visible()

    # Klik tombol checkout
    warticket.get_by_test_id("btnCheckoutSubmit").click()

    # Validasi pesanan dibuat
    expect(warticket.get_by_role(
            "link",
            name="Lihat Pesanan Saya →"
        )).to_be_visible()

    # Lihat pesanan saya
    warticket.get_by_role(
        "link",
        name="Lihat Pesanan Saya →"
    ).click()

    # Validasi halaman Pesanan Saya
    expect(
        warticket.get_by_role(
            "heading",
            name="Pesanan Saya"
        )
    ).to_be_visible()

    expect(
        warticket.get_by_role(
            "heading",
            name="Daftar Pesanan"
        )
    ).to_be_visible(timeout=30000)

    # Ambil pesanan terbaru secara dinamis
    order_cards = warticket.locator(
        '[data-testid^="pesanan-"]'
    )

    expect(order_cards.first).to_be_visible(timeout=30000)

    latest_order = order_cards.first

    # Ambil ID pesanan
    order_test_id = latest_order.get_attribute("data-testid")

    print(f"Order terbaru: {order_test_id}")

    # Verifikasi status pembayaran "Menunggu pembayaran"
    order_status = latest_order.get_by_test_id(
        "badgeOrderStatus"
    )

    expect(order_status).to_be_visible()
    expect(order_status).to_have_text("Menunggu Pembayaran")

    # Verifikasi timer pembayaran
    payment_timer = latest_order.get_by_test_id("timer")

    expect(payment_timer).to_be_visible()
    expect(payment_timer).to_have_text(
        re.compile(r"^\d{2}:[0-5]\d$")
    )

    # Verifikasi countdown berjalan
    timer_before = payment_timer.inner_text()

    expect(payment_timer).not_to_have_text(
        timer_before,
        timeout=5000
    )

    # Klik tombol Bayar
    pay_button = latest_order.get_by_test_id("btnOrderPay")

    expect(pay_button).to_be_visible()
    expect(pay_button).to_be_enabled()

    pay_button.click()

    # Verifikasi status berubah menjadi Lunas
    expect(order_status).to_have_text(
        "Lunas",
        timeout=10000
    )