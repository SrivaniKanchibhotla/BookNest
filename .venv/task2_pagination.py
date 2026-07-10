import json
from task1_api import get_books

WATERMARK_FILE = "watermark.json"

def save_watermark(page):
    with open(WATERMARK_FILE, "w") as f:
        json.dump({"last_page": page}, f)
    print(f"  Watermark saved: last_page = {page}")

def load_watermark():
    try:
        with open(WATERMARK_FILE, "r") as f:
            data = json.load(f)
            return data["last_page"]
    except FileNotFoundError:
        return 0   # no watermark → first time ever

def full_load(subject, max_pages):
    print("  No watermark found → running FULL LOAD...")
    all_books = []
    for page in range(1, max_pages + 1):
        print(f"  Fetching page {page}...")
        books = get_books(subject, page)
        if not books:
            break
        all_books.extend(books)
        save_watermark(page)
    return all_books

def incremental_fetch(subject, max_pages):
    start_page = load_watermark() + 1
    print(f"  Watermark found → resuming from page {start_page}...")
    all_books = []
    for page in range(start_page, start_page + max_pages):
        books = get_books(subject, page)
        if not books:
            break
        all_books.extend(books)
        save_watermark(page)
    return all_books

if __name__ == "__main__":
    SUBJECT = "python"
    MAX_PAGES = 3

    if load_watermark() == 0:
        # ── First time ever ──
        print("=== FULL LOAD ===")
        books = full_load(SUBJECT, MAX_PAGES)
    else:
        # ── Every run after ──
        print("=== INCREMENTAL FETCH ===")
        books = incremental_fetch(SUBJECT, MAX_PAGES)

    print(f"\nFetched {len(books)} books this run")
    print(f"Watermark now at: page {load_watermark()}")
    print("\nSample books:")
    for b in books[:3]:
        print(f"  - {b['title']} | {b['author']} | {b['first_publish_year']}")


#output-

# (.venv) PS D:\BookNest> & d:/BookNest/.venv/Scripts/python.exe d:/BookNest/.venv/task2_pagination.py
# === FULL LOAD ===
#   No watermark found → running FULL LOAD...
#   Fetching page 1...
#   Watermark saved: last_page = 1
#   Fetching page 2...
#   Watermark saved: last_page = 2
#   Fetching page 3...
#   Watermark saved: last_page = 3

# Fetched 300 books this run
# Watermark now at: page 3

# Sample books:
#   - Automate the Boring Stuff with Python | Al Sweigart | 2015
#   - Learning Python | Mark Lutz | 1999
#   - Python crash course | Eric Matthes | 2015
# (.venv) PS D:\BookNest> & d:/BookNest/.venv/Scripts/python.exe d:/BookNest/.venv/task2_pagination.py
# === INCREMENTAL FETCH ===
#   Watermark found → resuming from page 4...
#   Watermark saved: last_page = 4
#   Watermark saved: last_page = 5
#   Watermark saved: last_page = 6

# Fetched 300 books this run
# Watermark now at: page 6

# Sample books:
#   - Python Artificial Intelligence Projects for Beginners: Get up and running with Artificial Intelligence using 8 smart and exciting AI applications | Joshua Eckroth | 2018
#   - The giant snakes | Clifford Hillhouse Pope | 1961
#   - Learning Scrapy | Dimitrios Kouzis-Loukas | 2016
# (.venv) PS D:\BookNest> 