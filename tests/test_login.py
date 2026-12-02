import pytest
from playwright.sync_api import Page, expect

@pytest.mark.login
def test_valid_user(warticket: Page) -> None:
    """Memastikan user berhasil login dan nama tampil di header."""

    # Arrange: membuka halaman Masuk
    warticket.get_by_role("link", name="Masuk").click()

    # Act: mengisi email dan password melalui label
    warticket.get_by_label("Email").and_(
        warticket.get_by_test_id("inputLoginEmail")
    ).fill("budi@warticket.test")

    warticket.get_by_label("Kata sandi").and_(
        warticket.get_by_test_id("inputLoginPassword")
    ).fill("Budi12345")

    # Act: klik tombol Masuk
    warticket.get_by_role("button", name="Masuk").click()

    # Assert: memastikan nama pengguna tampil di header
    expect(
        warticket.get_by_test_id("btnHeaderProfile")
    ).to_contain_text("Budi")


@pytest.mark.login
def test_cek_profil_user(warticket: Page) -> None:
    # Header pilih menu
    nav = warticket.get_by_role("navigation", name="Menu utama")
    nav.get_by_role("link", name="Pesanan Saya").click()

    # Klik tombol masuk
    expect(warticket.get_by_test_id("btnHeaderLogin")).to_be_visible()
    warticket.get_by_test_id("btnHeaderLogin").click()

    # Mengisi email dan password valid
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    warticket.get_by_test_id("inputLoginPassword").fill("Budi12345")
    warticket.get_by_role("button", name="Masuk").click()

    # Cek profil di beranda
    expect(warticket.get_by_test_id("btnHeaderProfile")).to_be_visible()
    warticket.get_by_test_id("btnHeaderProfile").click()

    # Assertion profil akun
    expect(warticket.get_by_role("heading", name="Profil", exact=True)).to_be_visible()
    warticket.get_by_role("heading", name="Akun kamu").click()
    warticket.get_by_test_id("txtProfileEmail").click()
    expect(warticket.get_by_test_id("txtProfileEmail")).to_be_visible()


@pytest.mark.smoke
@pytest.mark.login
def test_invalid_password(warticket: Page) -> None:
    # Buka beranda + validate button login muncul
    expect(warticket.get_by_test_id("btnHeaderLogin")).to_be_visible()

    # Langkah pertama klik tombol masuk
    warticket.get_by_test_id("btnHeaderLogin").click()

    # Validasi form login terbuka
    expect(warticket.get_by_role("heading", name="Masuk", exact=True)).to_be_visible()
    expect(warticket.get_by_role("heading", name="Masuk ke WarTicket")).to_be_visible()
    expect(warticket.get_by_test_id("inputLoginEmail")).to_be_visible()
    expect(warticket.get_by_test_id("inputLoginPassword")).to_be_visible()
    expect(warticket.get_by_test_id("btnLoginSubmit")).to_be_visible()

    # Mengisi email dan password tidak valid
    # warticket.get_by_test_id("inputLoginEmail").click()
    warticket.get_by_test_id("inputLoginEmail").fill("budi@warticket.test")
    # warticket.get_by_test_id("inputLoginPassword").click()
    warticket.get_by_test_id("inputLoginPassword").fill("12345")

    # Klik button login
    warticket.get_by_test_id("btnLoginSubmit").click()

    # Verifikasi pesan error login
    login_error = warticket.get_by_test_id("txtLoginError")

    expect(login_error).to_be_visible()
    expect(login_error).to_have_text("Email atau kata sandi salah.")

    # Cek pengguna belum login
    expect(warticket.get_by_test_id("btnHeaderLogin")).to_be_visible()

    # Form login masih terbuka
    expect(warticket.get_by_test_id("inputLoginEmail")).to_be_visible()
    expect(warticket.get_by_test_id("inputLoginPassword")).to_be_visible()

    # Tombol submit masih tersedia
    expect(warticket.get_by_test_id("btnLoginSubmit")).to_be_visible()
