def retrieve_by_time(
        target_time,
        docs,
        window=300
):

    results = []

    for doc in docs:

        start = doc.metadata["start"]
        end = doc.metadata["end"]

        if (
            start <= target_time <= end
            or abs(start - target_time) <= window
        ):

            results.append(doc)

    return results