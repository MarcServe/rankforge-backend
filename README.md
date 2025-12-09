# RankForge Backend — SEO Article Intelligence Engine

An **agent-based backend service** that generates SEO-optimized, publish-ready articles by combining SERP intelligence, structured planning, AI-powered content generation, and automated SEO validation.

## Features

- **SERP Research Agent**: Analyzes top 10 search results to understand competitive landscape
- **Outline Strategist Agent**: Builds SEO-aligned H1/H2/H3 structure from research
- **Article Writer Agent**: Generates natural, human-quality content via GPT-4
- **Validation Agent**: Enforces SEO rules and produces quality scores
- **Linking Agent**: Suggests internal/external link opportunities

## Tech Stack

- **Python 3.9+**
- **FastAPI** (REST API)
- **Pydantic v2** (Data validation)
- **OpenAI API** (Content generation)
- **SerpAPI** (Search result analysis)
- **pytest** (Testing)

---

## Step-by-Step Setup Guide

### Step 1: Clone the Repository

```bash
git clone https://github.com/marcserve/rankforge-backend.git
cd rankforge-backend
```

### Step 2: Create a Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

You should see `(venv)` at the beginning of your terminal prompt.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Keys

Create a file named `.env` in the root directory:

```bash
touch .env
```

Open the `.env` file and add your API keys:

```
SERP_USE_MOCK=False
OPENAI_API_KEY=sk-your-openai-api-key-here
SERPAPI_API_KEY=your-serpapi-api-key-here
```

**Where to get keys:**
- **OpenAI API Key**: https://platform.openai.com/api-keys
- **SerpAPI Key**: https://serpapi.com/manage-api-key

> **Note:** If you don't have API keys, set `SERP_USE_MOCK=True` to use mock data for testing.

### Step 5: Start the Server

```bash
uvicorn src.main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

### Step 6: Open the API Dashboard

Open your browser and go to:

**http://127.0.0.1:8000/docs**

This is the interactive Swagger UI where you can test the API.

---

## How to Generate an Article

### Using the Swagger UI (Recommended for Testing)

1. Go to **http://127.0.0.1:8000/docs**
2. Click on **POST /api/generate** to expand it
3. Click the **"Try it out"** button
4. Replace the request body with your topic:

```json
{
  "topic": "Best Consulting Companies",
  "word_count": 1500,
  "language": "en"
}
```

5. Click **"Execute"**
6. Wait 20-30 seconds for the AI to research and write
7. Scroll down to see the full JSON response

### Using cURL (Command Line)

```bash
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Best Consulting Companies",
    "word_count": 1500,
    "language": "en"
  }'
```

### Using Python

```python
import requests

response = requests.post(
    "http://localhost:8000/api/generate",
    json={
        "topic": "Best Consulting Companies",
        "word_count": 1500,
        "language": "en"
    }
)

data = response.json()
print(data["article"]["body_markdown"])
```

---

## Understanding the Response

The API returns a comprehensive JSON object:

| Field | Description |
|-------|-------------|
| `id` | Unique job identifier |
| `status` | Job status: `pending`, `running`, `completed`, `failed` |
| `input` | Your original request parameters |
| `serp_results` | Raw search engine results (titles, URLs, snippets) |
| `serp_analysis` | Extracted keywords, intent, and subtopics |
| `outline` | Structured H1/H2/H3 article hierarchy |
| `article` | The generated article with markdown body |
| `article.seo` | Meta title and meta description |
| `article.keyword_analysis` | Primary, secondary, and semantic keywords |
| `article.structured_data` | Schema.org JSON-LD for SEO |
| `linking_plan` | Internal and external link suggestions |
| `validation` | SEO compliance report and content score |

**See full example:** [example_output.json](example_output.json)

---

## Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v
```

---

## Project Structure

```
src/
├── agents/           # Core AI agents
│   ├── serp_agent.py       # SERP research & analysis
│   ├── outline_agent.py    # Structure generation
│   ├── writer_agent.py     # Content generation
│   ├── validator_agent.py  # SEO validation
│   └── linking_agent.py    # Link suggestions
├── clients/          # External service wrappers
│   ├── serp_client.py      # SerpAPI integration
│   └── llm_client.py       # OpenAI integration
├── models/           # Pydantic schemas
├── services/         # Business logic
│   ├── pipeline.py         # Agent orchestration
│   └── job_manager.py      # Job state management
├── routes/           # API endpoints
└── utils/            # Helper functions

docs/
├── context.md        # Agent role definitions
├── prd.md            # Product requirements
└── architecture.md   # System design

tests/
├── test_pipeline.py       # Integration tests
└── test_seo_validator.py  # Unit tests
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/generate` | Start article generation |
| `GET` | `/api/jobs/{job_id}` | Get job status/result |
| `GET` | `/health` | Health check |

---

## Design Decisions

### 1. Agent-Based Architecture
Each concern (research, planning, writing, validation, linking) is isolated into its own agent. This ensures:
- **Single Responsibility**: Each agent does one thing well
- **Testability**: Agents can be unit tested independently
- **Flexibility**: Swap implementations without affecting others

### 2. Schema-First Development
All data flows through strongly-typed Pydantic models (`JobState`, `Article`, `SERPAnalysis`). This provides:
- Runtime validation
- Auto-generated API documentation
- Predictable data shapes across the pipeline

### 3. Graceful Degradation
If external APIs fail, the system falls back to mock data rather than crashing. This ensures:
- Development without API keys
- Resilience in production
- Easy testing

### 4. Pipeline Orchestration
The `ArticlePipeline` coordinates agents in a strict sequence:
```
SERP → Outline → Write → Link → Validate
```
Each stage enriches the `JobState`, making the process traceable and resumable.

---

## Troubleshooting

### "Address already in use" error
Another server is using port 8000. Kill it:
```bash
kill -9 $(lsof -t -i:8000)
```

### "Incorrect API key" error
Check your `.env` file:
- Ensure there are no extra spaces
- Each key should be on its own line
- Restart the server after changes

### "Module not found" error
Ensure you activated the virtual environment:
```bash
source venv/bin/activate
```

---

## Documentation

For detailed documentation, see the `/docs` folder:
- [Context Engineering](docs/context.md) - Agent roles and reasoning
- [Product Requirements](docs/prd.md) - Functional specifications
- [Architecture](docs/architecture.md) - System design

---

## License

MIT
