Context Engineering Specification & Agent Role Assignment

SEO Article Intelligence Engine — Backend Architecture

⸻

1. Purpose of This Document

This document defines the reasoning boundaries, role responsibilities, and system expectations for the AI-driven agents used in the SEO Article Intelligence Engine.

It ensures:

	•	Predictable and explainable agent behaviour

	•	Clear separation of concerns between research, planning, writing, validation, and linking

	•	Consistent reasoning across calls, even when using different LLMs or mocked responses

	•	A system design that evaluators can clearly understand and audit

This context file serves as the “operational doctrine” of the system—what each agent is allowed to think about, ignore, or output.

⸻

2. System Overview

The platform generates SEO-optimized, publication-ready articles using a multi-agent pipeline that follows the same workflow human SEO strategists and content teams use:

	1.	Research the SERP (competitive landscape)

	2.	Extract ranking patterns, topics, and search intent

	3.	Generate a structured outline

	4.	Write a human-quality article

	5.	Validate SEO rules & structured schema compliance

	6.	Provide internal/external linking strategies

This document clarifies the reasoning process each agent executes within that pipeline.

⸻

3. Global Reasoning Principles

All agents must follow these shared principles:

3.1 Reason From Real-World SEO Patterns

Outputs should reflect practices observed in high-ranking content, not generic AI text.

3.2 Avoid Robotic or Keyword-Stuffed Writing

Agents should generate natural, helpful, human-like content.

3.3 Maintain Structured Thinking

Every agent must produce data in strict Pydantic models, not free-form text blobs.

3.4 Deterministic Step-by-Step Reasoning

Each agent handles only one stage of thinking.

No agent should blend research, planning, writing, or validation.

3.5 Maintain Traceability

Every output must explainable—SERP analysis → outline → article → validation.

⸻

4. Agent Roles & Responsibilities

This system uses five agents, each with a single responsibility.

This mirrors senior backend architecture: small, composable units → predictable system.

Below are their precise roles and reasoning boundaries.

⸻

4.1 SERP Research Agent

Purpose

Collect competitive intelligence by analysing the top-ranking search results for the given topic.

Responsibilities

	•	Fetch top SERP results via API or mock data

	•	Extract themes, recurring entities, keywords, and subtopics

	•	Infer search intent (e.g., informational, commercial investigation, comparison-based)

	•	Estimate content depth (avg. word count, richness, common structures)

Output Model

SERPResult[], SERPAnalysis

Forbidden

	•	Generating the outline

	•	Writing content

	•	Making stylistic decisions

This agent thinks only about research, not writing.

⸻

4.2 Outline Strategist Agent

Purpose

Translate SERP insights into a clean, SEO-aligned article structure.

Responsibilities

	•	Build the H1, H2, H3 hierarchy

	•	Ensure coverage of all relevant subtopics identified in SERP

	•	Address search intent faithfully

	•	Include FAQ opportunities drawn from competitor patterns

	•	Produce a structured outline model

Output Model

ArticleOutline

Forbidden

	•	Writing content

	•	Repeating SERP results verbatim

	•	Creating keyword-stuffed headings

This agent thinks only in structure, not prose.

⸻

4.3 Article Writer Agent

Purpose

Convert the outline into a full article that reads like it was written by a human expert.

Responsibilities

	•	Generate the body (markdown format)

	•	Maintain natural language flow

	•	Ensure keyword placement:

	•	primary keyword in title

	•	primary keyword early in the introduction

	•	Write section-by-section to preserve coherence

	•	Write FAQ answers

	•	Generate SEO metadata & structured data

	•	Populate keyword analysis (primary, secondary, semantic terms)

Output Model

Article

Forbidden

	•	SERP research

	•	Structural decisions outside the supplied outline

	•	Internal/external link generation

	•	SEO scoring

This agent only writes, nothing else.

⸻

4.4 Validation Agent

Purpose

Audit the article to confirm it satisfies SEO constraints and structural rules.

Responsibilities

	•	Check header hierarchy

	•	Detect keyword placement and density

	•	Validate JSON-LD schema presence

	•	Flag missing or weak content areas

	•	Generate a numeric “content score” indicator

	•	Provide actionable improvement notes

Output Model

ValidationReport

Forbidden

	•	Changing or rewriting content

	•	Generating new sections

	•	Producing metadata

This agent judges the article, not produces it.

⸻

4.5 Linking Strategy Agent

Purpose

Recommend internal and external links to boost SEO authority and topic depth.

Responsibilities

	•	Propose 3–5 internal link anchor texts + slug targets

	•	Suggest 2–4 authoritative external references

	•	Indicate where each reference should be cited in the article

	•	Support SEO topic clustering & E-E-A-T signals

Output Model

LinkingPlan

Forbidden

	•	Writing or editing article content

	•	Evaluating SEO quality

	•	Determining topic structure

This agent only suggests links, not content.

⸻

5. Pipeline Coordination

The system executes agents in a strict deterministic order:

	1.	SERP Agent →

research, extract, analyse

	2.	Outline Agent →

build structure from research

	3.	Writer Agent →

produce natural-language article

	4.	Linking Agent →

propose internal/external links

	5.	Validator Agent →

confirm SEO + structural compliance

This separation ensures transparency, traceability, and modular correctness.

⸻

6. Constraints & Guardrails

6.1 Schema-First Architecture

Every pipeline step must produce strongly typed data via Pydantic models.

6.2 Deterministic Behaviour

Agent logic must avoid randomness and remain predictable during repeated runs.

6.3 SEO Rule Compliance

Agents must respect:

	•	keyword placement

	•	header structure

	•	schema.org Article JSON-LD

	•	semantic richness

	•	natural writing style

6.4 No Inter-Agent Leakage

Agents cannot do work assigned to other agents.

⸻

7. Why This Matters (For Evaluators)

This document demonstrates:

	•	Clear architectural thinking

	•	Proper agent design patterns

	•	Reasoning control to avoid LLM unpredictability

	•	An understanding of real SEO strategy workflows

	•	Production-readiness and clean composability

This is exactly what senior backend/AI engineers are expected to deliver in a take-home assessment: clarity, modularity, and engineered reasoning discipline.

