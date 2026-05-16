import requests
import json

print("Starting extractor...")

BASE_URL = "https://openlibrary.org/search.json"

def fetch_books(query="python", limit=20):

    params = {
        "q": query,
        "limit": limit
    }

    response = requests.get(BASE_URL, params=params)

    print("Status Code:", response.status_code)

    data = response.json()

    books = []

    for doc in data["docs"]:

        book = {
            "title": doc.get("title", ""),
            "author": doc.get("author_name", [""])[0],
            "year": doc.get("first_publish_year", ""),
            "subject": doc.get("subject", [])
        }

        books.append(book)

    return books


if __name__ == "__main__":

    books = fetch_books()

    with open("data/books.json", "w") as f:
        json.dump(books, f, indent=2)

    print("Books saved!")