import json
    
def validate_jsonl_syntax(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            try:
                json.loads(line)
            except json.JSONDecodeError as e:
                print(f"Error on line {line_num}: {e}")

    print(f"Syntax validation completed for {filepath}.")

validate_jsonl_syntax('constitution_qa.jsonl')