# backend/app/services/ai_analyzer.py

import json

from groq import Groq

from ..config import GROQ_API_KEY


def analyze_with_ai(
    resume_text,
    job_description,
    matching,
    missing
):

    try:

        client = Groq(
            api_key=GROQ_API_KEY
        )

        prompt = f"""
You are an expert technical recruiter and job
requirements analyst.

Analyze this candidate's resume against the job description.

The candidate is primarily targeting Software Engineer /
Software Development Engineer (SDE) roles.

The candidate also has development experience.

Use ONLY information present in the resume and job description.

DO NOT invent:
- skills
- projects
- internships
- employment
- certifications
- technologies
- achievements
- experience

Your job is to identify the ACTUAL requirements in the
job description and classify them as REQUIRED or PREFERRED.

A requirement is REQUIRED when the job description clearly
uses language such as:

- required
- must have
- essential
- minimum qualifications
- should have
- need
- strong knowledge of

A requirement is PREFERRED when the job description clearly
uses language such as:

- preferred
- nice to have
- bonus
- plus
- desirable
- optional

If the job description does not explicitly classify a skill,
use its surrounding context and responsibility statements.

Do NOT classify every technology as required.

Detected matching skills from the rule-based analyzer:

{sorted(matching)}

Detected missing skills from the rule-based analyzer:

{sorted(missing)}


RESUME:

{resume_text[:12000]}


JOB DESCRIPTION:

{job_description[:10000]}


Return ONLY valid JSON.

Use EXACTLY this structure:

{{
    "requirements": {{
        "required": [
            {{
                "skill": "concise requirement name",
                "importance": "high",
                "reason": "Short explanation based on the job description."
            }}
        ],

        "preferred": [
            {{
                "skill": "concise requirement name",
                "importance": "medium",
                "reason": "Short explanation based on the job description."
            }}
        ]
    }},

    "explanation": "Detailed explanation of the candidate's overall fit.",

    "strengths": [
        "Specific strength supported by the resume.",
        "Specific strength supported by the resume.",
        "Specific strength supported by the resume."
    ],

    "gaps": [
        "Specific requirement not clearly demonstrated.",
        "Specific requirement not clearly demonstrated."
    ],

    "project_relevance": "Explain how the candidate's projects relate to this particular role.",

    "experience_relevance": "Explain how the candidate's academic, project, or professional experience relates to this role.",

    "suggestions": [
        "Specific improvement to make the resume stronger.",
        "Specific improvement to make the resume stronger.",
        "Specific improvement to make the resume stronger."
    ]
}}

Rules:

1. Requirement names must be concise.

2. Do not use long sentences as the skill name.

3. Use canonical names where possible.

Examples:

"relational database experience" -> "SQL"

"Amazon Web Services" -> "AWS"

"object oriented programming" -> "OOP"

"data structures and algorithms" -> "Data Structures & Algorithms"

"version control systems" -> "Git"

"RESTful web services" -> "REST API"

4. If the job requires SQL, return:
"SQL"

Do NOT return:
"relational database experience"

5. If the job requires AWS, return:
"AWS"

Do NOT return:
"cloud platform experience"

6. If a requirement has multiple equivalent technologies,
use the most recognizable canonical requirement.

7. Do not create requirements that are not supported by
the job description.

8. Do not classify preferred requirements as required.

9. Do not classify required requirements as preferred.

10. If there are no preferred requirements, return [].

11. If there are no clearly required requirements, return [].

12. Project relevance must refer only to projects actually
present in the resume.

13. Experience relevance must distinguish academic/personal
projects from professional employment.

14. Recommendations should be realistic and should not tell
the candidate to falsely add skills to the resume.
"""

        response = client.chat.completions.create(

            model="openai/gpt-oss-120b",

            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a precise technical recruiter "
                        "and job requirements analyst. "
                        "Return valid JSON only."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.1,

            response_format={
                "type": "json_object"
            }
        )

        content = (
            response
            .choices[0]
            .message
            .content
        )

        if not content:

            raise ValueError(
                "Empty response from Groq."
            )

        data = json.loads(
            content
        )

        requirements = data.get(
            "requirements",
            {}
        )

        if not isinstance(
            requirements,
            dict
        ):
            requirements = {}

        required = requirements.get(
            "required",
            []
        )

        preferred = requirements.get(
            "preferred",
            []
        )

        if not isinstance(
            required,
            list
        ):
            required = []

        if not isinstance(
            preferred,
            list
        ):
            preferred = []

        strengths = data.get(
            "strengths",
            []
        )

        gaps = data.get(
            "gaps",
            []
        )

        suggestions = data.get(
            "suggestions",
            []
        )

        if not isinstance(
            strengths,
            list
        ):
            strengths = [
                str(strengths)
            ]

        if not isinstance(
            gaps,
            list
        ):
            gaps = [
                str(gaps)
            ]

        if not isinstance(
            suggestions,
            list
        ):
            suggestions = [
                str(suggestions)
            ]

        return {
            "requirements": {
                "required": required,
                "preferred": preferred
            },

            "explanation": data.get(
                "explanation",
                ""
            ),

            "strengths": strengths,

            "gaps": gaps,

            "project_relevance": data.get(
                "project_relevance",
                ""
            ),

            "experience_relevance": data.get(
                "experience_relevance",
                ""
            ),

            "suggestions": suggestions
        }

    except Exception as e:

        print(
            "Groq AI analysis failed:",
            e
        )

        return {
            "requirements": {
                "required": [],
                "preferred": []
            },

            "explanation": (
                f"The resume has "
                f"{len(matching)} detected matching skills "
                f"and "
                f"{len(missing)} potential skill gaps."
            ),

            "strengths": [
                "Relevant technical skills were detected in the resume."
            ],

            "gaps": [
                "Review the job requirements that are not clearly demonstrated in the resume."
            ],

            "project_relevance": (
                "AI project-relevance analysis was unavailable."
            ),

            "experience_relevance": (
                "AI experience-relevance analysis was unavailable."
            ),

            "suggestions": [
                "Move the most relevant skills and projects closer to the top of the resume.",
                "Add measurable outcomes to relevant project and experience bullets.",
                "Address missing skills only when you genuinely have relevant experience."
            ]
        }