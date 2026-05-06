import re


def clean_code_output(text: str) -> str:
    match = re.search(r"```[\w]*\s*(.*?)\s*```", text, re.DOTALL)
    if match:
        return match.group(1).strip()
    return text.strip()
