import asyncio
import time
import requests
import httpx

from task1_api import get_books

SUBJECTS =["python", "java", "javascript", "science", "history"]
HEADERS ={"User-Agent" :"codebasiscs-demo"}

def fetch_sync(subjects):
    start = time.time()
    results ={}
    for subject in SUBJECTS:
        print(f" FETCHING '{subject}'....")
        books = get_books(subject,1)
        results[subject] = books
    end = time.time()
    print(f"\n Sync time : {end-start: .2f}s")
    return results

async def fetch_one(client,subject):
    url = f"https://openlibrary.org/search.json?subject={subject}&page=1"
    response = await client.get(url,headers = HEADERS, timeout =10)
    data= response.json()
    books = []
    for doc in data.get("docs",[]):
        books.append({
            "title" :doc.get("title"),
            "author":doc.get("author_name", ["Unknown"])[0],
            "first_publish_year" : doc.get("first_publish_year"),
            "rating": doc.get("ratings_average",None)
        })

    return subject, books

async def fetch_async(subjects):
    start = time.time()
    async with httpx.AsyncClient() as client:
        tasks =[fetch_one(client, s) for s in subjects]
        results= await asyncio.gather(*tasks)
    end = time.time()
    print(f"\n Async time : {end-start: .2f}s")
    return dict(results)

if __name__ =="__main__":
    print("=== SYNC (one by one) ===")
    sync_results = fetch_sync(SUBJECTS)
    for subject,books in sync_results.items():
        print(f" {subject} : {len(books)} books")

    print("=== ASYNC (all at once) ===")
    async_results = asyncio.run(fetch_async(SUBJECTS))
    for subject,books in async_results.items():
        print(f" {subject} : {len(books)} books")


# Output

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
# (.venv) PS D:\BookNest> & d:/BookNest/.venv/Scripts/python.exe d:/BookNest/.venv/task3_async.py
# === SYNC (one by one) ===
#  FETCHING 'python'....
#  FETCHING 'java'....
#  FETCHING 'javascript'....
#  FETCHING 'science'....
#  FETCHING 'history'....

#  Sync time :  12.01s
#  python : 100 books
#  java : 100 books
#  javascript : 100 books
#  science : 100 books
#  history : 100 books
# === ASYNC (all at once) ===

#  Async time :  4.70s
#  python : 100 books
#  java : 100 books
#  javascript : 100 books
#  science : 100 books
#  history : 100 books
# (.venv) PS D:\BookNest> 