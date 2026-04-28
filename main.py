from transformers import pipeline


def main():
    pipe = pipeline("text-generation", model="google/gemma-2b")


if __name__ == "__main__":
    main()
