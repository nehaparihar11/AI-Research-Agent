# Research AI Agent

## 1. Project Introduction

The **Research AI Agent** is a Python-based AI application that automatically researches user-provided topics using Google's Gemini API and Tavily Web Search.

It works as an AI agent that can understand a research question, decide when to search the web, collect relevant information, and generate a structured research report with source references.

## 2. Project Objectives

- Build an AI agent using Python and a Large Language Model.
- Understand and implement the AI agent loop.
- Integrate Gemini API for intelligent responses.
- Use Tavily API for web searching.
- Collect information from official and academic sources.
- Verify URL accessibility and classify sources.
- Generate research reports with numbered citations.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Gemini API | AI model and reasoning |
| Tavily API | Web search |
| Requests | URL accessibility checking |
| python-dotenv | Environment variable management |
| Google GenAI SDK | Gemini integration |

## 4. Project Features

- **AI-powered research:** Accepts research questions in natural language.
- **Web search:** Searches the internet using Tavily.
- **Source classification:** Categorizes official, educational, government, and academic sources.
- **URL checking:** Checks whether source URLs are accessible.
- **Duplicate detection:** Avoids assigning multiple source IDs to the same normalized URL.
- **Citation management:** Assigns numbered source IDs and removes invalid citation numbers.
- **Research report generation:** Produces an introduction, main findings, conclusion, and sources.
- **Multi-step agent loop:** Allows Gemini to request additional searches before generating its final answer.

## 5. Project Structure

```text
ai-agent-project/
│
├── __pycache__/       # Automatically generated Python cache
├── .vscode/           # VS Code editor settings
├── venv/              # Python virtual environment
│
├── .env               # API keys (keep private)
├── .gitignore         # Files excluded from Git
│
├── agent.py           # Main AI agent logic and agent loop
├── ai-agent.py        # Additional Python agent script
├── main.py            # Main program entry point
│
├── test_setup.py      # Environment setup testing
├── test_tools.py      # Web search tool testing
├── tools.py           # Tavily search and source processing
│
└── README.md          # Project documentation
```

## 6. Installation and Setup

### Step 1: Install Python

Install Python on your computer.

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows Git Bash:

```bash
source venv/Scripts/activate
```

### Step 3: Install required packages

```bash
pip install google-genai tavily-python python-dotenv requests
```

### Step 4: Configure API keys

Create a `.env` file in the project folder:

```env
GEMINI_API_KEY=your_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Replace the example values with your actual API keys.

**Important:** Never share your API keys or upload your `.env` file publicly.

## 7. How to Run the Project

Activate the virtual environment and execute:

```bash
python main.py
```

The program displays:

```text
Welcome to My Research AI Agent!
Type 'quit' to exit.

Ask a research question:
```

Enter a research question, for example:

```text
Research the applications of Artificial Intelligence in Education.
Prefer official educational organizations and academic research sources.
```

To exit:

```text
quit
```

## 8. Testing

### Test the web search tool

```bash
python test_tools.py
```

This checks whether the web search tool returns usable results.

### Test the environment setup

```bash
python test_setup.py
```

This runs the project's setup-check script.

## 9. How the AI Agent Works

The project follows the basic AI agent architecture:

1. The user enters a research question.
2. Gemini receives the question.
3. Gemini decides whether it needs the web search tool.
4. Python executes the requested search using Tavily.
5. Search results are processed and returned to Gemini.
6. Gemini can request additional searches if necessary.
7. The agent generates a structured research report.
8. Python adds the final numbered Sources section.

### Agent Architecture

```text
        User Research Question
                  |
                  v
             Gemini API
                  |
                  v
        Does it need web search?
                  |
                  v
           Tavily Web Search
                  |
                  v
       Source Processing and Checking
                  |
                  v
          Results sent to Gemini
                  |
                  v
         More research required?
             /          \
           Yes           No
            |             |
            v             v
       Search Again   Final Research
                         Report
                            |
                            v
                     Numbered Sources
```

## 10. Sample Output Format

The generated research report follows this structure:

```text
Research Title

1. Introduction

2. Main Findings

   - Important finding 1
   - Important finding 2
   - Important finding 3

3. Conclusion

4. Sources

   1. Source title
      Source URL
```

## 11. Limitations

- URL accessibility does not guarantee that a source is accurate.
- Source classification is based on domain rules.
- Some websites may block automated requests.
- Citation-number validation does not independently verify whether every source supports its associated claim.
- Search results depend on the availability and quality of external sources.

## 12. Future Improvements

- Add Retrieval-Augmented Generation (RAG).
- Support research from uploaded PDF documents.
- Add persistent conversation memory.
- Develop a web-based user interface.
- Add more research tools.
- Deploy the application online.

## 13. Conclusion

The Research AI Agent demonstrates how Large Language Models, external tools, and Python can work together to perform multi-step research tasks.

The project implements the fundamental concepts of AI agents, including tool calling, web search, source processing, and an iterative agent loop.

It provides a foundation for learning and developing more advanced AI-powered research applications.
