import {
  ArrowLeft,
  Check,
  History,
  LogOut,
  Sparkles,
  Target,
  X,
  Lightbulb,
  BarChart3,
  BriefcaseBusiness,
  Code2,
  UserCheck,
} from "lucide-react";

import { Link, useNavigate } from "react-router-dom";

export default function Results() {
  const navigate = useNavigate();

  const result = JSON.parse(
    sessionStorage.getItem("hirelens_latest_result") || "null"
  );

  if (!result) {
    return (
      <div className="empty-state">
        <h2>No analysis found</h2>

        <p>
          Run an analysis from your dashboard first.
        </p>

        <Link className="button" to="/dashboard">
          Go to dashboard
        </Link>
      </div>
    );
  }

  // =========================================================
  // SCORE
  // =========================================================

  const score = Number(
    result.match_score ??
      result.score ??
      result.match_percentage ??
      0
  );

  const breakdown = result.score_breakdown || {};


  // =========================================================
  // SKILLS
  // =========================================================

  const matching =
    Array.isArray(result.matching_skills)
      ? result.matching_skills
      : [];

  const missing =
    Array.isArray(result.missing_skills)
      ? result.missing_skills
      : [];


  // =========================================================
  // AI ASSESSMENT
  // =========================================================

  const aiAssessment =
    result.ai_assessment || {};

  const explanation =
    aiAssessment.explanation ||
    result.explanation ||
    result.ai_feedback ||
    result.feedback ||
    "";

  const strengths =
    Array.isArray(aiAssessment.strengths)
      ? aiAssessment.strengths
      : [];

  const gaps =
    Array.isArray(aiAssessment.gaps)
      ? aiAssessment.gaps
      : [];

  const projectRelevance =
    aiAssessment.project_relevance ||
    "";

  const experienceRelevance =
    aiAssessment.experience_relevance ||
    "";


  // =========================================================
  // AI RECOMMENDATIONS
  // =========================================================

  const suggestions =
    Array.isArray(result.suggestions)
      ? result.suggestions
      : Array.isArray(result.recommendations)
      ? result.recommendations
      : [];


  // =========================================================
  // LOGOUT
  // =========================================================

  const logout = () => {
    localStorage.removeItem("hirelens_token");
    navigate("/login");
  };


  // =========================================================
  // PAGE
  // =========================================================

  return (
    <div className="app-page">

      {/* =====================================================
          NAVBAR
      ====================================================== */}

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


      {/* =====================================================
          MAIN
      ====================================================== */}

      <main className="container results-page">

        {/* BACK */}

        <Link
          className="back-link"
          to="/dashboard"
        >
          <ArrowLeft size={16} />
          New analysis
        </Link>


        {/* ===================================================
            HEADER
        ==================================================== */}

        <div className="results-heading">

          <div className="eyebrow">

            <Sparkles size={15} />

            ANALYSIS COMPLETE

          </div>


          <h1>
            Your application fit at a glance.
          </h1>


          <p>
            Understand where your profile is strong and
            what you should improve before applying.
          </p>

        </div>


        {/* ===================================================
            OVERALL SCORE
        ==================================================== */}

        <section className="score-card">

          <div className="big-score">

            {Math.round(score)}

            <span>%</span>

          </div>


          <div>

            <div className="mini-label">
              OVERALL MATCH
            </div>


            <h2>

              {score >= 80
                ? "Strong fit"
                : score >= 60
                ? "Promising fit"
                : "Needs improvement"}

            </h2>


            <p>

              Your resume matches approximately{" "}
              {Math.round(score)}% of the requirements
              detected in this job description.

            </p>

          </div>

        </section>


        {/* ===================================================
            SCORE BREAKDOWN
        ==================================================== */}

        <section className="panel breakdown-card">

          <div className="panel-title">

            <span className="feature-icon">

              <BarChart3 size={18} />

            </span>


            <div>

              <h2>
                Score breakdown
              </h2>

              <p>
                How HireLens calculated your match
              </p>

            </div>

          </div>


          <div className="breakdown-grid">

            <ScoreMetric
              label="Semantic fit"
              value={breakdown.semantic_fit}
              description="Overall similarity between your resume and the role."
            />


            <ScoreMetric
              label="Skills match"
              value={breakdown.skills_match}
              description="Percentage of detected job skills found in your resume."
            />


            <ScoreMetric
              label="Keyword coverage"
              value={breakdown.keyword_coverage}
              description="Coverage of important job-specific skills and terms."
            />

          </div>

        </section>


        {/* ===================================================
            SKILLS
        ==================================================== */}

        <div className="result-grid">

          <SkillCard
            title="Matching skills"
            icon={<Check />}
            items={matching}
            positive
          />


          <SkillCard
            title="Missing skills"
            icon={<X />}
            items={missing}
          />

        </div>


        {/* ===================================================
            AI ASSESSMENT
        ==================================================== */}

        {explanation && (

          <section className="panel feedback-card">

            <div className="panel-title">

              <span className="feature-icon">

                <Sparkles size={18} />

              </span>


              <div>

                <h2>
                  AI assessment
                </h2>

                <p>
                  How your profile compares with the role
                </p>

              </div>

            </div>


            <div className="feedback-text">

              <p>
                {explanation}
              </p>

            </div>

          </section>

        )}


        {/* ===================================================
            STRENGTHS
        ==================================================== */}

        {strengths.length > 0 && (

          <section className="panel feedback-card">

            <div className="panel-title">

              <span className="skill-icon positive">

                <Check size={19} />

              </span>


              <div>

                <h2>
                  Your strengths
                </h2>

                <p>
                  Areas where your profile aligns well
                </p>

              </div>

            </div>


            <div className="ai-list">

              {strengths.map(
                (strength, index) => (

                  <div
                    className="ai-list-item"
                    key={index}
                  >

                    <span className="ai-list-icon positive">
                      <Check size={15} />
                    </span>


                    <p>
                      {strength}
                    </p>

                  </div>

                )
              )}

            </div>

          </section>

        )}


        {/* ===================================================
            GAPS
        ==================================================== */}

        {gaps.length > 0 && (

          <section className="panel feedback-card">

            <div className="panel-title">

              <span className="skill-icon negative">

                <X size={19} />

              </span>


              <div>

                <h2>
                  Potential gaps
                </h2>

                <p>
                  Requirements that need more evidence
                </p>

              </div>

            </div>


            <div className="ai-list">

              {gaps.map(
                (gap, index) => (

                  <div
                    className="ai-list-item"
                    key={index}
                  >

                    <span className="ai-list-icon negative">
                      <X size={15} />
                    </span>


                    <p>
                      {gap}
                    </p>

                  </div>

                )
              )}

            </div>

          </section>

        )}


        {/* ===================================================
            PROJECT RELEVANCE
        ==================================================== */}

        {projectRelevance && (

          <section className="panel feedback-card">

            <div className="panel-title">

              <span className="feature-icon">

                <Code2 size={18} />

              </span>


              <div>

                <h2>
                  Project relevance
                </h2>

                <p>
                  How your projects relate to this role
                </p>

              </div>

            </div>


            <div className="feedback-text">

              <p>
                {projectRelevance}
              </p>

            </div>

          </section>

        )}


        {/* ===================================================
            EXPERIENCE RELEVANCE
        ==================================================== */}

        {experienceRelevance && (

          <section className="panel feedback-card">

            <div className="panel-title">

              <span className="feature-icon">

                <BriefcaseBusiness size={18} />

              </span>


              <div>

                <h2>
                  Experience relevance
                </h2>

                <p>
                  How your background fits the position
                </p>

              </div>

            </div>


            <div className="feedback-text">

              <p>
                {experienceRelevance}
              </p>

            </div>

          </section>

        )}


        {/* ===================================================
            AI RECOMMENDATIONS
        ==================================================== */}

        {suggestions.length > 0 && (

          <section className="panel feedback-card">

            <div className="panel-title">

              <span className="feature-icon">

                <Lightbulb size={18} />

              </span>


              <div>

                <h2>
                  AI recommendations
                </h2>

                <p>
                  Actions you can take before applying
                </p>

              </div>

            </div>


            <div className="recommendation-list">

              {suggestions.map(
                (suggestion, index) => (

                  <div
                    className="recommendation-item"
                    key={index}
                  >

                    <div className="recommendation-number">

                      {index + 1}

                    </div>


                    <div>

                      <strong>

                        {typeof suggestion === "string"
                          ? suggestion
                          : suggestion.title ||
                            suggestion.text ||
                            JSON.stringify(
                              suggestion
                            )}

                      </strong>

                    </div>

                  </div>

                )
              )}

            </div>

          </section>

        )}

      </main>

    </div>
  );
}


/* ============================================================
   SCORE METRIC
============================================================ */

function ScoreMetric({
  label,
  value,
  description,
}) {

  /*
   * null means that HireLens did not have enough
   * skill information to calculate this metric.
   */

  const hasValue =
    value !== null &&
    value !== undefined;


  const numericValue =
    Number(value ?? 0);


  return (

    <div className="score-metric">

      <div className="metric-header">

        <strong>
          {label}
        </strong>


        <span>

          {hasValue
            ? `${Math.round(numericValue)}%`
            : "N/A"}

        </span>

      </div>


      {hasValue && (

        <div className="progress-track">

          <div
            className="progress-fill"
            style={{
              width: `${Math.min(
                100,
                Math.max(
                  0,
                  numericValue
                )
              )}%`,
            }}
          />

        </div>

      )}


      <p>
        {description}
      </p>

    </div>

  );
}


/* ============================================================
   SKILL CARD
============================================================ */

function SkillCard({
  title,
  icon,
  items,
  positive,
}) {

  return (

    <section className="panel skill-card">

      <div className="panel-title">

        <span
          className={`skill-icon ${
            positive
              ? "positive"
              : "negative"
          }`}
        >

          {icon}

        </span>


        <div>

          <h2>
            {title}
          </h2>


          <p>
            {items.length} identified
          </p>

        </div>

      </div>


      <div className="chips">

        {items.length ? (

          items.map(
            (item, index) => (

              <span
                className="chip"
                key={index}
              >
                {item}
              </span>

            )
          )

        ) : (

          <span className="muted">
            None identified
          </span>

        )}

      </div>

    </section>

  );
}