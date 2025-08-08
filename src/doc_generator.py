def generate_documentation(original_markdown, analysis_result):
    """
    Generates updated documentation based on the analysis.
    """
    updated_markdown = original_markdown

    missing_methods = analysis_result.get("analysis", {}).get("missing_methods", [])

    if not missing_methods:
        return updated_markdown

    new_content = "\n\n## Auto-Generated Documentation\n\n"
    for method in missing_methods:
        new_content += f"### `{method['name']}`\n\n"
        new_content += f"```java\n{method['signature']}\n```\n\n"
        new_content += "*(This documentation was auto-generated.)*\n\n"

    # Append the new content at the end of the document
    updated_markdown += new_content

    return updated_markdown

def main():
    # Example usage
    from markdown_parser import parse_markdown
    from java_parser import parse_java_file
    from analyzer import analyze_documentation
    import json

    markdown_content = parse_markdown('docs/component.md')
    java_info = parse_java_file('sdk/Component.java')
    analysis_result = analyze_documentation(markdown_content, json.dumps(java_info, indent=2))

    new_doc = generate_documentation(markdown_content, analysis_result)

    print(new_doc)

if __name__ == '__main__':
    main()
