function TranscriptView({ transcript }) {
  return (
    <>
      <h2>Transcript</h2>
      {transcript.map((seg, idx) => (
        <p key={idx}>
          <span className="timestamp">
            [{seg.start}s – {seg.end}s]
          </span>{" "}
          {seg.text}
        </p>
      ))}
    </>
  );
}

export default TranscriptView;
