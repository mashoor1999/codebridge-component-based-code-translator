import re

def _translate_condition(condition):
    condition = condition.strip()
    condition = condition.replace("&&", " and ")
    condition = condition.replace("||", " or ")
    condition = re.sub(r"!\s*(?!=)", "not ", condition)
    condition = condition.replace("true", "True").replace("false", "False").replace("null", "None")
    return condition

def _translate_value(value):
    value = value.strip().rstrip(";")
    value = value.replace("true", "True").replace("false", "False").replace("null", "None")
    value = value.replace("Console.ReadLine()", "input()")
    return value

def _extract_param_names(params):
    if not params.strip():
        return ""
    names = []
    for param in params.split(","):
        parts = param.strip().split()
        if parts:
            names.append(parts[-1])
    return ", ".join(names)

def convert_csharp_to_python(source_code):
    output = []
    converted = []
    warnings = []
    indent = 0

    for raw_line in source_code.splitlines():
        line = raw_line.strip()

        if not line:
            output.append("")
            continue

        while line.startswith("}"):
            indent = max(indent - 1, 0)
            line = line[1:].strip()

        if not line:
            continue

        prefix = "    " * indent

        if line.startswith("using "):
            warnings.append("C# using/import statements are ignored in Python output.")
            continue

        if line.startswith("namespace "):
            warnings.append("C# namespace was ignored because Python does not use namespaces in the same way.")
            continue

        if line == "{":
            continue

        if line.startswith("//"):
            output.append(prefix + "# " + line[2:].strip())
            converted.append("Comments")
            continue

        match = re.match(r"(public|private|protected|internal)?\s*class\s+(\w+)", line)
        if match:
            output.append(prefix + f"class {match.group(2)}:")
            converted.append("Class declaration")
            indent += 1
            continue

        match = re.match(r"(public|private|protected|internal)?\s*(static\s+)?(void|int|string|double|float|bool|var)\s+(\w+)\s*\((.*?)\)\s*\{?", line)
        if match:
            method_name = match.group(4)
            params = _extract_param_names(match.group(5))
            output.append(prefix + f"def {method_name}({params}):")
            converted.append("Method/function declaration")
            indent += 1
            continue

        match = re.match(r"else\s+if\s*\((.*?)\)\s*\{?", line)
        if match:
            output.append(prefix + f"elif {_translate_condition(match.group(1))}:")
            converted.append("Else-if condition")
            indent += 1
            continue

        match = re.match(r"if\s*\((.*?)\)\s*\{?", line)
        if match:
            output.append(prefix + f"if {_translate_condition(match.group(1))}:")
            converted.append("If condition")
            indent += 1
            continue

        match = re.match(r"else\s*\{?", line)
        if match:
            output.append(prefix + "else:")
            converted.append("Else block")
            indent += 1
            continue

        match = re.match(r"while\s*\((.*?)\)\s*\{?", line)
        if match:
            output.append(prefix + f"while {_translate_condition(match.group(1))}:")
            converted.append("While loop")
            indent += 1
            continue

        match = re.match(r"for\s*\(\s*(?:int\s+)?(\w+)\s*=\s*(.*?);\s*\1\s*<\s*(.*?);\s*\1\+\+\s*\)\s*\{?", line)
        if match:
            var_name = match.group(1)
            start = match.group(2).strip()
            end = match.group(3).strip()
            output.append(prefix + f"for {var_name} in range({start}, {end}):")
            converted.append("For loop")
            indent += 1
            continue

        match = re.match(r"Console\.WriteLine\s*\((.*)\)\s*;?", line)
        if match:
            output.append(prefix + f"print({_translate_value(match.group(1))})")
            converted.append("Console output")
            continue

        match = re.match(r"Console\.Write\s*\((.*)\)\s*;?", line)
        if match:
            output.append(prefix + f"print({_translate_value(match.group(1))}, end='')")
            converted.append("Console output without new line")
            continue

        match = re.match(r"(int|string|double|float|bool|var)\s+(\w+)\s*=\s*Console\.ReadLine\s*\(\s*\)\s*;?", line)
        if match:
            output.append(prefix + f"{match.group(2)} = input()")
            converted.append("Console input")
            continue

        match = re.match(r"(int|string|double|float|bool|var)\s+(\w+)\s*=\s*(.*?);?$", line)
        if match:
            output.append(prefix + f"{match.group(2)} = {_translate_value(match.group(3))}")
            converted.append("Variable declaration")
            continue

        match = re.match(r"return\s+(.*?);?$", line)
        if match:
            output.append(prefix + f"return {_translate_value(match.group(1))}")
            converted.append("Return statement")
            continue

        if line.endswith(";"):
            output.append(prefix + _translate_value(line))
            converted.append("Basic statement")
            continue

        output.append(prefix + "# TODO: unsupported C# syntax -> " + line)
        warnings.append(f"Unsupported C# syntax: {line}")

    if not output:
        output.append("# No code was provided.")

    return "\n".join(output), converted, warnings
