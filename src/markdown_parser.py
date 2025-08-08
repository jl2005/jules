import mistune

def parse_markdown(filepath):
    """
    Parses a Markdown file and returns a structured representation.
    For now, it returns the raw text.
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    return content

def main():
    # Example usage
    markdown_content = parse_markdown('docs/component.md')
    print(markdown_content)

if __name__ == '__main__':
    main()
