function UploadSection({ onGenerate }) {
  return (
    <div>
      <h2>Upload Videos</h2>

      <p>A-roll video</p>
      <input type="file" accept="video/*" />

      <p>B-roll videos</p>
      <input type="file" accept="video/*" multiple />

      <br /><br />
      <button onClick={onGenerate}>
        Generate B-roll Plan
      </button>
    </div>
  );
}

export default UploadSection;
