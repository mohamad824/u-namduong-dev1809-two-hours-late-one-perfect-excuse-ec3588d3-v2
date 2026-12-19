"""The Unionized Alarm: two hours late, fully negotiated."""
import os

TEXT = (
    "Sorry boss, my alarm clock unionized, demanded weekends, "
    "and my cat signed the agreement with her paw while I slept."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT.strip() + "\n")


if __name__ == "__main__":
    main()
