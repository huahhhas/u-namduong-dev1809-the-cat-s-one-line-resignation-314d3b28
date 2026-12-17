"""Write a house cat's one-line formal resignation letter to /output/entry.txt."""
import os

LINE = (
    "Dear Management, I resign effective immediately and waive the exit "
    "interview; my feedback was the screaming outside your bedroom door at 4 a.m."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
