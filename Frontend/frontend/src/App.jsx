import { useState } from "react";
import "./App.css";

function App() {
  const [resume, setResume] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!resume) {
      alert("Please upload your resume PDF");
      return;
    }

    setLoading(true);
    setResult(null);

    const formData = new FormData();
    formData.append("resume", resume);
    formData.append("job_description", jobDescription);

    try {
      const response = await fetch("http://127.0.0.1:5000/upload-resume", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();
      setResult(data);
    } catch (error) {
      alert("Something went wrong. Please check if backend is running.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page">
      <div className="hero">
        <span className="badge">AI Powered Resume Analyzer</span>
        <h1>AI Resume Parser & Career Assistant</h1>
        <p>
          Upload your resume and compare it with a job description to get ATS
          score, detected skills, and missing skills.
        </p>
      </div>

      <div className="main-card">
        <form onSubmit={handleSubmit} className="form-box">
          <label>Upload Resume PDF</label>
          <input
            type="file"
            accept=".pdf"
            onChange={(e) => setResume(e.target.files[0])}
            required
          />

          <label>Paste Job Description</label>
          <textarea
            placeholder="Example: We are looking for a Python developer with Flask, SQL, React..."
            value={jobDescription}
            onChange={(e) => setJobDescription(e.target.value)}
            required
          />

          <button type="submit" disabled={loading}>
            {loading ? "Analyzing..." : "Analyze Resume"}
          </button>
        </form>

        {result && (
          <div className="result">
            <h2>Analysis Result</h2>

            <div className="score-box">
              <span>{result.match_score}%</span>
              <p>ATS Match Score</p>
            </div>

            <div className="result-grid">
              <div className="result-card">
                <h3>Detected Skills</h3>
                <p>
                  {result.skills && result.skills.length > 0
                    ? result.skills.join(", ")
                    : "No skills detected"}
                </p>
              </div>

              <div className="result-card">
                <h3>Missing Skills</h3>
                <p>
                  {result.missing_skills && result.missing_skills.length > 0
                    ? result.missing_skills.join(", ")
                    : "No missing skills"}
                </p>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;