import pytest
from playwright.sync_api import Page, expect


@pytest.mark.parametrize(
    "kategori, jumlah, total",
    [
        ("cat1", 1, "Rp2.500.000"),
        ("cat2", 2, "Rp3.000.000"),
        ("cat3", 3, "Rp2.250.000"),
    ],
)

@pytest.mark.dummy
def test_total_per_kategori(warticket: Page, kategori: str, jumlah: int, total: str) -> None:
    warticket.get_by_test_id("konser-harmoni-nusantara").click()
    warticket.get_by_test_id(f"kategori-{kategori}").click()
    warticket.get_by_label("Jumlah Tiket").fill(str(jumlah))
    # expect(warticket.locator("#total")).to_have_text(total)
    expect(warticket.get_by_test_id("txtCheckoutTotal")).to_have_text(total)