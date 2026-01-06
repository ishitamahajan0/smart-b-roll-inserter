def generate_timeline(transcript, insertions):
    return {
        "a_roll_duration_sec": transcript[-1]["end"],  # last timestamp
        "transcript": transcript,
        "insertions": insertions
    }
