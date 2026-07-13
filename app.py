from flask import Flask, render_template, request
from scraper import get_books

# TEST
print("İlk kitap:")
print(get_books()[0])

app = Flask(__name__)

@app.route("/")
def home():

    books = get_books()

    search = request.args.get("search", "")

    if search:
        books = [
            book for book in books
            if search.lower() in book["title"].lower()
        ]

    return render_template(
        "index.html",
        books=books,
        search=search
    )


@app.route("/book/<int:id>")
def detail(id):

    books = get_books()

    book = next((b for b in books if b["id"] == id), None)

    if book is None:
        return "Kitap bulunamadı."

    return render_template(
        "detail.html",
        book=book
    )


if __name__ == "__main__":
    app.run(debug=True)