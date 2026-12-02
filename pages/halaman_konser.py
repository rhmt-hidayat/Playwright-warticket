from playwright.sync_api import Page

class HalamanKonser:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.jumlah = page.get_by_label("Jumlah Tiket")
        self.total = page.locator("#total")
        self.tombol_checkout = page.get_by_role("button", name="Checkout")

    def buka(self, konser_id: str) -> None:
        self.page.get_by_test_id(f"konser-{konser_id}").click()

    def pilih_kategori(self, kategori_id: str) -> None:
        self.page.get_by_test_id(f"kategori-{kategori_id}").click()

    def ubah_jumlah(self, jumlah: int) -> None:
        self.jumlah.fill(str(jumlah))

    def checkout(self) -> None:
        self.tombol_checkout.click()

    # Menggabungkan input jumlah dan checkout
    def pesan_tiket(self, jumlah: int) -> None:
        self.ubah_jumlah(str(jumlah))
        self.checkout()