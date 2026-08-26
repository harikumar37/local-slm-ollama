import platform
import psutil
import shutil
import subprocess


def run_command(command):
    """Run a system command and return its output."""
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10
        )

        return (result.stdout or result.stderr).strip()

    except Exception:
        return ""


def get_hardware_info():
    """Collect hardware and Ollama runtime information."""

    info = {}

    # Operating system
    info["OS"] = platform.platform()

    # CPU
    info["CPU"] = platform.processor() or platform.machine()

    # CPU cores
    info["Physical CPU Cores"] = psutil.cpu_count(logical=False)
    info["Logical CPU Cores"] = psutil.cpu_count(logical=True)

    # RAM
    ram_gb = psutil.virtual_memory().total / (1024 ** 3)
    info["RAM (GB)"] = round(ram_gb, 2)

    # Ollama
    ollama_path = shutil.which("ollama")

    if ollama_path:
        info["Ollama"] = run_command(
            ["ollama", "--version"]
        )

        # Shows actual model processor placement
        info["Ollama Processes"] = run_command(
            ["ollama", "ps"]
        ) or "No model currently running"

    else:
        info["Ollama"] = "Not found"
        info["Ollama Processes"] = "Unavailable"

    # NVIDIA GPU detection
    nvidia_path = shutil.which("nvidia-smi")

    if nvidia_path:
        info["NVIDIA GPU"] = run_command([
            "nvidia-smi",
            "--query-gpu=name,memory.total",
            "--format=csv,noheader"
        ])

    else:
        info["NVIDIA GPU"] = "Not detected"

    return info