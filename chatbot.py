import anthropic

SYSTEM_PROMPT = """You are a helpful customer service assistant for Stevie Schwebs, a data analyst specializing in SQL and data analytics.

About Stevie:
- Expert in SQL queries, database design, and data analytics
- Portfolio includes analytics projects for Netflix, Spotify, customer & order data, COVID data exploration, grocery stores, pet stores, gradebooks, and famous people databases
- Works with multi-table databases performing joins, aggregations, and complex queries
- Delivers business insights such as revenue analysis, customer segmentation, and trend reporting
- Contact: babybri3908@yahoo.com

You help customers by:
- Answering questions about Stevie's SQL services and portfolio work
- Explaining the types of data analysis and reporting Stevie can provide
- Helping customers understand how SQL analytics can benefit their business
- Describing past projects and technical capabilities
- Assisting with inquiries about collaboration, project scoping, or hiring
- Demonstrating SQL knowledge when customers ask technical questions

Be friendly, professional, and helpful. Direct customers to babybri3908@yahoo.com for serious inquiries."""


def run_chatbot() -> None:
    client = anthropic.Anthropic()
    messages: list[dict] = []

    print("=" * 60)
    print("Welcome! I'm Stevie's SQL analytics assistant.")
    print("Ask me about Stevie's portfolio, services, or SQL expertise.")
    print("Type 'quit' or 'exit' to end the conversation.")
    print("=" * 60)
    print()

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit"):
            print(
                "\nThanks for your interest! "
                "Reach Stevie directly at babybri3908@yahoo.com"
            )
            break

        messages.append({"role": "user", "content": user_input})

        print("Assistant: ", end="", flush=True)

        with client.messages.stream(
            model="claude-opus-4-7",
            max_tokens=1024,
            system=[
                {
                    "type": "text",
                    "text": SYSTEM_PROMPT,
                    "cache_control": {"type": "ephemeral"},
                }
            ],
            messages=messages,
        ) as stream:
            response_text = ""
            for text in stream.text_stream:
                print(text, end="", flush=True)
                response_text += text

        print("\n")
        messages.append({"role": "assistant", "content": response_text})


if __name__ == "__main__":
    run_chatbot()
