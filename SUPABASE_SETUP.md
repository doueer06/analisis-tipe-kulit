# Setup Supabase untuk Skinmatch

## 1. Buat schema

1. Buat project di Supabase.
2. Buka **SQL Editor**.
3. Jalankan seluruh isi `supabase_schema.sql`.

Schema tersebut membuat tabel `profiles`, `products`, dan
`analysis_history`, trigger profil dari Supabase Auth, serta Row Level
Security (RLS).

## 2. Pasang secrets lokal

Buat file `.streamlit/secrets.toml` (jangan commit file tersebut):

```toml
SUPABASE_URL = "https://PROJECT_REF.supabase.co"
SUPABASE_ANON_KEY = "sb_publishable_..."
SUPABASE_SECRET_KEY = "sb_secret_..."
```

`SUPABASE_SECRET_KEY` hanya dipakai oleh migrator dan penghapusan akun oleh
admin. Key tersebut tidak boleh ditulis di source code atau dikirim ke browser.

Untuk Streamlit Community Cloud, masukkan tiga nilai yang sama melalui menu
**App settings > Secrets**.

## 3. Migrasikan data lama

Aktifkan virtual environment lalu jalankan:

```powershell
.\.venv\Scripts\python.exe migrate_to_supabase.py --include-users --include-history
```

Migrator bersifat idempotent: produk memakai `source_key`, sedangkan riwayat
lama memakai `legacy_key`, sehingga perintah dapat diulang tanpa menggandakan
data.

Migrator juga mempertahankan 22 riwayat lama yang masih memakai username
`pear` dengan menghubungkannya ke akun saat ini, `pearmelon`.

Opsi `--include-users` membuat akun Supabase Auth menggunakan password yang
saat ini ada di JSON. Setelah verifikasi berhasil, minta semua pengguna
mengganti password dan hentikan penggunaan file JSON lama.

## 4. Jalankan aplikasi

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Jika `SUPABASE_URL` dan key publik belum tersedia, aplikasi otomatis memakai
JSON dan CSV lokal. Jika keduanya tersedia, seluruh operasi aplikasi memakai
Supabase.

## Checklist setelah migrasi

- Login sebagai admin dan user biasa.
- Pastikan jumlah produk 1.001.
- Pastikan riwayat masing-masing user hanya terlihat oleh pemiliknya.
- Uji tambah, edit, dan hapus produk sebagai admin.
- Uji analisis baru dan pastikan hasil masuk ke `analysis_history`.
- Setelah backup dan verifikasi, keluarkan JSON berisi password dari deployment.
