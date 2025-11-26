# backend/prompts.py
from textwrap import dedent

PARSE_INSTRUCTIONS = dedent("""
Return a JSON object only. Do NOT include any extra explanation or commentary outside the JSON.
The JSON schema:
{
  "summary": "<one-line summary>",
  "issues": [
    {
      "type": "<bug|style|performance|security|readability|architecture>",
      "location": "<file:line or function name or approximate>",
      "description": "<short description>",
      "severity": "<low|medium|high>",
      "suggestion": "<concrete suggestion>"
    }
  ],
  "suggestions": [
    "<general improvement 1>",
    "<general improvement 2>"
  ],
  "score": {
    "readability": 0-10,
    "maintainability": 0-10,
    "performance": 0-10
  }
}
If any field is not applicable, return an empty list/object or null where appropriate.
""").strip()

def make_review_prompt(filename: str, language: str, code: str) -> str:
    prompt = dedent(f"""
    {PARSE_INSTRUCTIONS}

    You are given a single source file. Analyze it for:
      - correctness (bugs, edge cases)
      - security issues
      - performance problems
      - readability and style
      - modularity and architecture suggestions
      - tests or missing tests suggestions

    Provide the JSON object described above.

    File name: {filename}
    Declared language: {language}

    Begin analysis now. The file content follows between triple backticks.

    ```{code}```
    """).strip()
    return prompt
