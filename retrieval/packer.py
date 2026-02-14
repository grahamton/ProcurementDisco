def pack_citations(citations):
    unique = []
    for citation in citations:
        if citation not in unique:
            unique.append(citation)
    return [{"id": idx + 1, "ref": ref} for idx, ref in enumerate(unique)]


def pack_context(objects):
    summaries = []
    for obj in objects:
        summary = obj.get("summary")
        title = obj.get("title")
        if summary:
            summaries.append(f"{title}: {summary}" if title else summary)
    return summaries
