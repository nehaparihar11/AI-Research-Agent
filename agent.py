import os
import re

from urllib.parse import (
    urlparse,
    urlunparse,
    parse_qsl,
    urlencode
)

from dotenv import load_dotenv
from google import genai
from google.genai import types


# --------------------------------------------------
# 1. ENVIRONMENT SETUP
# --------------------------------------------------

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.5-flash-lite"


# --------------------------------------------------
# 2. SYSTEM PROMPT
# --------------------------------------------------

SYSTEM_PROMPT = """
You are an AI Research Assistant.

Your task is to research topics using the web_search tool
and prepare accurate, structured research reports.

RESEARCH RULES:

1. Use web_search to collect relevant information.
2. Prefer official government websites, educational
   organizations, universities, and academic research.
3. Use multiple searches when additional information is needed.
4. Do not invent facts, statistics, or references.
5. Use only information supported by the search results.
6. Cite sources using the exact Source ID provided.
7. Never invent or change a Source ID.
8. Never cite a source marked "Not citable".
9. Prefer direct research articles over search-result pages.
10. Do not treat third-party copies or mirrors as official sources.
11. Do not treat URL accessibility as proof that information
    is accurate or trustworthy.
12. If evidence is insufficient, clearly mention the limitation.

REPORT FORMAT:

# Research Title

## 1. Introduction

## 2. Main Findings

Use meaningful headings and bullet points.

## 3. Conclusion

Use simple, clear, professional language.

CITATION FORMAT:

Use citations like [1], [2], or [1, 3].

Only use Source IDs explicitly provided in the search results.

Do not create a Sources section.
Python will automatically add the final Sources section.

Do not make up citation numbers.
"""


# --------------------------------------------------
# 3. URL NORMALIZATION
# --------------------------------------------------

def normalize_url(url):
    """
    Normalize URLs to identify duplicate sources.
    """

    try:
        parsed = urlparse(url.strip())

        hostname = (parsed.hostname or "").lower()

        if hostname.startswith("www."):
            hostname = hostname[4:]

        path = parsed.path.rstrip("/")

        query_params = [
            (key, value)
            for key, value in parse_qsl(parsed.query)
            if not key.lower().startswith("utm_")
            and key.lower() not in ("fbclid", "gclid")
        ]

        query = urlencode(query_params)

        normalized = urlunparse((
            "https",
            hostname,
            path,
            "",
            query,
            ""
        ))

        return normalized.lower()

    except Exception:
        return url.strip().lower()


# --------------------------------------------------
# 4. EXTRACT SOURCE INFORMATION
# --------------------------------------------------

def extract_source_blocks(result):
    """
    Extract individual SOURCE blocks from Tavily output.
    """

    blocks = re.split(
        r"(?=SOURCE:\s*)",
        result
    )

    sources = []

    for block in blocks:

        if not block.strip().startswith("SOURCE:"):
            continue

        title_match = re.search(
            r"Title:\s*(.+)",
            block
        )

        url_match = re.search(
            r"URL:\s*(https?://\S+)",
            block
        )

        status_match = re.search(
            r"URL Status:\s*(.+)",
            block
        )

        type_match = re.search(
            r"Source Type:\s*(.+)",
            block
        )

        if not title_match or not url_match:
            continue

        title = title_match.group(1).strip()

        url = (
            url_match.group(1)
            .strip()
            .rstrip(".,)")
        )

        status = (
            status_match.group(1).strip()
            if status_match else ""
        )

        source_type = (
            type_match.group(1).strip()
            if type_match else ""
        )

        sources.append({
            "title": title,
            "url": url,
            "status": status,
            "source_type": source_type,
            "verified": status.startswith("Verified: HTTP "),
            "block": block.strip()
        })

    return sources


# --------------------------------------------------
# 5. SOURCE DEDUPLICATION AND NUMBERING
# --------------------------------------------------

def process_search_results(result, source_records):
    """
    Give source IDs only to verified sources from
    recognized official, educational, or academic domains.
    """

    sources = extract_source_blocks(result)

    source_map = {
        source["normalized_url"]: source["id"]
        for source in source_records
    }

    trusted_source_types = {
    "Official or government source",
    "Official educational organization",
    "Official research repository",
    "Official technical documentation",
    "Academic or research source",
    "Academic institution",
    "Educational resource"
    "Recognized business publication",
}

    processed_blocks = []

    for source in sources:

        normalized = normalize_url(source["url"])

        is_trusted = (
            source["source_type"] in trusted_source_types
        )

        if not source["verified"] or not is_trusted:

            processed_blocks.append(
                source["block"]
                + "\nSource ID: Not citable"
            )

            continue

        if normalized not in source_map:

            source_id = len(source_records) + 1

            source_record = {
                "id": source_id,
                "title": source["title"],
                "url": source["url"],
                "normalized_url": normalized,
                "source_type": source["source_type"]
            }

            source_records.append(source_record)

            source_map[normalized] = source_id

        source_id = source_map[normalized]

        processed_blocks.append(
            source["block"]
            + f"\nSource ID: [{source_id}]"
        )

    return "\n\n".join(processed_blocks)


# --------------------------------------------------
# 6. BUILD FINAL SOURCES SECTION
# --------------------------------------------------


def build_sources_section(source_records):

    if not source_records:
        return (
            "\n\n## 4. Sources\n\n"
            "No verified and recognized sources were found. "
            "Try another research query."
        )

    section = "\n\n## 4. Sources\n\n"

    for source in source_records:

        section += (
            f'{source["id"]}. '
            f'**[{source["title"]}]({source["url"]})**\n\n'
            f'   Source type: {source["source_type"]}\n\n'
        )

    return section.rstrip()


# --------------------------------------------------
# 7. VALIDATE CITATION NUMBERS
# --------------------------------------------------

def validate_citations(answer, source_records):
    """
    Remove citations that refer to nonexistent source IDs.
    """

    valid_ids = {
        str(source["id"])
        for source in source_records
    }

    answer = re.sub(
        r"\[Not citable\]",
        "",
        answer,
        flags=re.IGNORECASE
    )

    def replace_citation(match):

        numbers = re.findall(
            r"\d+",
            match.group(1)
        )

        valid_numbers = [
            number
            for number in numbers
            if number in valid_ids
        ]

        if not valid_numbers:
            return ""

        return "[" + ", ".join(valid_numbers) + "]"

    answer = re.sub(
        r"\[((?:\s*\d+\s*,?)+)\]",
        replace_citation,
        answer
    )

    return answer


# --------------------------------------------------
# 8. REMOVE MODEL-GENERATED SOURCES SECTION
# --------------------------------------------------

def remove_model_sources_section(answer):

    answer = re.sub(
        r"\n#+\s*(?:\d+\.\s*)?Sources\b.*$",
        "",
        answer,
        flags=re.IGNORECASE | re.DOTALL
    )

    return answer.strip()


# --------------------------------------------------
# 9. MAIN AGENT LOOP
# --------------------------------------------------

def run_agent(
    user_message,
    tools,
    tool_functions,
    max_steps=6,
    verbose=False
):

    conversation = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=user_message)
            ]
        )
    ]

    source_records = []

    for step in range(max_steps):

        if verbose:
            print(f"\n--- Step {step + 1} ---\n")

        try:

            response = client.models.generate_content(
                model=MODEL,
                contents=conversation,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    tools=tools,
                    temperature=0.2
                )
            )

            if verbose:
                print("[DEBUG] Gemini Response:")

                print(response)
            if not response.candidates:
                return "Error: Gemini did not return a response."

            model_content = response.candidates[0].content

            conversation.append(model_content)

            function_calls = []

            for part in model_content.parts:

                if part.function_call:
                    function_calls.append(part.function_call)

            # No more tool calls: return the final answer.
            if not function_calls:

                answer = response.text or ""

                answer = remove_model_sources_section(answer)

                answer = validate_citations(
                    answer,
                    source_records
                )

                answer += build_sources_section(
                    source_records
                )

                return answer

            # --------------------------------------------------
            # EXECUTE TOOL CALLS
            # --------------------------------------------------

            for function_call in function_calls:

                function_name = function_call.name

                arguments = dict(
                    function_call.args or {}
                )

                if verbose:
                    print(
                        f"\nCalling tool: {function_name}"
                        f"({arguments})"
                    )

                if function_name not in tool_functions:

                    tool_result = (
                        f"Error: Tool '{function_name}' not found."
                    )

                else:

                    try:

                        tool_result = tool_functions[
                            function_name
                        ](**arguments)

                        if not isinstance(tool_result, str):
                            tool_result = str(tool_result)

                    except Exception as error:

                        tool_result = (
                            f"Tool execution failed: {error}"
                        )

                if verbose:
                    print("\n[DEBUG] Tavily Raw Results:")
                    print(tool_result)

                if function_name == "web_search":

                    processed_result = process_search_results(
                        tool_result,
                        source_records
                    )

                    if verbose:
                        print(
                            "\n[DEBUG] Verified and trusted sources:",
                            len(source_records)
                        )

                else:
                    processed_result = tool_result

                conversation.append(
                    types.Content(
                        role="user",
                        parts=[
                            types.Part.from_function_response(
                                name=function_name,
                                response={
                                    "result": processed_result
                                }
                            )
                        ]
                    )
                )

        except Exception as error:

            return f"Agent Error: {error}"

    return (
        "The agent reached its maximum research steps. "
        "Please try a more specific research question."
    )