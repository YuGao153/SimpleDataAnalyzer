def validate_search(search_term):
    if search_term == "":
        return "Please enter a search term."

    if len(search_term) < 2:
        return "Search term must be at least 2 characters."

    return ""