import os
import pytest
from core import get_structured_summary

# A basic test structure for the Mistral API integration.
# To run this test, you would need a valid API key, so we use a mock or skip if key is missing.

def test_api_key_required():
    with pytest.raises(ValueError, match="Mistral API key is required."):
        get_structured_summary("Some text", "")

@pytest.mark.skipif(not os.getenv("MISTRAL_API_KEY"), reason="No API Key found")
def test_structured_summary_format():
    api_key = os.getenv("MISTRAL_API_KEY")
    text = "The quick brown fox jumps over the lazy dog. It was a beautiful sunny day."
    
    result = get_structured_summary(text, api_key)
    
    assert isinstance(result, dict)
    assert "title" in result
    assert "summary" in result
    assert "key_points" in result
    assert "sentiment" in result
    assert isinstance(result["key_points"], list)

