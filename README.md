# UTSpbo2DataMahasiswa

CRUD Data Mahasiswa (Flask, Jinja2, SQLAlchemy).

## Menjalankan di Windows
Pasang Python 3.10+, lalu klik ganda `start.bat`. Pertama kali butuh internet.
Buka http://127.0.0.1:5000. Data tersimpan di `instance/mahasiswa.db` (jangan dihapus).

## Struktur
- `app/domain`: entity dan validasi
- `app/application`: use case
- `app/infrastructure`: SQLAlchemy (SQLite / PostgreSQL)
- `app/presentation`: halaman HTML dan REST API

## API
| Method | URL | Hasil |
|---|---|---|
| GET | /api/mahasiswa | 200 |
| GET | /api/mahasiswa/{id} | 200 / 404 |
| POST | /api/mahasiswa | 201 / 400 / 409 |
| PUT | /api/mahasiswa/{id} | 200 / 400 / 404 / 409 |
| DELETE | /api/mahasiswa/{id} | 200 / 404 |

Body POST/PUT: `{"nim":"23001","nama":"Budi","jurusan":"Informatika","ipk":3.5}`

## Deploy ke Render (stvni.my.id)
1. Push folder ini ke repository GitHub.
2. Di Render: New > Blueprint, pilih repository (membaca `render.yaml`).
3. Di pengelola DNS domain: record `A`, host `@`, nilai `216.24.57.1`; record `CNAME`, host `www`, nilai `<nama-service>.onrender.com`. Hapus record `AAAA` dan record lama untuk `@`/`www`.
4. Di Render: service > Settings > Custom Domains > Verify. HTTPS dibuat otomatis.

Peringatan:
- Database PostgreSQL gratis Render kedaluwarsa setelah 30 hari. Pakai plan berbayar agar data tidak hilang.
- Tidak ada login: siapa pun yang membuka situs dapat mengubah atau menghapus data.
