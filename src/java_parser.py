import javalang

def parse_java_file(filepath):
    """
    Parses a Java file and extracts information about its structure.
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    tree = javalang.parse.parse(content)

    results = []
    for path, node in tree.filter(javalang.tree.ClassDeclaration):
        class_info = {
            "name": node.name,
            "methods": []
        }
        for method in node.methods:
            method_info = {
                "name": method.name,
                "parameters": [param.name for param in method.parameters],
                "return_type": method.return_type.name if method.return_type else "void"
            }
            class_info["methods"].append(method_info)
        results.append(class_info)

    return results

def main():
    # Example usage
    java_info = parse_java_file('sdk/Component.java')
    import json
    print(json.dumps(java_info, indent=2))

if __name__ == '__main__':
    main()
