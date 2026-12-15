import os

STATUS = (
    "Quick fix done in 4 minutes! Three days later I've replaced the database, "
    "renamed 312 users Greg_1 through Greg_312, and login has never been "
    "faster for Greg. 🎉"
)

assert 1 <= len(STATUS) <= 280


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(STATUS + "\n")


if __name__ == "__main__":
    main()
