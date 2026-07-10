 BookNest - Advanced Python Assignment

This is my Session 5 assignment for the Codebasics Data Engineering Bootcamp.
The project is built around BookNest, a fictional online bookstore, and covers
advanced Python concepts like APIs, pagination, async programming, parallel
processing, file streaming and unit testing.

 About the Project

BookNest needed a way to fetch books from the Open Library API, process them
efficiently and handle large data files without crashing. Each task solves a
real problem you would face as a data engineer.

 What I built

Task 1 - API Integration
Built a get_books() function that calls the Open Library search API with
proper timeout and error handling using requests.

Task 2 - Pagination and Watermark
Added pagination to fetch multiple pages of books. Implemented an incremental
watermark system that saves progress to watermark.json so the next run
picks up where it left off instead of starting over.

Task 3 - Sync vs Async
Fetched books for 5 subjects synchronously (one by one) and then
asynchronously (all at once) using asyncio and httpx. Async was
2.4x faster than sync.

Task 4 - Serial vs Parallel Processing
Scored 200 books using a CPU-heavy calculation, first serially then
in parallel using ProcessPoolExecutor across all 8 CPU cores.
Learned that parallel only wins when the work is heavy enough to
justify the overhead.

Task 5 - File Streaming and Memory Optimization
Read a CSV file in chunks using pandas chunksize and optimized
memory usage per chunk by downcasting float64 to float32,
int64 to int16 and converting low-cardinality strings to category type.

Task 6 - Unit Testing with pytest
Wrote pytest tests for the pricing module covering member discounts,
GST calculation, delivery fee thresholds and loyalty points.
All tests pass.

 Tools Used
Python 3
requests, httpx, asyncio
pandas
concurrent.futures (ProcessPoolExecutor)
pytest

 How to Run

1. Clone the repo and create a virtual environment
   python -m venv .venv
   .venv\Scripts\activate

2. Install dependencies
   pip install requests httpx pandas pytest

3. Run any task
   python task1_api.py
   python task2_pagination.py
   python task3_async.py
   python task4_parallel.py
   python task5_streaming.py

4. Run tests
   pytest starter/test_pricing.py -v

Author
Kanchibhotla Naga Durga Srivani