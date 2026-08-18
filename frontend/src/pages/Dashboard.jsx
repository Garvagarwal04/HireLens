import { useState } from "react";
import {
  FileText,
  Upload,
  X,
  Sparkles,
  LogOut,
  History,
  Target,
} from "lucide-react";
import { Link, useNavigate } from "react-router-dom";
import api from "../services/api";

export default function Dashboard() {
  const navigate = useNavigate();

  const [file, setFile] = useState(null);
  const [resume, setResume] = useState(null);
  const [jobDescription, setJobDescription] = useState("");

  const [uploading, setUploading] = useState(false);
  const [analyzing, setAnalyzing] = useState(false);

  const [error, setError] = useState("");

  const logout = () => {
    localStorage.removeItem("hirelens_token");
    navigate("/login");
  };

  /*
   * Convert FastAPI validation errors into readable text.
   * This also prevents the React "Objects are not valid as a React child"
   * black-screen error.
   */
  const getErrorMessage = (err, fallback) => {
    console.error("HireLens API error:", err);

    const detail = err?.response?.data?.detail;

    if (Array.isArray(detail)) {
      return detail
        .map((item) => {
          if (typeof item === "string") {
            return item;
          }

          return item?.msg || "Invalid request";
        })
        .join(", ");
    }

    if (typeof detail === "string") {
      return detail;
    }

    if (typeof err?.response?.data === "string") {
      return err.response.data;
    }

    return fallback;
  };

  /*
   * Upload resume
   */
  const handleFileChange = async (event) => {
    const selectedFile = event.target.files?.[0];

    if (!selectedFile) {
      return;
    }

    setError("");
    setFile(selectedFile);
    setResume(null);

    if (selectedFile.type !== "application/pdf") {
      setError("Please upload a PDF resume.");
      setFile(null);
      return;
    }

    try {
      setUploading(true);

      const formData = new FormData();
      formData.append("file", selectedFile);

      const response = await api.post(
        "/api/resumes/upload",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );

      console.log("Resume upload response:", response.data);

      setResume(response.data);
    } catch (err) {
      setFile(null);
      setResume(null);

      setError(
        getErrorMessage(
          err,
          "Unable to upload the resume. Please try again."
        )
      );
    } finally {
      setUploading(false);
    }
  };

  /*
   * Remove uploaded resume
   */
  const removeFile = () => {
    setFile(null);
    setResume(null);
    setError("");
  };

  /*
   * Analyze resume against job description
   */
  const handleAnalyze = async () => {
    setError("");

    if (!resume) {
      setError("Please upload your resume first.");
      return;
    }

    if (!jobDescription.trim()) {
      setError("Please enter the job description.");
      return;
    }

    /*
     * Your backend returns:
     *
     * {
     *   id: 3,
     *   filename: "...",
     *   text_length: 3582
     * }
     *
     * Therefore the resume ID is resume.id.
     */
    const resumeId =
      resume.id ??
      resume.resume_id;

    if (!resumeId) {
      console.error("Invalid resume response:", resume);

      setError(
        "The resume was uploaded, but its ID could not be found. Please upload it again."
      );

      return;
    }

    try {
      setAnalyzing(true);

      const requestBody = {
        resume_id: Number(resumeId),
        job_description: jobDescription.trim(),
      };

      console.log(
        "Sending analysis request:",
        requestBody
      );

      const response = await api.post(
        "/api/analysis",
        requestBody
      );

      console.log(
        "Analysis response:",
        response.data
      );

      /*
       * Store the latest analysis so Results.jsx can display it.
       */
      sessionStorage.setItem(
        "hirelens_latest_result",
        JSON.stringify(response.data)
      );

      navigate("/results");
    } catch (err) {
      const message = getErrorMessage(
        err,
        "Unable to analyze the resume. Please try again."
      );

      setError(message);
    } finally {
      setAnalyzing(false);
    }
  };

  const characterCount = jobDescription.length;

  return (
    <div className="app-page">

      {/* =========================
          NAVBAR
      ========================= */}

      <header className="topbar container">

        <Link
          className="brand"
          to="/dashboard"
        >

          <span className="brand-mark">
            <Target size={19} />
          </span>

          Hire<span>Lens</span>

        </Link>

        <div className="top-actions">

          <Link
            to="/history"
            className="icon-button"
            title="Analysis history"
          >
            <History size={18} />
          </Link>

          <button
            className="icon-button"
            onClick={logout}
            title="Logout"
          >
            <LogOut size={18} />
          </button>

        </div>

      </header>


      {/* =========================
          DASHBOARD
      ========================= */}

      <main className="container dashboard">

        <div className="dashboard-heading">

          <div className="eyebrow">
            <Sparkles size={15} />
            AI CAREER ANALYSIS
          </div>

          <h1>
            See how well your resume fits.
          </h1>

          <p>
            Upload your resume and compare it with a job
            description to discover your strengths, skill
            gaps, and application fit.
          </p>

        </div>


        {/* =========================
            WORKSPACE
        ========================= */}

        <div className="workspace-grid">

          {/* RESUME */}

          <section className="panel">

            <div className="panel-title">

              <span className="step">
                01
              </span>

              <div>

                <h2>
                  Upload your resume
                </h2>

                <p>
                  PDF format recommended
                </p>

              </div>

            </div>


            {!file ? (

              <label className="dropzone">

                <input
                  type="file"
                  accept=".pdf,application/pdf"
                  onChange={handleFileChange}
                />

                <div className="upload-icon">
                  <Upload size={23} />
                </div>

                <strong>
                  Upload your resume
                </strong>

                <span>
                  Click here to choose a PDF
                </span>

              </label>

            ) : (

              <div className="dropzone">

                <button
                  className="remove-file"
                  onClick={removeFile}
                  type="button"
                  title="Remove resume"
                >
                  <X size={18} />
                </button>

                <div className="upload-icon">
                  <FileText size={23} />
                </div>

                <strong>
                  {file.name}
                </strong>

                <span>
                  {uploading
                    ? "Uploading resume..."
                    : resume
                    ? "Resume uploaded successfully"
                    : "Preparing upload..."}
                </span>

              </div>

            )}

          </section>


          {/* JOB DESCRIPTION */}

          <section className="panel">

            <div className="panel-title">

              <span className="step">
                02
              </span>

              <div>

                <h2>
                  Job description
                </h2>

                <p>
                  Paste the role you're applying for
                </p>

              </div>

            </div>


            <textarea
              className="job-input"
              placeholder="Paste the job description, responsibilities, requirements, and preferred qualifications here..."
              value={jobDescription}
              onChange={(event) =>
                setJobDescription(event.target.value)
              }
            />

            <div className="char-count">
              {characterCount} characters
            </div>

          </section>

        </div>


        {/* =========================
            ERROR
        ========================= */}

        {error && (

          <div
            className="error-box"
            style={{ marginTop: "18px" }}
          >
            {error}
          </div>

        )}


        {/* =========================
            ANALYZE
        ========================= */}

        <div className="analyze-row">

          <div>

            <strong>
              Ready to analyze?
            </strong>

            <span>
              HireLens will compare your resume against
              the requirements in the job description.
            </span>

          </div>

          <button
            className="button"
            onClick={handleAnalyze}
            disabled={
              uploading ||
              analyzing ||
              !resume ||
              !jobDescription.trim()
            }
          >

            <Sparkles size={17} />

            {analyzing
              ? "Analyzing..."
              : uploading
              ? "Uploading..."
              : "Analyze fit"}

          </button>

        </div>

      </main>

    </div>
  );
}