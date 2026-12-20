import os

TEXT = "emergency: the thunder is outside again and it knows my name. also I ate the corner of your tax folder. priorities."


def main():
    """Write the dog's urgent text exactly as the entry."""
    os.makedirs(os.environ['MAKEFUN_OUTPUT_DIR'], exist_ok=True)
    output_path = os.path.join(os.environ['MAKEFUN_OUTPUT_DIR'], 'entry.txt')
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
