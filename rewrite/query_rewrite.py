def rewrite_query(query, intent):
    query = query.lower()

    if intent == "navigational":
        return f"official {query} website"

    if intent == "transactional":
        return f"buy {query} online best price"

    if intent == "informational":
        return f"{query} explained with examples"

    return query
