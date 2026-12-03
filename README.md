# Latihan Automation WarTicket (Playwright Python)

Starter project untuk [Automation Testing Padepokan QA](https://padepokanqa.com/lab-automation).
Kerjakan modul satu per satu, jalankan test-nya sampai hijau, lalu tempel isi file test-nya di langkah **Uji AI**.

## Prasyarat

- Python 3.11 atau lebih baru
- VS Code (atau editor lain)

## Pasang

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pip install pytest-base-url
```
# Record
python -m playwright codegen "https://padepokanqa.com/warticket?ruang=p57955d7yvan"

## Jalankan

```bash
pytest                 # semua test, tanpa membuka jendela browser
pytest --headed        # sambil melihat browser
pytest -k beranda      # hanya test yang namanya memuat "beranda"
pytest -m smoke        # hanya test bertanda @pytest.mark.smoke
pytest -m regress -v   # hanya test bertanda @pytest.mark.regress
pytest -m login --headed --slowmo 1000
```

Screenshot dan trace test yang gagal tersimpan di folder `test-results/`.
Buka trace dengan `playwright show-trace test-results/<nama>/trace.zip`.

## Struktur

```text
conftest.py          fixture bersama (fixture warticket membuka WarTicket di ruangmu)
pytest.ini           pengaturan pytest
pages/               Page Object (Modul 8)
tests/               file test, satu file per halaman / fitur
```

## Ruang latihan

WarTicket menyimpan data (akun, stok, pesanan) per **ruang**. Isi `RUANG` di `conftest.py` dengan kode ruang
pribadimu agar test UI dan request API memakai data yang sama. Peserta kelas automation bisa memilih mode
**Bersih** (tanpa bug) atau **Regresi** di halaman Automation Testing (kartu "WarTicket latihanmu").

Akun contoh: `budi@warticket.test` / `Budi12345`.

## Report
pip install pytest-html
pytest --html=laporan.html --tracing=retain-on-failure --screenshot=only-on-failure

## CICD
name: test
on: [push]
jobs:
  e2e:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.12" }
      - run: pip install pytest-playwright pytest-html
      - run: playwright install --with-deps chromium
      - run: pytest --html=laporan.html
