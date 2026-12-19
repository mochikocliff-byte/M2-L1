import sqlite3

con = sqlite3.connect("youtube.db")
cur = con.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS video_favorit(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        judul TEXT NOT NULL,
        tautan TEXT NOT NULL,
        kreator TEXT,
        tanggal_rilis TEXT,
        deskripsi TEXT
    )
""")

videos = [
    ("Tutorial Python Dasar", "https://youtu.be", "Web Programming UNPAS", "2023-05-10", "Belajar Python untuk pemula"),
    ("Belajar SQLite dalam 10 Menit", "https://youtu.be", "Kelas Terbuka", "2023-08-15", "Panduan cepat database SQLite"),
    ("Lofi Hip Hop Radio", "https://youtu.be", "Lofi Girl", "2022-07-12", "Musik santai untuk belajar"),
    ("Review HP Terbaru", "https://youtu.be", "GadgetIn", "2024-01-20", "Review lengkap smartphone"),
    ("Cara Kerja Internet", "https://youtu.be", "Kok Bisa?", "2021-11-05", "Penjelasan animasi sains")
]

cur.executemany("INSERT INTO video_favorit (judul, tautan, kreator, tanggal_rilis, deskripsi) VALUES (?, ?, ?, ?, ?)", videos)
con.commit()

print("=== SEMUA DATA AWAL ===")
for row in cur.execute("SELECT * FROM video_favorit"):
    print(row)

cur.execute("UPDATE video_favorit SET judul = 'Tutorial Python Lanjutan' WHERE id = 1")
con.commit()

cur.execute("DELETE FROM video_favorit WHERE id = 5")
con.commit()

print("\n=== DATA SETELAH UPDATE & DELETE ===")
for row in cur.execute("SELECT * FROM video_favorit"):
    print(row)

con.close()
