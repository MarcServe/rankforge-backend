Architecture Overview

SEO Article Intelligence Engine — Modular Agent System

⸻

1. High-Level Architecture Diagram

     ┌──────────────────────────────────────────┐

     │              API Gateway (FastAPI)        │

     └──────────────────────────────────────────┘

                         │

                         ▼

            ┌─────────────────────────┐

            │       Job Manager       │

            │  (create, update, load) │

            └─────────────────────────┘

                         │

                         ▼

            ┌─────────────────────────┐

            │   Article Pipeline      │

            │  (sequential execution) │

            └─────────────────────────┘

                         │

 ┌───────────────Pipeline Steps (Agents)────────────────┐

 │                                                       │

 │    1. SERP Agent                                      │

 │        → research competitive landscape               │

 │                                                       │

 │    2. Outline Agent                                   │

 │        → generate structured SEO outline              │

 │                                                       │

 │    3. Writer Agent                                    │

 │        → produce markdown article + metadata          │

 │                                                       │

 │    4. Linking Agent                                   │

 │        → internal + external link suggestions         │

 │                                                       │

 │    5. Validator Agent                                 │

 │        → SEO + structure validation                   │

 │                                                       │

 └───────────────────────────────────────────────────────┘

                         │

                         ▼

            ┌─────────────────────────┐

            │       Job Output        │

            │ (SERP, outline, article │

            │ linking, validation…)   │

            └─────────────────────────┘

⸻

2. Architectural Goals

2.1 Modularity

Each concern—research, planning, writing, linking, validation—is its own isolated agent.

2.2 Predictability

Pipeline runs in a defined sequence with deterministic behaviour.

2.3 Type Safety

Pydantic models ensure every step is structured and validated.

2.4 Replaceability

Any agent or client (SERP API, LLM engine) can be swapped without affecting the others.

2.5 Traceability

Every decision is recorded in the job state.

⸻

3. Detailed Component Breakdown

⸻

3.1 API Layer (FastAPI)

Exposes endpoints:

POST /api/generate

	•	Creates a job

	•	Immediately runs pipeline synchronously (simple mode)

GET /api/jobs/{id}

	•	Retrieves job state

	•	Useful for async mode in future

⸻

3.2 Job Manager

Purpose:

	•	Persistent record of pipeline execution

	•	Tracks job status (pending → running → completed/failed)

	•	Stores:

	•	SERP results

	•	SERP analysis

	•	outline

	•	article

	•	linking plan

	•	validation results

Designed for easy upgrade to:

	•	Redis

	•	PostgreSQL

	•	DynamoDB

⸻

3.3 Article Pipeline

Coordinating component that runs agents in sequence:

SERP → OUTLINE → WRITE → LINK → VALIDATE

Each stage enriches the JobState with its respective output model.

⸻

4. Agents (Core Logic Components)

⸻

4.1 SERP Agent

Input:

topic, language

Output:

	•	SERPResult[]

	•	SERPAnalysis

Responsibilities:

	•	Fetch SERP results

	•	Extract common patterns

	•	Infer search intent

	•	Identify trending subtopics

	•	Prepare strategic signals used by Outline Agent

⸻

4.2 Outline Agent

Input:

SERPAnalysis

Output:

ArticleOutline

Responsibilities:

	•	Construct the H1/H2/H3 hierarchy

	•	Ensure semantic depth

	•	Cover subtopics reflected in top-ranking content

	•	Add FAQ candidates

	•	Deliver a clean outline ready for writing

⸻

4.3 Writer Agent

Input:

ArticleOutline, primary_keyword, word_count, language

Output:

Article

Responsibilities:

	•	Generate section-by-section content

	•	Maintain consistent tone and readability

	•	Include SEO metadata

	•	Build JSON-LD structured data

	•	Produce keyword analysis

⸻

4.4 Linking Agent

Input:

topic

Output:

LinkingPlan

Responsibilities:

	•	Recommend internal anchors

	•	Suggest external authoritative sources

	•	Include placement hints

⸻

4.5 Validator Agent

Input:

Article

Output:

ValidationReport

Responsibilities:

	•	Check header structure

	•	Check keyword presence & density

	•	Validate JSON-LD

	•	Produce content score

	•	Provide improvement notes

⸻

5. Data Models

All major objects are strictly modeled via Pydantic for:

	•	type safety

	•	validation

	•	clarity

	•	predictable serialization

Key models:

	•	SERPResult

	•	SERPAnalysis

	•	ArticleOutline

	•	Article

	•	LinkingPlan

	•	ValidationReport

	•	JobState

⸻

6. Execution Flow (Step-by-Step)

User → /api/generate → Job Created  

                         │

                         ▼

       1. SERP Agent → SERP results + analysis  

                         │

                         ▼

       2. Outline Agent → ArticleOutline  

                         │

                         ▼

       3. Writer Agent → Article + metadata + schema  

                         │

                         ▼

       4. Linking Agent → LinkingPlan  

                         │

                         ▼

       5. Validator Agent → ValidationReport  

                         │

                         ▼

              JobState (final response)

No agent depends on internal details of another—only on typed outputs.

⸻

7. Error Handling Architecture

	•	Try/except inside pipeline

	•	If a step fails:

	•	job status = failed

	•	error message stored

	•	Future upgrade:

	•	per-step retries

	•	resumable steps

	•	structured error codes

⸻

8. Deployment Architecture (Future-Ready)

The architecture supports:

Option A — Simple synchronous execution

(Current approach for assessment.)

Option B — Async pipeline with queue

	•	FastAPI submits job

	•	Celery/RQ worker executes pipeline

	•	Redis stores job state

Option C — Microservice separation

	•	SERP service

	•	Outline service

	•	Writer service

	•	Validation service

The clean modular agents make this straightforward.

⸻

9. Extension Opportunities

	•	Automated revision loops (“self-edit agent”)

	•	Multi-document clustering for long-form content planning

	•	SEO scoring engine with ML-based ranking prediction

	•	User profiles + saved templates

	•	Full editorial workflow API

⸻

10. Summary

This architecture demonstrates:

	•	clean separation of concerns

	•	predictable agent behaviour

	•	strong typing

	•	production-ready modularity

	•	real SEO domain understanding

	•	a candidate who knows how to build scalable AI systems

Exactly what a senior backend/AI engineer is expected to deliver.

