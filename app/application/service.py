from app.domain.mahasiswa import Mahasiswa, NotFoundError


class MahasiswaService:
    """Use case CRUD. Repository disuntikkan dari luar."""

    def __init__(self, repo):
        self.repo = repo

    def daftar(self):
        return self.repo.semua()

    def ambil(self, id):
        mahasiswa = self.repo.cari(id)
        if mahasiswa is None:
            raise NotFoundError("Mahasiswa tidak ditemukan")
        return mahasiswa

    def tambah(self, data):
        return self.repo.simpan(Mahasiswa.buat(data))

    def ubah(self, id, data):
        self.ambil(id)
        return self.repo.simpan(Mahasiswa.buat(data, id))

    def hapus(self, id):
        self.ambil(id)
        self.repo.hapus(id)
