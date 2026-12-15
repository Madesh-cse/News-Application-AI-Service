# Daily Chronicle — AI Service

An independent FastAPI-based AI service that powers intelligent news processing, multilingual support, topic matching, and research assistance for the Daily Chronicle application.

## 1. Problems Solved

| Problem | Solution |
|---|---|
| Complex news articles are difficult to understand | AI-powered explanations at beginner, intermediate, and expert levels. |
| Articles require consistent categorization | Automatic news classification into predefined categories. |
| Important information is difficult to identify | Entity extraction for people, organizations, locations, dates, and financial figures. |
| Readers need to understand the sentiment of reported events | AI-powered sentiment analysis with reasoning and supporting evidence. |
| News should be accessible in multiple languages | English and Tamil translation and explanation. |
| Readers want news related to their interests | AI-powered article and topic matching. |
| Readers need research-based answers | Research Assistant combining internal news articles and external web sources with citations. |

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | REST API development |
| Uvicorn | ASGI application server |
| Pydantic | Request validation and structured responses |
| OpenAI API | LLM-powered processing and generation |
| LangChain | LLM integration |
| LangGraph | Research workflow orchestration |
| Tavily | External web search and content extraction |
| Pydantic Settings | Environment and application configuration |

## 3. Architecture

The service follows a layered architecture that separates API routes, business logic, AI providers, prompts, schemas, and research workflows.

```text
                  News Application Backend
                            |
                            | HTTP Request
                            v
                      FastAPI Router
                            |
                            v
                    Request Validation
                       (Pydantic)
                            |
                            v
                       AI Services
                            |
               +------------+------------+
               |                         |
               v                         v
        OpenAI Provider            Research Workflow
                                        (LangGraph)
                                            |
                                  +---------+---------+
                                  |                   |
                                  v                   v
                           Internal Sources      Web Research
                           (Backend Articles)       (Tavily)
                                  |                   |
                                  +---------+---------+
                                            |
                                            v
                                    Evidence Evaluation
                                            |
                                            v
                                      Answer Generation
                                            |
                                            v
                                     Citation Verification
                                            |
                                            v
                                     Structured Response
                                            |
                                            v
                                       FastAPI Response
                                            |
                                            v
                                    Backend Application
```

### Architecture Layers

| Layer | Responsibility |
|---|---|
| `api/routes/` | Exposes HTTP endpoints and handles incoming requests. |
| `services/` | Coordinates AI features and provider calls. |
| `prompts/` | Contains task-specific prompts and instructions. |
| `providers/` | Integrates OpenAI and Tavily providers. |
| `graphs/` | Contains LangGraph state, nodes, and research workflows. |
| `schemas/` | Defines request, response, and structured output models. |
| `core/` | Manages configuration, shared LLM clients, and exceptions. |

## 4. Core Features and Request Flows

### 4.1 News Explanation

**Endpoint:** `POST /api/v1/ai/explain`

**Problem:**

News articles can contain complex terminology and information that may be difficult for readers with different levels of knowledge.

**Request Flow:**

1. Receive article title, description, content, and explanation level.
2. Validate the request using Pydantic.
3. Build a prompt based on the selected audience level.
4. Send the request to the OpenAI provider.
5. Generate structured explanation output.
6. Return the explanation and summaries.

**Supported Levels:**

- `beginner`
- `intermediate`
- `expert`

**Response Includes:**

- Headline
- Article explanation
- Short summary
- Medium summary
- Detailed summary
- Key takeaways
- Important terms
- Limitations

### 4.2 Entity Extraction

**Endpoint:** `POST /api/v1/ai/entities`

**Problem:**

Important people, organizations, companies, locations, and other entities can be difficult to identify quickly in lengthy news articles.

**Request Flow:**

1. Receive and validate article information.
2. Build the entity extraction prompt.
3. Send the article to the OpenAI provider.
4. Generate structured entity information.
5. Return entities with context and supporting evidence.

**Supported Entity Types:**

- PERSON
- ORGANIZATION
- COMPANY
- COUNTRY
- LOCATION
- DATE
- MONEY
- PERCENTAGE

### 4.3 News Classification

**Endpoint:** `POST /api/v1/ai/classify`

**Problem:**

News articles need consistent categorization to support article discovery, filtering, and organization.

**Request Flow:**

1. Receive article information.
2. Validate the request.
3. Build the classification prompt using the application's category taxonomy.
4. Generate structured classification output.
5. Return primary and secondary categories with supporting information.

**Supported Categories:**

- Politics
- Technology
- Business
- Sports
- Entertainment
- Science
- Health
- World
- India

**Response Includes:**

- Primary category
- Secondary categories
- Confidence
- Reasoning
- Supporting evidence

### 4.4 Sentiment Analysis

**Endpoint:** `POST /api/v1/ai/sentiment`

**Problem:**

Readers and downstream news features may need to understand the sentiment associated with a reported event.

**Request Flow:**

1. Receive and validate article information.
2. Build the sentiment analysis prompt.
3. Send the article to the OpenAI provider.
4. Generate structured sentiment output.
5. Return the sentiment label and supporting information.

**Supported Labels:**

- `POSITIVE`
- `NEGATIVE`
- `NEUTRAL`
- `MIXED`
- `UNCERTAIN`

**Response Includes:**

- Sentiment label
- Confidence
- Reasoning
- Key factors
- Supporting evidence

### 4.5 Multilingual News — English and Tamil

**Endpoint:** `POST /api/v1/ai/multilingual`

**Problem:**

Readers may prefer to read and understand news in their preferred language.

**Request Flow:**

1. Receive article information and source/target language.
2. Validate article and language values.
3. Build the translation and explanation prompt.
4. Generate structured multilingual output.
5. Return translated article content and summaries.

**Supported Languages:**

- `en` — English
- `ta` — Tamil

**Response Includes:**

- Translated title
- Translated description
- Translated content
- Explanation
- Short summary
- Medium summary
- Detailed summary
- Key takeaways

The translation prompt is designed to preserve names, dates, numbers, and the original meaning.

### 4.6 AI Topic Matching

**Endpoint:** `POST /api/v1/ai/topic-match`

**Problem:**

Readers may follow specific topics and need relevant articles identified automatically.

**Request Flow:**

1. The backend sends article information and candidate topics.
2. The service validates the article and topic structures.
3. The OpenAI provider evaluates the relationship between the article and supplied topics.
4. Returned topic IDs are validated against the supplied candidates.
5. The service returns matched topics and relevance information.

**Response Includes:**

- Matched topics
- Relevance score (0–100)
- Matching reason

**Integration Note:**

The backend supplies candidate topics. This AI service does not independently retrieve or persist user topics.

### 4.7 AI Research Assistant

**Endpoint:** `POST /api/v1/research/answer`

**Problem:**

Readers need research-style answers based on relevant internal news articles and external web sources rather than relying on a single source.

**Technology Used:**

- LangGraph
- LangChain OpenAI
- OpenAI API
- Tavily Search
- Tavily Extract

**Research Options:**

| Option | Description |
|---|---|
| `include_internal` | Includes internal articles supplied by the backend. |
| `include_web` | Enables external web research through Tavily. |
| `max_internal_sources` | Controls the maximum number of internal sources. |
| `max_web_sources` | Controls the maximum number of web sources. |
| `time_range` | Supports `day`, `week`, `month`, `year`, and `any`. |

**Research Workflow:**

```text
             Research Question
                     |
                     v
               Query Analysis
                (OpenAI LLM)
                     |
             +-------+-------+
             |               |
             v               v
      Internal Sources   Web Research
      (Backend Articles)    (Tavily)
             |               |
             |               v
             |          Extract Content
             |          Collect Images
             |               |
             +-------+-------+
                     |
                     v
                Merge Sources
                     |
                     v
              Evaluate Evidence
                     |
                     v
           Is Evidence Sufficient?
                 /       \
               No         Yes
               |           |
               v           |
          Refine Search    |
          and Retry Web    |
          Research Once    |
               |           |
               +-----+-----+
                     |
                     v
              Generate Answer
                  (OpenAI)
                     |
                     v
             Verify Citations
                     |
                     v
              Structured Result
                     |
          +----------+----------+
          |          |          |
          v          v          v
        Answer     Sources   Citations
                     |
                     v
                   Images
                     |
                     v
             Follow-up Questions
```

**Detailed Request Flow:**

1. The backend sends the research question, conversation ID, research options, and optional internal article records.
2. The query-analysis node analyzes the question and creates a focused query with up to three search queries.
3. Internal article inputs are normalized into a common `ResearchSource` structure.
4. If web research is enabled, Tavily searches for relevant websites and extracts webpage content.
5. Duplicate URLs are removed and relevant images are collected.
6. The workflow merges internal and external sources.
7. The evidence-evaluation node checks whether the available information is sufficient.
8. If evidence is insufficient and web research is enabled, the workflow can refine queries and perform one additional web-research attempt.
9. The answer-generation node creates a structured research answer and citation records.
10. The citation-verification node checks citation references.
11. The API returns the final research response.

**Response Includes:**

- Research answer
- Source information
- Images
- Citations
- Follow-up questions
- Research metadata

**Research Metadata:**

- `internal`
- `web`
- `hybrid`

**Important Integration Detail:**

Internal articles are supplied by the backend. The AI service does not directly query the application's MongoDB database.

Research answers are AI-generated and grounded in retrieved sources. They should not be treated as a guarantee that every source or claim is independently authoritative.

## 5. API Reference

All API routes are registered under `/api/v1`.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Service welcome response and version |
| GET | `/api/v1/health` | Health check |
| POST | `/api/v1/ai/explain` | Explain news articles |
| POST | `/api/v1/ai/entities` | Extract article entities |
| POST | `/api/v1/ai/classify` | Classify news articles |
| POST | `/api/v1/ai/sentiment` | Analyze article sentiment |
| POST | `/api/v1/ai/multilingual` | Translate and explain English/Tamil news |
| POST | `/api/v1/ai/topic-match` | Match articles against supplied topics |
| POST | `/api/v1/research/answer` | Execute the AI research workflow |

## 6. Project Structure

```text
ai-service/
│
├── app/
│   │
│   ├── api/
│   │   └── routes/
│   │       ├── ai.py
│   │       ├── health.py
│   │       ├── research.py
│   │       └── topic_match.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── exceptions.py
│   │   └── llm_client.py
│   │
│   ├── graphs/
│   │   ├── research_graph.py
│   │   ├── research_nodes.py
│   │   └── research_state.py
│   │
│   ├── prompts/
│   │
│   ├── providers/
│   │   ├── base.py
│   │   ├── openai_provider.py
│   │   └── tavily_provider.py
│   │
│   ├── schemas/
│   │
│   ├── services/
│   │
│   └── main.py
│
├── .env.example
├── requirements.txt
├── test_providers.py
└── test_research_schemas.py
```

## 7. Local Setup and Installation

### Prerequisites

- Python 3.11 or later
- OpenAI API key
- Tavily API key (required for web research)

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
cd ai-service
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

```env
APP_NAME="Daily Chronicle AI Service"
APP_VERSION=1.0.0
ENVIRONMENT=development

OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=your_supported_openai_model

TAVILY_API_KEY=your_tavily_api_key
```

**Security Notes:**

- Never commit your actual `.env` file.
- Keep API keys private.
- Use environment variables for production configuration.

### Step 6: Start the AI Service

```bash
uvicorn app.main:app --reload
```

The service will run locally at:

`http://127.0.0.1:8000`

### API Documentation

Once the service is running:

| Resource | URL |
|---|---|
| Base URL | `http://127.0.0.1:8000` |
| Health Check | `http://127.0.0.1:8000/api/v1/health` |
| Swagger UI | `http://127.0.0.1:8000/docs` |
| OpenAPI Schema | `http://127.0.0.1:8000/openapi.json` |

## 8. Error Handling

The service uses structured validation and provider-level exception handling.

- Pydantic validates incoming requests and structured AI outputs.
- Provider errors are handled by API routes.
- Authentication and provider failures are translated into HTTP responses.
- Research workflow and provider failures are returned as `502 Bad Gateway`.
- Unexpected failures are handled as `500 Internal Server Error`.

For research failures, check the service logs to identify whether the issue originated from the LLM provider, web search, workflow execution, or citation verification.

## 9. Testing

The repository includes the following test files:

- `test_providers.py`
- `test_research_schemas.py`

Run the tests using:

```bash
pytest
```

## 10. Backend Integration

The AI service operates independently from the main application backend.

### Backend Responsibilities

- User authentication and authorization
- Article management
- MongoDB database operations
- User topic management
- Supplying internal articles to the research service
- Exposing AI results to the frontend

### AI Service Responsibilities

- News explanation
- Entity extraction
- News classification
- Sentiment analysis
- English and Tamil multilingual processing
- AI topic matching
- Internal and external research orchestration
- Structured AI responses
- Research citation verification

### Integration Flow

```text
             Next.js Frontend
                    |
                    v
          Node.js / Express Backend
                    |
             +------+------+
             |             |
             v             v
          MongoDB      FastAPI AI Service
                            |
                     +------+------+
                     |             |
                     v             v
                 OpenAI API    Tavily API
                     |             |
                     +------+------+
                            |
                            v
                    Structured AI Results
                            |
                            v
                    Express Backend
                            |
                            v
                         Frontend
```

The backend communicates with the AI service through HTTP APIs and manages application data separately from AI processing.

---

**Daily Chronicle AI Service**

*AI-powered news understanding, multilingual processing, topic matching, and research assistance.*
