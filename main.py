# Cat's Out-of-Office: writes the entry line to /output/entry.txt.
import os
LINE = 'Out of office: my human is on vacation, I am not. The food bowl is now a group project, and I accept bribes in tuna.'
def main():
    out = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)
if __name__ == "__main__":
    main()
