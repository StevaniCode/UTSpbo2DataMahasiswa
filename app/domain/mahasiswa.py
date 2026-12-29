from dataclasses import dataclass


class ValidationError(ValueError):
    pass


class DuplicateNimError(Exception):
    pass


class NotFoundError(Exception):
    pass


def _teks(nilai, nama, maks):
    if not isinstance(nilai, str) or not nilai.strip():
        raise ValidationError(f"{nama} wajib diisi")
    nilai = nilai.strip()
    if len(nilai) > maks or "\x00" in nilai:
        raise ValidationError(f"{nama} tidak valid (maksimal {maks} karakter)")
    return nilai


@dataclass
class Mahasiswa:
    nim: str
    nama: str
    jurusan: str
    ipk: float
    id: int | None = None

    @classmethod
    def buat(cls, data, id=None):
        ipk = data.get("ipk")
        try:
            if isinstance(ipk, bool):
                raise ValueError
            ipk = float(ipk)
        except (TypeError, ValueError, OverflowError):
            raise ValidationError("IPK harus berupa angka") from None
        if not 0 <= ipk <= 4:
            raise ValidationError("IPK harus antara 0 dan 4")
        return cls(_teks(data.get("nim"), "NIM", 20), _teks(data.get("nama"), "Nama", 100),
                   _teks(data.get("jurusan"), "Jurusan", 100), ipk, id)
