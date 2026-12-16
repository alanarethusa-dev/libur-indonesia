# libur-indonesia

[English](README.md) | [Bahasa Indonesia](README.id.md)

Pustaka Python untuk data **hari libur nasional** dan **cuti bersama** di Indonesia. Data diambil dari *Surat Keputusan Bersama (SKB) 3 Menteri*: Menteri Agama, Menteri Ketenagakerjaan, dan Menteri Pendayagunaan Aparatur Negara dan Reformasi Birokrasi.

- Ditulis dalam Python 3.10+ tanpa dependensi tambahan
- Data disertakan sebagai berkas JSON, satu per tahun, dengan dasar hukum dan tautan sumber
- Mendukung pemeriksaan tipe statis (`py.typed`)

## Instalasi

```bash
pip install libur-indonesia
```

## Penggunaan

```python
from datetime import date
import libur_indonesia as libur

libur.is_holiday(date(2026, 8, 17))          # True
libur.get_holiday(date(2026, 8, 17)).name    # 'Proklamasi Kemerdekaan'

# Secara bawaan, cuti bersama disertakan. Kecualikan jika hanya perlu libur nasional.
libur.is_holiday(date(2026, 12, 24))                              # True (cuti bersama)
libur.is_holiday(date(2026, 12, 24), include_cuti_bersama=False)  # False

libur.is_working_day(date(2026, 8, 18))      # True (Senin–Jumat dan bukan hari libur)
libur.next_holiday(date(2026, 12, 25))       # Holiday(date=2027-01-01, name='Tahun Baru 2027 Masehi', ...)

for h in libur.holidays(2027):
    print(h.date, h.type, h.name)

libur.available_years()                      # [2025, 2026, 2027]
```

`Holiday` adalah dataclass yang tidak dapat diubah (`frozen`) dengan atribut `date`, `name`, dan `type` (`"libur_nasional"` atau `"cuti_bersama"`), serta properti `is_cuti_bersama`. Jika data untuk tahun yang diminta tidak tersedia, pustaka akan memunculkan `ValueError`.

## Cakupan data

| Tahun | Libur nasional | Cuti bersama | Dasar hukum |
|------|---------------:|-------------:|-------------|
| 2025 | 17 | 11 | SKB No. 1017/2024, 2/2024, 2/2024, beserta perubahan Agustus 2025 yang menambahkan 18 Agustus |
| 2026 | 17 | 8 | SKB No. 1497/2025, 2/2025, 5/2025 |
| 2027 | 18 | 8 | SKB No. 1205/2026, 3/2026, 2/2026 |

Tautan sumber untuk setiap tahun ada di masing-masing berkas JSON dalam [`src/libur_indonesia/data/`](src/libur_indonesia/data/).

Pada 2027 ada dua hari libur Isra Mikraj (1448 H pada 5 Januari dan 1449 H pada 26 Desember) karena kalender Hijriah sekitar 11 hari lebih pendek daripada kalender Masehi.

Akhir pekan tidak dicantumkan. Hari libur daerah dan hari libur yang ditetapkan untuk satu kesempatan saja (misalnya hari pemilihan umum) tidak disertakan kecuali tercantum dalam SKB.

## Kontribusi

Pemerintah menerbitkan SKB untuk tahun berikutnya sekitar bulan September. Untuk menambahkan satu tahun, buat satu berkas JSON:

1. Salin salah satu berkas dalam `src/libur_indonesia/data/` menjadi `<tahun>.json`.
2. Isi tanggal berdasarkan SKB resmi (setneg.go.id, setkab.go.id, atau kemenpan.go.id), beserta `legal_basis` dan `sources`.
3. Tambahkan jumlah hari libur dan cuti bersama yang diharapkan ke `EXPECTED` di `tests/test_libur.py`, lalu jalankan `pytest`.

Jika pemerintah mengubah SKB selama tahun berjalan, silakan buka issue atau pull request yang menyertakan tautan resmi.

## Pengembangan

```bash
pip install -e ".[test]"
pytest
```

## Lisensi

MIT
