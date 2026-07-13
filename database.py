import sqlite3
from scraper import get_books

conn = sqlite3.connect("books.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    title TEXT,

    price TEXT,

    rating TEXT,

    image TEXT

)
""")

# Aynı verileri tekrar eklememek için tabloyu temizle
cursor.execute("DELETE FROM books")

books = get_books()

for book in books:

    cursor.execute("""

    INSERT INTO books(title,price,rating,image)

    VALUES(?,?,?,?)

    """,(book["title"],
         book["price"],
         book["rating"],
         book["image"]))

conn.commit()

conn.close()

print("Kitaplar başarıyla veritabanına kaydedildi.")