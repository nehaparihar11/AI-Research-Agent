import os
import requests

from urllib.parse import urlparse
from dotenv import load_dotenv
from tavily import TavilyClient
from google.genai import types


# --------------------------------------------------
# 1. ENVIRONMENT SETUP
# --------------------------------------------------

load_dotenv()

tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


# --------------------------------------------------
# 2. TRUSTED SOURCE DOMAINS
# --------------------------------------------------

OFFICIAL_DOMAINS = [
    "who.int",
    "fda.gov",
    "nih.gov",
    "cdc.gov",
    "healthit.gov",
    "gov.in",
    "nic.in",
    "india.gov.in",
    "icmr.gov.in",
    "mohfw.gov.in",
    "gov.uk",
    "europa.eu",
    "nasa.gov",
    "nist.gov",
    "worldbank.org",
    "oecd.org",
    "ed.gov",
    "eric.ed.gov",
]

EDUCATIONAL_ORGANIZATIONS = [
    "unesco.org",
]

RESEARCH_REPOSITORIES = [
    "nsf.gov",
]

ACADEMIC_RESEARCH_DOMAINS = [
    "nature.com",
    "science.org",
    "nejm.org",
    "thelancet.com",
    "bmj.com",
    "cochranelibrary.com",
    "ieee.org",
    "acm.org",
    "pubmed.ncbi.nlm.nih.gov",
    "pmc.ncbi.nlm.nih.gov",
]

OFFICIAL_DOCUMENTATION_DOMAINS = [
    "python.org",
    "pandas.pydata.org",
    "numpy.org",
    "scipy.org",
    "scikit-learn.org",
    "statsmodels.org",
    "matplotlib.org",
    "pytorch.org",
    "tensorflow.org",
    "jupyter.org",
]

EDUCATIONAL_RESOURCE_DOMAINS = [
    "openstax.org",
]


BUSINESS_RESEARCH_DOMAINS = [
    "hbr.org",
    "sloanreview.mit.edu",
    "mckinsey.com",
    "bcg.com",
    "deloitte.com",
]

# --------------------------------------------------
# 3. DOMAIN CHECKING
# --------------------------------------------------

def domain_matches(host, domain):
    return (
        host == domain
        or host.endswith("." + domain)
    )


# --------------------------------------------------
# 4. SOURCE CLASSIFICATION
# --------------------------------------------------


def classify_source(url):

    try:
        host = (urlparse(url).hostname or "").lower()

        if host.startswith("www."):
            host = host[4:]

        if any(
            domain_matches(host, domain)
            for domain in ACADEMIC_RESEARCH_DOMAINS
        ):
            return "Academic or research source"

        if any(
            domain_matches(host, domain)
            for domain in EDUCATIONAL_ORGANIZATIONS
        ):
            return "Official educational organization"

        if any(
            domain_matches(host, domain)
            for domain in RESEARCH_REPOSITORIES
        ):
            return "Official research repository"

        if any(
            domain_matches(host, domain)
            for domain in OFFICIAL_DOMAINS
        ):
            return "Official or government source"

        if any(
            domain_matches(host, domain)
            for domain in OFFICIAL_DOCUMENTATION_DOMAINS
        ):
            return "Official technical documentation"

        if any(
            domain_matches(host, domain)
            for domain in EDUCATIONAL_RESOURCE_DOMAINS
        ):
            return "Educational resource"

        if (
            host.endswith(".edu")
            or host.endswith(".ac.in")
            or host.endswith(".edu.in")
        ):
            return "Academic institution"
        
        
        # Recognized business research publications
        if any(
            domain_matches(host, domain)
            for domain in BUSINESS_RESEARCH_DOMAINS
        ):
            return "Recognized business publication"


        return "Other source - review before citing"

    except Exception:
        return "Other source - review before citing"


# --------------------------------------------------
# 5. URL ACCESSIBILITY CHECK
# --------------------------------------------------


def verify_url(url):

    try:
        response = requests.get(
            url,
            timeout=12,
            allow_redirects=True,
            stream=True,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        status_code = response.status_code
        response.close()

        if 200 <= status_code < 300:
            return f"Verified: HTTP {status_code}"

        return f"Not verified: HTTP {status_code}"

    except requests.RequestException:
        return "Unverified: Connection failed"


# --------------------------------------------------
# 6. FILTER GENERIC SEARCH PAGES
# --------------------------------------------------

def is_generic_results_page(title, url):

    parsed = urlparse(url)

    host = (parsed.hostname or "").lower()
    path = parsed.path.lower()
    title_lower = title.lower()

    generic_title_words = [
        "search results",
        "search result",
        "search page",
    ]

    if any(
        word in title_lower
        for word in generic_title_words
    ):
        return True

    if path.rstrip("/") in [
        "/search",
        "/results",
    ]:
        return True

    # Reject PubMed search pages without an article ID.
    if (
        host == "pubmed.ncbi.nlm.nih.gov"
        and path.strip("/") == ""
        and "term=" in parsed.query.lower()
    ):
        return True

    return False


# --------------------------------------------------
# 7. WEB SEARCH TOOL
# --------------------------------------------------

def web_search(query):

    try:
        response = tavily.search(
            query=query,
            search_depth="advanced",
            max_results=5
        )

        results = response.get("results", [])

        formatted_results = []
        seen_urls = set()

        for result in results:

            title = result.get("title", "").strip()
            url = result.get("url", "").strip()

            content = (
                result.get("content")
                or result.get("raw_content")
                or ""
            ).strip()

            if not title or not url:
                continue

            if is_generic_results_page(title, url):
                continue

            if url in seen_urls:
                continue

            seen_urls.add(url)

            url_status = verify_url(url)
            source_type = classify_source(url)

            formatted_results.append(
                "SOURCE:\n"
                f"Title: {title}\n"
                f"URL: {url}\n"
                f"URL Status: {url_status}\n"
                f"Source Type: {source_type}\n"
                f"Information: {content[:1200]}"
            )

        if not formatted_results:
            return "No useful search results were found."

        return "\n\n".join(formatted_results)

    except Exception as error:
        return f"Web search failed: {error}"


# --------------------------------------------------
# 8. GEMINI TOOL DECLARATION
# --------------------------------------------------

tools = [
    types.Tool(
        function_declarations=[
            types.FunctionDeclaration(
                name="web_search",
                description=(
                    "Search the web for reliable information "
                    "and return source titles, URLs, accessibility "
                    "status, source types, and information."
                ),
                parameters=types.Schema(
                    type=types.Type.OBJECT,
                    properties={
                        "query": types.Schema(
                            type=types.Type.STRING,
                            description="The research search query."
                        )
                    },
                    required=["query"]
                )
            )
        ]
    )
]


# --------------------------------------------------
# 9. TOOL FUNCTION MAPPING
# --------------------------------------------------

tool_functions = {
    "web_search": web_search
}