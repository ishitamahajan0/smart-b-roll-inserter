# Flona AI – Smart B-Roll Planner

# Overview
This project implements a Smart B-Roll planning system for short UGC videos.
Given an A-roll (talking-head video) and multiple B-roll clips, the system
automatically decides where and which B-roll should be inserted.

The focus is on timeline planning, semantic reasoning, and system design.
Semantic matching is implemented via concept-based scoring between transcript segments and B-roll metadata. This approach is deterministic, explainable, and can be replaced with embedding-based similarity in a production system.


# Tech Stack
- Backend: Python, FastAPI
- Frontend: React, Axios
- Styling: CSS
- Optional tools (not used): Whisper, FFmpeg



# How the System Works

 1. A-Roll Understanding
The A-roll video is represented using a sentence-level transcript with timestamps.
For this assignment, a mocked transcript was used to focus on planning logic rather
than speech-to-text accuracy.

 2. B-Roll Understanding
Each B-roll clip is described using provided metadata (e.g. hygiene concern,
street food context, healthy food).

 3. Matching Logic
The system matches transcript segments to B-roll clips based on semantic relevance:
- Hygiene discussion → hygiene-related B-roll
- Takeaway food → takeaway visuals
- Clean food choices → clean kitchen or cafe shots

B-roll insertions are limited to avoid overuse and to preserve speaking clarity.

 4. Timeline Planning
The backend generates a structured JSON timeline containing:
- A-roll duration
- Transcript segments
- B-roll insertions with timestamps, duration, confidence, and reasoning

5. Frontend UI
A React interface allows:
- Uploading A-roll and B-rolls
- Triggering plan generation
- Viewing transcript and B-roll insertion plan



# Why Whisper / FFmpeg Were Not Used
Whisper (speech-to-text) and FFmpeg (video rendering) were intentionally excluded
to keep the scope focused on planning logic and system design.
Both can be easily integrated in a production version.


# How to Run

Backend-

cd backend
python -m venv venv
venv\Scripts\activate
pip install fastapi uvicorn
uvicorn main:app --reload



Backend runs at:

http://localhost:8000/plan

Frontend-
cd frontend
npm install
npm start


Frontend runs at:

http://localhost:3000