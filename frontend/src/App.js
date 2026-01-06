import "./App.css";
import axios from "axios";
import { useState } from "react";
import UploadSection from "./components/UploadSection";
import TranscriptView from "./components/TranscriptView";
import TimelineView from "./components/TimelineView";

function App() {
  const [transcript, setTranscript] = useState([]);
  const [insertions, setInsertions] = useState([]);

  const generatePlan = async () => {
    const res = await axios.get("http://localhost:8000/plan");
    setTranscript(res.data.transcript);
    setInsertions(res.data.insertions);
  };

  return (
    <div className="app">
      <h1>Smart B-Roll Inserter</h1>

      <div className="card">
        <UploadSection onGenerate={generatePlan} />
      </div>

      {transcript.length > 0 && (
        <div className="card">
          <TranscriptView transcript={transcript} />
        </div>
      )}

      {insertions.length > 0 && (
        <div className="card">
          <TimelineView insertions={insertions} />
        </div>
      )}
    </div>
  );
}

export default App;
