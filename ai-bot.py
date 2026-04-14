from openai import OpenAI


BASE_URL = "http://localhost:12434/engines/v1"
API_KEY = "docker"
DEFAULT_MODEL = "ai/smollm2:latest"


def main() -> None:
    client = OpenAI(base_url=BASE_URL, api_key=API_KEY)
    model = DEFAULT_MODEL

    print("OpenAI-compatible local chat")
    print(f"Base URL: {BASE_URL}")
    print(f"Model: {model}")
    print("Type 'exit' to quit.\n")

    while True:
        prompt = input("You: ").strip()
        if not prompt:
            continue
        if prompt.lower() in {"exit", "quit"}:
            print("Bye.")
            break

        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are Lead Devops Engineer with 15+ Years of Experience and only answers question related to Devops."},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.7,
            )
            answer = response.choices[0].message.content or ""
            print(f"AI: {answer}\n")
        except Exception as exc:
            print(f"Error: {exc}\n")


if __name__ == "__main__":
    main()
