import requests

HEADERS ={"User-Agent" :"codebasiscs-demo"}

def get_json(url):
    try:
        r= requests.get(url,headers=HEADERS,timeout=5)
        return r.json()
    except Exception:
        return None
    
def get_books(subject,page):
    url =f"https://openlibrary.org/search.json?subject={subject}&page={page}"
    data = get_json(url)
    if data:
        books=[]
        for doc in data["docs"]:
            books.append({
                "title" :doc.get("title"),
                "author":doc.get("author_name", ["Unknown"])[0],
                "first_publish_year" : doc.get("first_publish_year"),
                "rating": doc.get("ratings_average",None)

            })
        return  books
    return []

def main():
    print("Calling real APIs, the way real companies do:\n")
    books = get_books("python",1)
    for b in books[:5]:
        print(b)

if __name__ == "__main__":
    main()


#output-
# 
# (.venv) PS D:\BookNest> & d:/BookNest/.venv/Scripts/python.exe d:/BookNest/.venv/task1_api.py
# Calling real APIs, the way real companies do:

# {'title': 'Automate the Boring Stuff with Python', 'author': 'Al Sweigart', 'first_publish_year': 2015, 'rating': None}
# {'title': 'Learning Python', 'author': 'Mark Lutz', 'first_publish_year': 1999, 'rating': None}
# {'title': 'Python crash course', 'author': 'Eric Matthes', 'first_publish_year': 2015, 'rating': None}
# {'title': 'Black Hat Python', 'author': 'Justin Seitz', 'first_publish_year': 2014, 'rating': None}
# {'title': 'Python', 'author': 'Mark Lutz', 'first_publish_year': 1998, 'rating': None}
# (.venv) PS D:\BookNest>  

    

