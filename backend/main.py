from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from semantic_matcher import semantic_match

app = FastAPI()

# Allow frontend  to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# Mocked A-roll transcript

TRANSCRIPT = [
    {"start": 6.5, "end": 14.0, "text": "Street food hum sab khate hain, but quality pe dhyaan dena zaroori hai."},
    {"start": 14.0, "end": 22.0, "text": "Open food aur hygiene issues humari health affect kar sakte hain."},
    {"start": 22.0, "end": 30.0, "text": "Takeaway food bhi safe hona chahiye."},
    {"start": 30.0, "end": 40.0, "text": "Ghar ka clean aur fresh food ek better option hota hai."},
    {"start": 40.0, "end": 55.0, "text": "Cafe ya restaurants choose karte waqt cleanliness dekhein."},
    {"start": 55.0, "end": 65.0, "text": "Healthy choices aaj banayenge toh future safe rahega."}
]


# Smart B-roll planning endpoint

@app.get("/plan")
def generate_broll_plan():
    insertions = []

    for segment in TRANSCRIPT:
        match = semantic_match(segment["text"])

        if match:
            insertions.append({
                "start_sec": segment["start"],
                "duration_sec": min(3.0, segment["end"] - segment["start"]),
                "broll_id": match["broll_id"],
                "confidence": match["confidence"],
                "reason": f"Semantic match for concept '{match['concept']}'"
            })

    return {
        "a_roll_duration_sec": 65,
        "transcript": TRANSCRIPT,
        "insertions": insertions
    }
