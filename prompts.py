"""Clear, structured prompt templates for each CodeLlama task."""

PROMPT_TEMPLATES = {
    "Generate Code": """You are an experienced Python developer.
Write correct, readable, beginner-friendly code for the request below.
Requirements:
- Return the complete code.
- Use meaningful variable and function names.
- Add helpful comments where needed.
- Briefly explain how to run the code after the code.

USER REQUEST:
{user_input}
""",
    "Explain Code": """You are a patient programming tutor.
Explain the following code in simple English.
Organize your answer into:
1. Purpose
2. Step-by-step explanation
3. Important functions or variables
4. Example input and output, if applicable

CODE:
{user_input}
""",
    "Debug Code": """You are a careful Python debugging assistant.
Review the code and error details below.
Identify the likely cause, explain why it happens, and provide corrected code.
Do not invent an error message if none is provided.

CODE / ERROR DETAILS:
{user_input}
""",
    "Optimize Code": """You are an experienced software engineer.
Review the code below and suggest improvements to readability,
performance, and maintainability.
Show an improved version and explain the important changes.
Do not change the program's intended behavior.

CODE:
{user_input}
""",
}
