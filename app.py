from flask import Flask, render_template, request, redirect, flash, session
import sqlite3

app = Flask(__name__)
app.secret_key = "cybersafe123"

DATABASE = "database.db"


# ==========================
# DATABASE
# ==========================
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS laporan (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama TEXT NOT NULL,
        email TEXT NOT NULL,
        url TEXT NOT NULL,
        deskripsi TEXT NOT NULL,
        tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


# ==========================
# LOGIN ADMIN
# ==========================
USERNAME = "admin"
PASSWORD = "12345"


# ==========================
# HALAMAN UTAMA
# ==========================
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/artikel")

def artikel():



    artikel_list = [

        {

            "judul": "Security Awareness dan Perlindungan Data",

            "kategori": "Cyber Security Awareness",

            "isi": "Kesadaran pengguna penting untuk mencegah phishing, malware, dan pencurian data.",

            "link": "https://csirt.or.id"

        },

        {

            "judul": "Ancaman Siber di Indonesia",

            "kategori": "Cyber Security",

            "isi": "Serangan siber meningkat seperti ransomware, phishing, dan kebocoran data.",

            "link": "https://www.antaranews.com/tag/keamanan-siber"

        },

        {

            "judul": "Edukasi Keamanan Digital",

            "kategori": "Digital Protection",

            "isi": "Gunakan password kuat, aktifkan 2FA, dan hindari link mencurigakan.",

            "link": "https://mediaindonesia.com/tag/keamanan-siber"

        }

    ]



    return render_template("artikel.html", artikel_list=artikel_list)

@app.route("/tips")
def tips():
    return render_template("tips.html")


@app.route("/checker")
def checker():
    return render_template("checker.html")


@app.route("/generator")
def generator():
    return render_template("generator.html")


@app.route("/phishing")
def phishing():
    return render_template("phishing.html")


@app.route("/kuis")
def kuis():
    return render_template("kuis.html")


@app.route("/sertifikat")
def sertifikat():
    return render_template("sertifikat.html")


# ==========================
# LAPORAN PHISHING
# ==========================
@app.route("/laporan", methods=["GET", "POST"])
def laporan():

    if request.method == "POST":

        nama = request.form["nama"]
        email = request.form["email"]
        url = request.form["url"]
        deskripsi = request.form["deskripsi"]

        conn = get_db()

        conn.execute("""
            INSERT INTO laporan (nama, email, url, deskripsi)
            VALUES (?, ?, ?, ?)
        """, (nama, email, url, deskripsi))

        conn.commit()
        conn.close()

        flash("Laporan berhasil dikirim!")

        return redirect("/laporan")

    return render_template("laporan.html")


# ==========================
# LOGIN
# ==========================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == USERNAME and password == PASSWORD:
            session["login"] = True
            return redirect("/dashboard")

        flash("Username atau Password salah")

    return render_template("login.html")


@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# ==========================
# DASHBOARD ADMIN
# ==========================
@app.route("/dashboard")
def dashboard():

    if not session.get("login"):
        return redirect("/login")

    conn = get_db()

    data = conn.execute("""
        SELECT * FROM laporan
        ORDER BY tanggal DESC
    """).fetchall()

    conn.close()

    return render_template("dashboard.html", data=data)


# ==========================
# MAIN
# ==========================
if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)