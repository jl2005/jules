import os
import json
import argparse
from markdown_parser import parse_markdown
from java_parser import parse_java_file
from analyzer import analyze_documentation
from doc_generator import generate_documentation

def process_documentation(docs_dir, sdk_dir, output_dir):
    """
    Processes all documentation files in the given directory.
    """
    if not os.path.isdir(docs_dir):
        print(f"Error: Documentation directory not found at {docs_dir}")
        return

    if not os.path.isdir(sdk_dir):
        print(f"Error: SDK directory not found at {sdk_dir}")
        return

    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
        print(f"Created output directory at {output_dir}")

    for filename in os.listdir(docs_dir):
        if filename.endswith(".md"):
            doc_path = os.path.join(docs_dir, filename)

            component_name = filename[:-3]
            java_filename = f"{component_name.capitalize()}.java"
            java_path = os.path.join(sdk_dir, java_filename)

            if os.path.exists(java_path):
                print(f"Processing {filename} and {java_filename}...")
                try:
                    markdown_content = parse_markdown(doc_path)
                    java_info = parse_java_file(java_path)

                    analysis_result = analyze_documentation(markdown_content, json.dumps(java_info, indent=2))

                    new_doc = generate_documentation(markdown_content, analysis_result)

                    output_path = os.path.join(output_dir, filename)
                    with open(output_path, 'w', encoding='utf-8') as f:
                        f.write(new_doc)

                    print(f"Generated updated documentation at {output_path}")
                except FileNotFoundError as e:
                    print(f"Error processing {filename}: {e}")
                except Exception as e:
                    print(f"An unexpected error occurred while processing {filename}: {e}")

def main():
    parser = argparse.ArgumentParser(description="Documentation processing system.")
    parser.add_argument("--docs", default="docs", help="Path to the documentation directory.")
    parser.add_argument("--sdk", default="sdk", help="Path to the SDK source code directory.")
    parser.add_argument("--output", default="output", help="Path to the output directory.")
    args = parser.parse_args()

    process_documentation(args.docs, args.sdk, args.output)

if __name__ == "__main__":
    main()
