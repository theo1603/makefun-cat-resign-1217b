import os

TEXT = (
    "I hereby resign: I was hired for sunbeams and tuna, not unpaid dawn "
    "screaming, bathroom supervision, and pretending your lap is compensation."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
