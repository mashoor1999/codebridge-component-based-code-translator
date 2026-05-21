function loadCSharpSample() {
    const input = document.getElementById("input_code");
    const direction = document.getElementById("direction");

    direction.value = "csharp_to_python";
    input.value = `// C# sample
int age = 25;
string name = "Mashhoor";

if (age >= 18) {
    Console.WriteLine("Adult user");
}

for (int i = 0; i < 3; i++) {
    Console.WriteLine(i);
}`;
    showToast("C# sample loaded");
}

function loadPythonSample() {
    const input = document.getElementById("input_code");
    const direction = document.getElementById("direction");

    direction.value = "python_to_csharp";
    input.value = `# Python sample
name = "Mashhoor"
age = 25

if age >= 18:
    print("Adult user")

for i in range(0, 3):
    print(i)`;
    showToast("Python sample loaded");
}

function clearEditor() {
    document.getElementById("input_code").value = "";
    document.getElementById("output_code").value = "";
    showToast("Editor cleared");
}

function copyOutput() {
    const output = document.getElementById("output_code").value;

    if (!output.trim()) {
        showToast("No output to copy");
        return;
    }

    navigator.clipboard.writeText(output);
    showToast("Output copied");
}

function downloadOutput() {
    const output = document.getElementById("output_code").value;

    if (!output.trim()) {
        showToast("No output to download");
        return;
    }

    const blob = new Blob([output], { type: "text/plain" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = "codebridge_output.txt";
    link.click();

    showToast("Output downloaded");
}

function showToast(message) {
    const toast = document.getElementById("toast");
    toast.textContent = message;
    toast.classList.add("show");

    setTimeout(() => {
        toast.classList.remove("show");
    }, 1800);
}
