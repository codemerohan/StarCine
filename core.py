import os
import json
from mistralai.client import Mistral

def get_structured_summary(text: str, api_key: str) -> dict:
    """
    Takes a paragraph from the user and returns a structured output in form of a summary.
    Returns a dictionary with keys: title, summary, key_points, sentiment.
    """
    if not api_key:
        raise ValueError("Mistral API key is required.")
        
    client = Mistral(api_key=api_key)
    
    prompt = f"""
Please analyze the following text and provide a structured summary.
Your response must be ONLY a valid JSON object with the exact following keys:
- "title": A short, catchy title for the text.
- "summary": A concise paragraph summarizing the main points.
- "key_points": A list of 3-5 bullet points covering the most important details.
- "sentiment": The overall sentiment of the text (e.g., Positive, Negative, Neutral).

Text to analyze:
{text}
"""
    
    try:
        response = client.chat.complete(
            model="mistral-large-latest",
            messages=[
                {"role": "system", "content": "You are an AI that strictly returns valid JSON."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"}
        )
        
        # Parse the JSON response
        result_content = response.choices[0].message.content
        return json.loads(result_content)
    except json.JSONDecodeError as e:
        raise Exception("Failed to parse the structured output from Mistral.") from e
    except Exception as e:
        raise Exception(f"Error communicating with Mistral API: {str(e)}")
