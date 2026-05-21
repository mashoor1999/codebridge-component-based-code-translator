import re

def _condition_to_csharp(condition):
    condition = condition.strip()
    condition = re.sub(r"\band\b", "&&", condition)
    condition = re.sub(r"\bor\b", "||", condition)
    condition = re.sub(r"\bnot\b", "!", condition)
    condition = condition.replace("True", "true").replace("False", "false").replace("None", "null")
    return condition

def _value_to_csharp(value):
    value = value.strip()
    value = value.replace("True", "true").replace("False", "false").replace("None", "null")
    return value

def _statement_to_csharp(line, converted, warnings, level):
    prefix = "    " * level

    if line.startswith("#"):
        converted.append("Comments")
        return [prefix + "// " + line[1:].strip()]

    match = re.match(r"print\s*\((.*)\)\s*$", line)
    if match:
        converted.append("Console output")
        return [prefix + f"Console.WriteLine({_value_to_csharp(match.group(1))});"]

    match = re.match(r"(\w+)\s*=\s*input\s*\((.*)\)\s*$", line)
    if match:
        var_name = match.group(1)
        prompt = match.group(2).strip()
        converted.append("Console input")
        lines = []
        if prompt:
            lines.append(prefix + f"Console.Write({prompt});")
        lines.append(prefix + f"string {var_name} = Console.ReadLine();")
        return lines

    match = re.match(r"return\s+(.*)$", line)
    if match:
        converted.append("Return statement")
        return [prefix + f"return {_value_to_csharp(match.group(1))};"]

    match = re.match(r"(\w+)\s*=\s*(.*)$", line)
    if match:
        converted.append("Variable assignment/declaration")
        return [prefix + f"var {match.group(1)} = {_value_to_csharp(match.group(2))};"]

    if line == "pass":
        converted.append("Pass statement")
        return [prefix + "// pass"]

    warnings.append(f"Unsupported Python syntax: {line}")
    return [prefix + "// TODO: unsupported Python syntax -> " + line]

def convert_python_to_csharp(source_code):
    output = []
    converted = []
    warnings = []
    current_level = 0

    for raw_line in source_code.splitlines():
        if not raw_line.strip():
            continue

        spaces = len(raw_line) - len(raw_line.lstrip(" "))
        level = spaces // 4
        line = raw_line.strip()

        while current_level > level:
            current_level -= 1
            output.append("    " * current_level + "}")

        match = re.match(r"class\s+(\w+)\s*:", line)
        if match:
            output.append("    " * level + f"class {match.group(1)}")
            output.append("    " * level + "{")
            converted.append("Class declaration")
            current_level = level + 1
            continue

        match = re.match(r"def\s+(\w+)\s*\((.*?)\)\s*:", line)
        if match:
            method_name = match.group(1)
            params = match.group(2).strip()
            if params:
                params = ", ".join([f"object {p.strip()}" for p in params.split(",") if p.strip()])
            output.append("    " * level + f"static void {method_name}({params})")
            output.append("    " * level + "{")
            converted.append("Function declaration")
            current_level = level + 1
            continue

        match = re.match(r"elif\s+(.*)\s*:", line)
        if match:
            output.append("    " * level + f"else if ({_condition_to_csharp(match.group(1))})")
            output.append("    " * level + "{")
            converted.append("Else-if condition")
            current_level = level + 1
            continue

        match = re.match(r"if\s+(.*)\s*:", line)
        if match:
            output.append("    " * level + f"if ({_condition_to_csharp(match.group(1))})")
            output.append("    " * level + "{")
            converted.append("If condition")
            current_level = level + 1
            continue

        if line == "else:":
            output.append("    " * level + "else")
            output.append("    " * level + "{")
            converted.append("Else block")
            current_level = level + 1
            continue

        match = re.match(r"while\s+(.*)\s*:", line)
        if match:
            output.append("    " * level + f"while ({_condition_to_csharp(match.group(1))})")
            output.append("    " * level + "{")
            converted.append("While loop")
            current_level = level + 1
            continue

        match = re.match(r"for\s+(\w+)\s+in\s+range\s*\(\s*(\d+)\s*\)\s*:", line)
        if match:
            var_name = match.group(1)
            end = match.group(2)
            output.append("    " * level + f"for (int {var_name} = 0; {var_name} < {end}; {var_name}++)")
            output.append("    " * level + "{")
            converted.append("For loop")
            current_level = level + 1
            continue

        match = re.match(r"for\s+(\w+)\s+in\s+range\s*\(\s*(\d+)\s*,\s*(\d+)\s*\)\s*:", line)
        if match:
            var_name = match.group(1)
            start = match.group(2)
            end = match.group(3)
            output.append("    " * level + f"for (int {var_name} = {start}; {var_name} < {end}; {var_name}++)")
            output.append("    " * level + "{")
            converted.append("For loop")
            current_level = level + 1
            continue

        output.extend(_statement_to_csharp(line, converted, warnings, level))

    while current_level > 0:
        current_level -= 1
        output.append("    " * current_level + "}")

    if not output:
        output.append("// No code was provided.")

    return "\n".join(output), converted, warnings
