"""Phone Would Say entry: one line in the phone's voice, max 140 chars."""
import os

ENTRY = "I watched you doomscroll until 3am again, then you set my alarm for 6. I am tired too."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
