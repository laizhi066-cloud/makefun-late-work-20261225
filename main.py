# Late-to-work excuse: traffic was never the problem.
# The driveway sit-down was. Own the email, own the delay.
import os

LINE = "Traffic was fine. I sat in my driveway for 22 minutes because leaving meant admitting yesterday's 6 p.m. email was mine."
LIMIT = 140

def main() -> None:
    if LINE != LINE.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"entry length {len(LINE)} outside 1..{LIMIT}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
