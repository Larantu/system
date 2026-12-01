from googlesearch import *

def google():
    try: 
        from googlesearch import search
    except ImportError:
        print("No module named 'google' found")
    
    while True:
        query = input("Search:")
        if query == "exit":
            break
        else:
            try:
                for j in search(query, tld="co.in", num=10, stop=10, pause=2):
                    print(j)
            except Exception as e:
                print("No internet connection")
                google()