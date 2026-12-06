# My Research AI Agent

An AI-powered research assistant built with Python, Google Gemini, and Tavily Search API. It researches user questions using web search and generates structured research reports.

## 1. Project Overview

**My Research AI Agent** is a Python-based application designed to automate web-based research.

The application uses Google's Gemini API to understand research questions, decide when external information is needed, and interact with the Tavily Search API to retrieve relevant information.

It processes search results and generates structured research reports with numbered in-text citations.

## 2. Project Objectives

- Build an AI agent using Python and a Large Language Model (LLM).
- Understand and implement the AI agent loop.
- Integrate Google Gemini for reasoning and tool calling.
- Integrate Tavily for web search.
- Retrieve information from relevant online sources.
- Check URL accessibility.
- Process and classify search results.
- Generate structured research reports.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Gemini API | AI reasoning and response generation |
| Tavily API | Web search |
| Google GenAI SDK | Gemini integration |
| Requests | URL accessibility checking |
| python-dotenv | Environment variable management |

## 4. Key Features

- **AI-powered research:** Accepts natural-language research questions.
- **Intelligent tool calling:** Gemini can decide when to use the web search tool.
- **Web search integration:** Retrieves information using Tavily.
- **Source processing:** Processes search results and source information.
- **Source classification:** Applies domain-based rules to categorize sources.
- **URL accessibility checking:** Attempts to verify whether source URLs are accessible.
- **Duplicate detection:** Helps avoid duplicate source entries.
- **Citation handling:** Supports numbered in-text citations.
- **Multi-step agent loop:** Allows additional searches before generating a final answer.
- **Structured reports:** Generates organized research responses.

## 5. Project Structure

```text
AI-Research-Agent/
│
├── .vscode/
│
├── .gitignore
├── README.md
├── requirements.txt
│
├── main.py
├── agent.py
├── tools.py
├── ai-agent.py
│
├── test_setup.py
└── test_tools.py
```

**File descriptions:**

| File | Description |
|---|---|
| main.py | Main program entry point |
| agent.py | Gemini integration and agent loop |
| tools.py | Tavily search and source processing |
| ai-agent.py | Additional agent script |
| test_setup.py | Tests Gemini setup |
| test_tools.py | Tests web search functionality |
| requirements.txt | Python dependencies |
| .gitignore | Excludes private and unnecessary files |
| README.md | Project documentation |

## 6. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/nehaparihar11/AI-Research-Agent.git
```

Navigate into the project directory:

```bash
cd AI-Research-Agent
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows Git Bash:

```bash
source venv/Scripts/activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API keys

Create a `.env` file in the project root directory.

Add your API keys:

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Obtain API keys from:

- Google AI Studio: https://aistudio.google.com/
- Tavily: https://tavily.com/

**Security:** Never upload your `.env` file or expose your API keys publicly.

## 7. How to Run

After completing the installation and configuration, run:

```bash
python main.py
```

The application displays:

```text
Welcome to My Research AI Agent!
Type 'quit' to exit.

Ask a research question:
```

Example research query:

```text
Research the applications of Artificial Intelligence in Education.
Prefer official educational organizations and academic research sources.
```

To exit the application:

```text
quit
```

## 8. Testing

The project includes two testing scripts.

**Test Gemini API setup:**

```bash
python test_setup.py
```

**Test Tavily web search:**

```bash
python test_tools.py
```

These scripts help check the API setup and web search functionality.

## 9. How the AI Agent Works

The application follows an iterative AI agent architecture.

1. The user enters a research question.
2. Gemini receives and analyzes the question.
3. Gemini decides whether web search is required.
4. The agent calls the Tavily search tool.
5. Search results are processed and checked.
6. Results are returned to Gemini.
7. Gemini can request additional searches.
8. The agent generates the final research report.

### Agent Architecture

```text
       User Research Question
                 |
                 v
             Gemini API
                 |
                 v
        Tool Calling Decision
                 |
                 v
          Tavily Web Search
                 |
                 v
      Source Processing and Checking
                 |
                 v
       Results Returned to Gemini
                 |
                 v
        More Research Required?
             /          \
           Yes           No
            |             |
            v             v
       Search Again   Final Research
                         Report
```

## 10. Sample Research Topics

The agent can be used to research topics such as:

- Applications of Artificial Intelligence in Healthcare.
- Applications of Python in Data Science.
- Artificial Intelligence in Education.
- Emerging technologies in Big Data Analytics.

The quality of the research depends on the search results and the availability of reliable sources.

## 11. Limitations

- URL accessibility does not guarantee source accuracy.
- Source classification depends on domain-based rules.
- Some websites may block automated requests.
- Search results depend on Tavily's available information.
- Citation formatting does not independently guarantee that every claim is supported by its cited source.
- Research quality depends on the information retrieved and Gemini's generated response.

## 12. Future Improvements

- Implement Retrieval-Augmented Generation (RAG).
- Support research using uploaded PDF documents.
- Add persistent conversation history.
- Develop a web-based user interface.
- Integrate additional research tools.
- Deploy the application online.

## 13. Conclusion

My Research AI Agent demonstrates how Large Language Models, external search tools, and Python can work together to automate research tasks.

The project implements important AI agent concepts, including tool calling, web search, source processing, and iterative reasoning.

It provides a practical foundation for learning and developing more advanced AI-powered applications.

---

**Developer:** Neha Parihar

**GitHub Repository:** https://github.com/nehaparihar11/AI-Research-Agent