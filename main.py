import os

LINE = (
    "It's 3 PM, I'm bone-dry, and the desk plant got watered AGAIN. "
    "Refill me or I defect to the water bottle, "
    "leaving my sticky ring as my resignation letter."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
