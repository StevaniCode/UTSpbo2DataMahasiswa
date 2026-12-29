from flask import Blueprint, redirect, render_template, request, url_for

from app.domain.mahasiswa import DuplicateNimError, NotFoundError, ValidationError


def create_web(service):
    web = Blueprint("web", __name__)

    def form(judul, data, simpan):
        error = None
        if request.method == "POST":
            data = request.form
            try:
                simpan(data)
                return redirect(url_for("web.index"))
            except (ValidationError, DuplicateNimError) as e:
                error = str(e)
        return render_template("form.html", judul=judul, m=data, error=error), 400 if error else 200

    @web.get("/")
    def index():
        return render_template("index.html", daftar=service.daftar())

    @web.route("/tambah", methods=["GET", "POST"])
    def tambah():
        return form("Tambah Mahasiswa", {}, service.tambah)

    @web.route("/edit/<int:id>", methods=["GET", "POST"])
    def edit(id):
        return form("Edit Mahasiswa", service.ambil(id), lambda d: service.ubah(id, d))

    @web.post("/hapus/<int:id>")
    def hapus(id):
        service.hapus(id)
        return redirect(url_for("web.index"))

    @web.errorhandler(NotFoundError)
    def tidak_ada(e):
        return str(e), 404

    return web
