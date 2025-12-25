import json
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY environment variable not set")

model = genai.GenerativeModel("models/gemini-2.5-flash")


def extract_json(text):
    """
    Safely extract JSON from LLM output.
    """
    text = text.strip()

    # Try direct parse
    try:
        return json.loads(text)
    except:
        pass

    # Try extracting JSON array
    start = text.find("[")
    end = text.rfind("]")
    if start != -1 and end != -1:
        return json.loads(text[start:end+1])

    # Try extracting JSON object
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end != -1:
        return json.loads(text[start:end+1])

    raise ValueError("No valid JSON found in response")


def extract_modules(cleaned_pages):
    combined_text = "\n\n".join(
        page["text"][:3000] for page in cleaned_pages
    )

    prompt = f"""
Identify the top-level modules of the product.

STRICT RULES:
- Output ONLY valid JSON
- Output ONLY a JSON array
- No text before or after JSON

CONTENT:
{combined_text}
"""

    response = model.generate_content(prompt)
    return extract_json(response.text)


def extract_submodules(module, cleaned_pages):
    combined_text = "\n\n".join(
        page["text"][:3000] for page in cleaned_pages
    )

    prompt = f"""
For the module "{module}", identify submodules.

STRICT RULES:
- Output ONLY valid JSON
- No explanations
- Follow this format exactly:

{{
  "module": "{module}",
  "description": "string",
  "submodules": {{
    "submodule": "description"
  }}
}}

CONTENT:
{combined_text}
"""

    response = model.generate_content(prompt)
    return extract_json(response.text)


def consolidate_modules(module_lists):
    """
    Normalize and consolidate multiple module lists safely.
    """

    normalization_map = {
        "wordpress overview": "Getting Started",
        "installation and maintenance": "Getting Started",
        "download": "Getting Started",
        "support": "Support & Community",
        "support guides": "Support & Community",
        "forums": "Support & Community",
        "community": "Support & Community",
        "news": "Community",
        "showcase": "Community",
        "hosting": "Hosting & Deployment",
        "technical guides": "Developer Resources"
    }

    final = set()

    # 🔒 Normalize input shape
    if isinstance(module_lists, list) and all(isinstance(x, str) for x in module_lists):
        module_lists = [module_lists]

    for lst in module_lists:
        if not isinstance(lst, list):
            continue
        for m in lst:
            if not isinstance(m, str):
                continue
            key = m.lower().strip()
            final.add(normalization_map.get(key, m))

    return sorted(final)
