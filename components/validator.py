def build_report(input_code, output_code, direction, converted_items, warnings):
    unique_items = list(dict.fromkeys(converted_items))

    return {
        "direction": "C# to Python" if direction == "csharp_to_python" else "Python to C#",
        "input_lines": len([line for line in input_code.splitlines() if line.strip()]),
        "output_lines": len([line for line in output_code.splitlines() if line.strip()]),
        "converted_items": unique_items if unique_items else ["No recognized constructs were converted."],
        "warnings": warnings if warnings else ["No critical warnings. Basic translation completed successfully."]
    }
