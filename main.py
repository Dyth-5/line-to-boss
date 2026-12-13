import os

TEXT = (
    "When you renamed my deck final_v7_REAL at 2 a.m. and presented "
    "slide 9 as your insight, I learned 'teamwork' means your name "
    "gets the bigger font."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
