import os

# One-line entry: a roast of the cloud, timed to the demo.
LINE = "The cloud is just someone else's computer that goes down exactly when your demo starts and bills you for the privilege of watching it."

def main():
    text = LINE.strip()
    if not text or len(text) > 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
