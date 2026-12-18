import os

LINE = "Auto-reply: Rani returns Monday. I surrendered my sunny windowsill, slept on her keyboard 214 times, and now approve all meetings from her warm chair — the cat."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
