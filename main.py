import os


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(SCRIPT_DIR, "sentence.txt")


def main():
    with open(SOURCE_PATH, "r", encoding="utf-8", newline="") as source_file:
        sentence = source_file.read().rstrip("\r\n")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        output_dir = os.path.abspath(output_dir)
    else:
        output_dir = os.path.join(SCRIPT_DIR, "output")
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as output_file:
        output_file.write(sentence)


if __name__ == "__main__":
    main()
