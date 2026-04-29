from transformers import pipeline


def main():
    pipe = pipeline("text-generation", model="google/gemma-2b")
    messages = [
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "url": "https://images.unsplash.com/photo-1530281700549-e82e7bf110d6?q=80&w=688&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D",
                },
                {"type": "text", "text": "What animal is on the candy"},
            ],
        }
    ]

    pipe(text=messages)


if __name__ == "__main__":
    main()
