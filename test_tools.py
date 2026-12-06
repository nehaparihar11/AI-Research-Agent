
from tools import web_search


def test_web_search():

    print("Testing Web Search Tool...")

    result = web_search("capital of France")

    # Check result type
    assert isinstance(result, str), "Result should be a string"

    # Check result is not empty
    assert len(result) > 0, "Search result should not be empty"

    # Check expected search information
    assert "SOURCE:" in result, "No source information found"

    print("Test passed!")

    print("\nSearch Results:")
    print(result)


if __name__ == "__main__":
    test_web_search()
