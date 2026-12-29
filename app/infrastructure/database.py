import os
from dataclasses import asdict
from pathlib import Path

from sqlalchemy import CheckConstraint, String, create_engine, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

from app.domain.mahasiswa import DuplicateNimError, Mahasiswa


class Base(DeclarativeBase):
    pass


class Row(Base):
    __tablename__ = "mahasiswa"
    __table_args__ = (CheckConstraint("ipk >= 0 AND ipk <= 4"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    nim: Mapped[str] = mapped_column(String(20), unique=True)
    nama: Mapped[str] = mapped_column(String(100))
    jurusan: Mapped[str] = mapped_column(String(100))
    ipk: Mapped[float]


def _url(url):
    url = url or os.getenv("DATABASE_URL")
    if not url:
        if os.getenv("RENDER"):
            raise RuntimeError("DATABASE_URL wajib diisi di server")
        folder = Path(__file__).resolve().parents[2] / "instance"
        folder.mkdir(exist_ok=True)
        return f"sqlite:///{(folder / 'mahasiswa.db').as_posix()}"
    for awalan in ("postgres://", "postgresql://"):
        if url.startswith(awalan):
            return "postgresql+psycopg://" + url[len(awalan):]
    return url


def _entity(r):
    return Mahasiswa(r.nim, r.nama, r.jurusan, r.ipk, r.id)


class SqlMahasiswaRepository:
    def __init__(self, url=None):
        self.engine = create_engine(_url(url), pool_pre_ping=True)
        Base.metadata.create_all(self.engine)  # tidak menghapus data lama

    def semua(self):
        with Session(self.engine) as s:
            return [_entity(r) for r in s.scalars(select(Row).order_by(Row.id))]

    def cari(self, id):
        if id > 2_147_483_647:
            return None
        with Session(self.engine) as s:
            r = s.get(Row, id)
            return _entity(r) if r else None

    def simpan(self, m):
        try:
            with Session(self.engine) as s, s.begin():
                row = s.merge(Row(**asdict(m)))  # id None = data baru
                s.flush()
                return _entity(row)
        except IntegrityError:
            raise DuplicateNimError("NIM sudah digunakan") from None

    def hapus(self, id):
        with Session(self.engine) as s, s.begin():
            r = s.get(Row, id)
            if r:
                s.delete(r)
