import ollama
import re
import time

Bhasha = {
    "python": "py",
    "javascript": "js",
    "typescript": "ts",
    "java": "java",
    "c": "c",
    "cpp": "cpp",
    "html": "html",
    "css": "css",
    "go": "go",
    "ruby": "rb",
    "php": "php",
    "bash": "sh",
}

def detect_language(prompt):
    """Try to detect the programming language from the prompt."""
    for lang in Bhasha.keys():
        if re.search(rf"\b{lang}\b", prompt, re.IGNORECASE):
            return lang.lower()
    return "txt" 

def get_extension(language):
    return Bhasha.get(language, "txt")

def call_local_model(prompt, model_name="yi-coder:latest", max_tokens=1000, temperature=0.7):
    try:
        response = ollama.chat(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
            options={
                "temperature": temperature,
                "num_predict": max_tokens
            }
        )
        return response["message"]["content"].strip()
    except Exception as e:
        print(f"Local Model Error: {e}")
        return ""

def generate_filename(language):
    timestamp = int(time.time())
    extension = get_extension(language)
    return f"generated_{language}_{timestamp}.{extension}"

def main():
    prompt = input("Enter your prompt: ").strip()
    if not prompt:
        print("Prompt cannot be empty!")
        return
    language = detect_language(prompt)
    filename = generate_filename(language)
    code = call_local_model(prompt)
    if not code:
        print("No code generated.")
        return
    with open(filename, "w") as f:
        f.write(code)

    print(f"Code generated and saved to '{filename}'")

if __name__ == "__main__":
    main()
