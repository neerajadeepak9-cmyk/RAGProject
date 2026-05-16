import json

def load_books():

    with open("data/books.json", "r") as f:
        books = json.load(f)

    return books


def create_chunks(books):

    chunks = []

    for book in books:

        title = book.get("title", "")
        author = book.get("author", "")
        year = book.get("year", "")
        subjects = ", ".join(book.get("subject", []))

        chunk = f"""
        Title: {title}
        Author: {author}
        Year: {year}
        Subjects: {subjects}
        """

        chunks.append(chunk)

    return chunks


if __name__ == "__main__":

    books = load_books()

    chunks = create_chunks(books)

    print(chunks[0])