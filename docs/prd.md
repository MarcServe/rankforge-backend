Product Requirements Document (PRD)

SEO Article Intelligence Engine — Backend System

⸻

1. Overview

This system generates SEO-optimized, publish-ready articles by combining SERP intelligence, structured planning, agent-based content generation, and automated SEO validation.

It goes beyond text generation:

It thinks like a content strategist, not a chatbot.

The backend is responsible for:

	•	SERP research

	•	Topic and subtopic extraction

	•	Outline generation

	•	Natural article writing

	•	SEO metadata + structured schema

	•	Internal/external linking recommendations

	•	SEO quality validation

	•	Job tracking and resumability

⸻

2. Core Use Case

User Input:

A business submits a topic like “best productivity tools for remote teams” and optional parameters:

	•	target_word_count (default: 1500)

	•	language (default: English)

System Output:

A complete article package including:

	•	Article body (markdown)

	•	SEO title + meta description

	•	JSON-LD structured data

	•	Keyword analysis

	•	Internal linking strategy

	•	External reference recommendations

	•	Validation report

	•	Traceable SERP findings

	•	Full outline hierarchy

Everything is returned via the API and stored inside the job record.

⸻

3. Functional Requirements

3.1 Inputs

Field	Type	Default	Required	Description

topic	string	—	✓	Target query or keyword

word_count	int	1500	✗	Preferred article length

language	string	“en”	✗	ISO language code

⸻

3.2 Outputs

3.2.1 Primary Output

	•	Full article in markdown

	•	Proper header hierarchy (H1/H2/H3)

	•	Natural, non-robotic prose

3.2.2 SEO Metadata

	•	Title tag (55–60 chars)

	•	Meta description (140–160 chars)

3.2.3 Keyword Analysis

	•	Primary keyword

	•	5–10 secondary keywords

	•	Semantic keyword list

	•	Keyword density computation

3.2.4 Structured Data

	•	Schema.org Article JSON-LD

	•	Required properties: headline, about, inLanguage, etc.

3.2.5 Internal Linking

	•	3–5 anchor text suggestions

	•	Each with: anchor → target slug

3.2.6 External References

	•	2–4 authoritative sources

	•	Each with recommended placement point

3.2.7 Validation Report

Includes:

	•	header structure check

	•	keyword placement

	•	keyword density

	•	schema presence

	•	content score

	•	warnings / improvement notes

3.2.8 Traceable Pipeline Data

	•	raw SERP results

	•	SERP analysis summary

	•	outline model

⸻

4. Non-Functional Requirements

4.1 Reliability

	•	Pipeline must continue execution even if one subtask fails (fallback + error reporting).

	•	Architecture supports job resumability.

4.2 Scalability

	•	Design supports queue-based async execution (Celery, RQ, etc.)

	•	All components can scale independently due to clear modularity.

4.3 Observability

	•	Job status stored in memory or DB (pending → running → completed/failed).

	•	Error messages included in JobState.

4.4 Maintainability

	•	Agent separation allows each module to evolve independently.

	•	Pydantic schemas enforce data consistency.

4.5 Determinism

	•	Same input → same output structure

	•	Predictable agent logic

⸻

5. Architectural Constraints

	•	Pydantic v2 for typed data models

	•	External SERP provider OR mock data

	•	LLM interaction must be contained inside the WriterAgent only

	•	No blending of responsibilities across agents

	•	JSON-serializable outputs

⸻

6. Success Criteria

Evaluators will consider the system successful if:

✔ The pipeline is logically coherent and modular

Each stage produces the correct data model and feeds cleanly into the next.

✔ The article demonstrates real SEO discipline

(keyword placement, structure, semantic coverage)

✔ Errors and retries are handled cleanly

✔ Code quality meets senior-level expectations

Clean, typed, deterministic, separated, testable.

⸻

7. Out of Scope

	•	UI or front-end

	•	Full async job queue

	•	Database migrations

	•	Real SERP or LLM billing integrations

(All are easily pluggable in future.)

⸻

8. Future Enhancements

Optional stretch goals:

	•	Full async pipeline (Celery, Redis)

	•	Revision agent (automated self-editing based on validator feedback)

	•	Multi-language SEO scoring

	•	Long-form content planning generator

⸻

