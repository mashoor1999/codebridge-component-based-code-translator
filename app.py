from flask import Flask, render_template, request
from components.csharp_to_python import convert_csharp_to_python
from components.python_to_csharp import convert_python_to_csharp
from components.validator import build_report

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    input_code = ""
    output_code = ""
    direction = "csharp_to_python"
    report = None

    if request.method == "POST":
        input_code = request.form.get("input_code", "")
        direction = request.form.get("direction", "csharp_to_python")

        if direction == "csharp_to_python":
            output_code, converted_items, warnings = convert_csharp_to_python(input_code)
        else:
            output_code, converted_items, warnings = convert_python_to_csharp(input_code)

        report = build_report(input_code, output_code, direction, converted_items, warnings)

    return render_template(
        "index.html",
        input_code=input_code,
        output_code=output_code,
        direction=direction,
        report=report
    )

if __name__ == "__main__":
    app.run(debug=True)
