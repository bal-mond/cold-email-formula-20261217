import os

# Reusable cold-email subject-line formula with a filled example.
ENTRY = "Formula: [Result] in [time] for [company], without [pain]? Example: 12 extra demos in 30 days for Acme, without hiring another SDR?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
