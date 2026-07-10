import time
import os
from concurrent.futures import ProcessPoolExecutor
from task1_api import get_books


def score_books(book):
    year = book.get("first_publish_year") or 1990
    rating = book.get("rating") or 1.0
    title_length = len(book.get("title", ""))

    score =0
    for i in range(100000):
        score += (rating * i)+ (2026- year) + title_length
    return {**book,"score": round(score,2)}

def process_Serial(books):
    start = time.time()
    results =[]
    for book in books:
        results.append(score_books(book))
    end = time.time()
    print(f"\n Serial time : {end-start: .2f}s")
    return results


def process_parllel(books):
    TOTAL_cores = os.cpu_count()

    print("\n🟩 PARALLEL EXECUTION")
    print(f"Total CPU cores available: {TOTAL_cores}")
    print(f"Cores used: {TOTAL_cores}")
    print("Cores idle: 0 (almost full utilization)\n")
    start = time.time()
    with ProcessPoolExecutor(max_workers= TOTAL_cores) as executor:
        results = list(executor.map(score_books, books))
    end = time.time()
    print(f"\n Parllel time : {end-start: .2f}s")
    return results

if __name__ =="__main__":
    print("Fetching books....")
    books = get_books("python",1)+ get_books("science",1)
    print(f"Got {len(books)} books to process")

    print("==== Serial ====")
    serial_results = process_Serial(books)

    print("\n Sample Serial Scored books:")
    for b in serial_results[:3]:
        print(f" - {b['title']} | score: {b['score']} ")

    print("\n==== Parllel ====")
    parllel_results = process_parllel(books)

    print("\n Sample Parllel Scored books:")
    for b in parllel_results[:3]:
        print(f" - {b['title']} | score: {b['score']} ")


## output-

# (.venv) PS D:\BookNest> & d:/BookNest/.venv/Scripts/python.exe d:/BookNest/.venv/task4_parallel.py
# Fetching books....
# Got 200 books to process
# ==== Serial ====

#  Serial time :  2.46s

#  Sample Serial Scored books:
#  - Automate the Boring Stuff with Python | score: 5004750000.0 
#  - Learning Python | score: 5004150000.0 
#  - Python crash course | score: 5002950000.0 

# ==== Parllel ====

# 🟩 PARALLEL EXECUTION
# Total CPU cores available: 8
# Cores used: 8
# Cores idle: 0 (almost full utilization)


#  Parllel time :  1.22s

#  Sample Parllel Scored books:
#  - Automate the Boring Stuff with Python | score: 5004750000.0 
#  - Learning Python | score: 5004150000.0 
#  - Python crash course | score: 5002950000.0 
# (.venv) PS D:\BookNest> 
