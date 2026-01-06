function TimelineView({ insertions }) {
  return (
    <>
      <h2 className="broll-header">B-Roll Insertions Plan</h2>

      {insertions.map((item, idx) => (
        <div key={idx} className="broll-item">
          <p>
            <b>⏱ Start:</b> {item.start_sec}s · <b>Duration:</b> {item.duration_sec}s
          </p>
          <p><b>🎬 Clip:</b> {item.broll_id}</p>
          <p><b>🧠 Why:</b> {item.reason}</p>
        </div>
      ))}
    </>
  );
}

export default TimelineView;
