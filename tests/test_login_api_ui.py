
import json
import pytest

from playwright.sync_api import Playwright, Page, expect


API = "https://padepokanqa.com/api/warticket/v2/"
UI = "https://padepokanqa.com/warticket"

RUANG = "KODE_RUANGMU"

# Ganti dengan key Local Storage yang ditemukan di browser
TOKEN_STORAGE_KEY = "accessToken"


@pytest.mark.dummy
def test_login_api_ui(
    playwright: Playwright,
    warticket: Page
) -> None:

    # =====================================
    # 1. LOGIN MELALUI API
    # =====================================

    api = playwright.request.new_context(
        base_url=API,
        extra_http_headers={
            "X-Room": RUANG
        }
    )

    try:
        # Kirim request login
        res = api.post(
            "auth/login",
            data={
                "email": "budi@warticket.test",
                "password": "Budi12345"
            }
        )

        # Validasi response API
        assert res.status == 200

        response_data = res.json()

        assert "token" in response_data

        token = response_data["token"]

        assert token is not None
        assert token != ""

        # =====================================
        # 2. INTEGRASI TOKEN API KE BROWSER
        # =====================================

        # Masukkan token sebelum halaman UI dimuat
        warticket.add_init_script(
            f"""
            window.localStorage.setItem(
                {json.dumps(TOKEN_STORAGE_KEY)},
                {json.dumps(token)}
            );
            """
        )

        # Buka halaman WarTicket
        warticket.goto(
            f"{UI}?ruang={RUANG}"
        )

        # =====================================
        # 3. VERIFIKASI LOGIN MELALUI UI
        # =====================================

        # Tombol login tidak boleh muncul
        expect(
            warticket.get_by_test_id("btnHeaderLogin")
        ).not_to_be_visible(timeout=10000)

    finally:
        api.dispose()
