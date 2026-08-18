# backend/app/routers/analysis.py

import json

from fastapi import (
    APIRouter,
    Depends,
    Header,
    HTTPException
)

from sqlalchemy.orm import Session

from ..database import get_db

from ..models.resume import Resume

from ..models.analysis import Analysis

from ..schemas.analysis import AnalyzeRequest

from ..services.auth import get_user_id

from ..services.resume_parser import (
    extract_skills,
    extract_keywords,
    requirement_matches_resume,
)

from ..services.embeddings import similarity

from ..services.ai_analyzer import (
    analyze_with_ai
)


router = APIRouter(
    prefix="/api/analysis",
    tags=["Analysis"]
)


# =========================================================
# AUTH
# =========================================================

def current_user(
    authorization: str = Header(...)
):

    if not authorization.startswith(
        "Bearer "
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid authorization header"
        )


    token = authorization.split(
        " ",
        1
    )[1]


    try:

        return get_user_id(
            token
        )

    except Exception:

        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )


# =========================================================
# ANALYZE
# =========================================================

@router.post("")
def analyze(

    data: AnalyzeRequest,

    user_id: int = Depends(
        current_user
    ),

    db: Session = Depends(
        get_db
    )
):


    # =====================================================
    # FIND RESUME
    # =====================================================

    resume = (

        db.query(
            Resume
        )

        .filter(

            Resume.id
            ==
            data.resume_id,

            Resume.user_id
            ==
            user_id
        )

        .first()
    )


    if not resume:

        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )


    # =====================================================
    # EXTRACT CANONICAL SKILLS
    # =====================================================

    resume_skills = extract_skills(
        resume.text
    )

    job_skills = extract_skills(
        data.job_description
    )


    # =====================================================
    # MATCHING / MISSING
    # =====================================================

    matching = (
        resume_skills
        &
        job_skills
    )

    missing = (
        job_skills
        -
        resume_skills
    )


    # =====================================================
    # SEMANTIC FIT
    # =====================================================

    semantic = similarity(

        resume.text,

        data.job_description
    )


    semantic = max(

        0.0,

        min(

            1.0,

            float(
                semantic
            )
        )
    )


    # =====================================================
    # KEYWORD COVERAGE
    # =====================================================

    resume_keywords = extract_keywords(
        resume.text
    )

    job_keywords = extract_keywords(
        data.job_description
    )


    matching_keywords = (
        resume_keywords
        &
        job_keywords
    )


    if job_keywords:

        keyword_score = (

            len(
                matching_keywords
            )

            /

            len(
                job_keywords
            )
        )

    else:

        keyword_score = 0.0


    keyword_score = max(

        0.0,

        min(

            1.0,

            float(
                keyword_score
            )
        )
    )


    # =====================================================
    # GROQ ANALYSIS
    # =====================================================

    ai_result = analyze_with_ai(

        resume.text,

        data.job_description,

        matching,

        missing
    )


    # =====================================================
    # AI REQUIREMENTS
    # =====================================================

    ai_requirements = ai_result.get(

        "requirements",

        {}
    )


    if not isinstance(

        ai_requirements,

        dict
    ):

        ai_requirements = {}


    ai_required = ai_requirements.get(

        "required",

        []
    )


    ai_preferred = ai_requirements.get(

        "preferred",

        []
    )


    if not isinstance(

        ai_required,

        list
    ):

        ai_required = []


    if not isinstance(

        ai_preferred,

        list
    ):

        ai_preferred = []


    # =====================================================
    # REQUIRED REQUIREMENTS
    # =====================================================

    required_results = []

    required_total = 0

    required_matched = 0


    for requirement in ai_required:


        if not isinstance(

            requirement,

            dict
        ):

            continue


        skill = str(

            requirement.get(

                "skill",

                ""
            )
        ).strip()


        if not skill:

            continue


        matched = requirement_matches_resume(

            skill,

            resume.text
        )


        required_total += 1


        if matched:

            required_matched += 1


        required_results.append({

            "skill": skill,

            "matched": matched,

            "importance":
                requirement.get(

                    "importance",

                    "high"
                ),

            "reason":
                requirement.get(

                    "reason",

                    ""
                )
        })


    # =====================================================
    # PREFERRED REQUIREMENTS
    # =====================================================

    preferred_results = []

    preferred_total = 0

    preferred_matched = 0


    for requirement in ai_preferred:


        if not isinstance(

            requirement,

            dict
        ):

            continue


        skill = str(

            requirement.get(

                "skill",

                ""
            )
        ).strip()


        if not skill:

            continue


        matched = requirement_matches_resume(

            skill,

            resume.text
        )


        preferred_total += 1


        if matched:

            preferred_matched += 1


        preferred_results.append({

            "skill": skill,

            "matched": matched,

            "importance":
                requirement.get(

                    "importance",

                    "medium"
                ),

            "reason":
                requirement.get(

                    "reason",

                    ""
                )
        })


    # =====================================================
    # REQUIREMENT SCORES
    # =====================================================

    if required_total > 0:

        required_score = (

            required_matched
            /
            required_total
        )

    else:

        required_score = None


    if preferred_total > 0:

        preferred_score = (

            preferred_matched
            /
            preferred_total
        )

    else:

        preferred_score = None


    # =====================================================
    # FINAL REQUIREMENT SCORE
    #
    # REQUIRED  = 75%
    # PREFERRED = 25%
    # =====================================================

    if (

        required_score is not None

        and

        preferred_score is not None

    ):

        requirement_score = (

            required_score * 0.75

            +

            preferred_score * 0.25
        )


    elif required_score is not None:

        requirement_score = (
            required_score
        )


    elif preferred_score is not None:

        requirement_score = (
            preferred_score
        )


    else:

        # Fallback to canonical
        # deterministic skill matching.

        if job_skills:

            requirement_score = (

                len(
                    matching
                )

                /

                len(
                    job_skills
                )
            )

        else:

            requirement_score = 0.0


    requirement_score = max(

        0.0,

        min(

            1.0,

            float(
                requirement_score
            )
        )
    )


    # =====================================================
    # FINAL SCORE
    #
    # SEMANTIC      40%
    # REQUIREMENTS  40%
    # KEYWORDS      20%
    # =====================================================

    overall_score = (

        semantic * 0.40

        +

        requirement_score * 0.40

        +

        keyword_score * 0.20
    )


    score = round(

        max(

            0.0,

            min(

                100.0,

                overall_score * 100
            )
        ),

        1
    )


    # =====================================================
    # SCORE BREAKDOWN
    # =====================================================

    score_breakdown = {

        "overall_match":
            score,

        "semantic_fit":
            round(

                semantic * 100,

                1
            ),

        "skills_match":
            round(

                requirement_score * 100,

                1
            ),

        "keyword_coverage":
            round(

                keyword_score * 100,

                1
            ),

        "required_match":

            (

                round(

                    required_score * 100,

                    1
                )

                if required_score is not None

                else None
            ),

        "preferred_match":

            (

                round(

                    preferred_score * 100,

                    1
                )

                if preferred_score is not None

                else None
            )
    }


    # =====================================================
    # AI TEXT
    # =====================================================

    explanation = ai_result.get(

        "explanation",

        ""
    )


    strengths = ai_result.get(

        "strengths",

        []
    )


    gaps = ai_result.get(

        "gaps",

        []
    )


    suggestions = ai_result.get(

        "suggestions",

        []
    )


    project_relevance = ai_result.get(

        "project_relevance",

        ""
    )


    experience_relevance = ai_result.get(

        "experience_relevance",

        ""
    )


    if not isinstance(

        strengths,

        list
    ):

        strengths = [
            str(
                strengths
            )
        ]


    if not isinstance(

        gaps,

        list
    ):

        gaps = [
            str(
                gaps
            )
        ]


    if not isinstance(

        suggestions,

        list
    ):

        suggestions = [
            str(
                suggestions
            )
        ]


    # =====================================================
    # DATABASE
    # =====================================================

    explanation_data = {

        "summary":
            explanation,

        "strengths":
            strengths,

        "gaps":
            gaps,

        "project_relevance":
            project_relevance,

        "experience_relevance":
            experience_relevance
    }


    explanation_for_database = json.dumps(

        explanation_data
    )


    analysis = Analysis(

        user_id=
            user_id,

        resume_id=
            resume.id,

        job_description=
            data.job_description,

        match_score=
            score,

        matching_skills=
            json.dumps(

                sorted(
                    matching
                )
            ),

        missing_skills=
            json.dumps(

                sorted(
                    missing
                )
            ),

        explanation=
            explanation_for_database,

        suggestions=
            json.dumps(

                suggestions
            )
    )


    db.add(
        analysis
    )


    db.commit()


    db.refresh(
        analysis
    )


    # =====================================================
    # RESPONSE
    # =====================================================

    return {

        "id":
            analysis.id,

        "resume_id":
            resume.id,

        "match_score":
            score,

        "score_breakdown":
            score_breakdown,

        "matching_skills":
            sorted(
                matching
            ),

        "missing_skills":
            sorted(
                missing
            ),

        "requirement_analysis": {

            "required":
                required_results,

            "preferred":
                preferred_results,

            "required_matched":
                required_matched,

            "required_total":
                required_total,

            "preferred_matched":
                preferred_matched,

            "preferred_total":
                preferred_total
        },

        "keyword_analysis": {

            "matching_keywords":
                sorted(
                    matching_keywords
                ),

            "job_keywords":
                sorted(
                    job_keywords
                )
        },

        "ai_assessment": {

            "explanation":
                explanation,

            "strengths":
                strengths,

            "gaps":
                gaps,

            "project_relevance":
                project_relevance,

            "experience_relevance":
                experience_relevance
        },

        "suggestions":
            suggestions
    }


# =========================================================
# HISTORY
# =========================================================

@router.get("/history")
def history(

    user_id: int = Depends(
        current_user
    ),

    db: Session = Depends(
        get_db
    )
):

    rows = (

        db.query(
            Analysis
        )

        .filter(

            Analysis.user_id
            ==
            user_id
        )

        .order_by(

            Analysis.created_at.desc()
        )

        .all()
    )


    return [

        {

            "id":
                row.id,

            "match_score":
                row.match_score,

            "created_at":
                row.created_at,

            "resume_id":
                row.resume_id
        }

        for row in rows
    ]