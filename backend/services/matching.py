def match_broll(transcript, brolls):
    insertions = []
    used = set()

    for seg in transcript:
        text = seg["text"].lower()

        if seg["start"] < 2:
            continue  # skip first seconds

        if "street" in text or "bahar" in text:
            choice = "broll_1"
        elif "hygiene" in text or "open food" in text:
            choice = "broll_3"
        elif "takeaway" in text:
            choice = "broll_2"
        elif "clean" in text:
            choice = "broll_4"
        elif "cafe" in text or "restaurant" in text:
            choice = "broll_5"
        elif "healthy" in text:
            choice = "broll_6"
        else:
            continue

        if choice in used:
            continue  # avoid repeating same B-roll

        insertions.append({
            "start_sec": seg["start"],
            "duration_sec": min(3, seg["end"] - seg["start"]),  # max 3 seconds
            "broll_id": choice,
            "confidence": 0.85,
            "reason": f"Speaker mentions context related to '{choice}'"
        })

        used.add(choice)

    return insertions
