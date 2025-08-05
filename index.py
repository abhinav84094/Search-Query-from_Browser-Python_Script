import sys
import webbrowser

def search_from_browser(query):

    searchQuery = f"{query} site:stackoverflow.com site:github.com site:medium.com site:geeksforgeeks.org site:leetcode.com after:2021"

    if not query:
        print("No search query provided.")
        return
    
    encoded_query = searchQuery.replace(" ", "+")

    # Construct the search URL
    search_url = f"https://www.google.com/search?q={encoded_query}"
    
    # Open the URL in the default web browser
    webbrowser.open(search_url)
    print(f"Searching for '{query}' in your browser...")



if len(sys.argv) > 1:
    search_query = " ".join(sys.argv[1:])
    search_from_browser(search_query)
else:
    print("Please provide a search query as a command line argument.")
