import sys
import os
import shutil
import platform


def check_python():
    """Check the installed Python version."""
    return {
        "check": "Python Version",
        "version": platform.python_version(),
        "status": "PASS"
    }


def check_disk_space():
    """Check available disk space."""
    total, used, free = shutil.disk_usage(os.getcwd())

    free_gb = round(free / (1024 ** 3), 2)

    return {
        "check": "Disk Space",
        "free_space_gb": free_gb,
        "status": "PASS" if free_gb >= 1 else "WARNING"
    }


def check_environment_variables():
    """Check important environment variables."""
    variables = ["PATH", "TEMP", "USERPROFILE"]

    results = {}

    for variable in variables:
        results[variable] = (
            "AVAILABLE" if os.environ.get(variable) else "MISSING"
        )

    status = (
        "PASS" if all(value == "AVAILABLE"
                      for value in results.values())
        else "WARNING"
    )

    return {
        "check": "Environment Variables",
        "variables": results,
        "status": status
    }


def check_developer_tools():
    """Check commonly used developer tools."""
    tools = ["git", "python", "pip", "code"]

    results = {}

    for tool in tools:
        results[tool] = (
            "INSTALLED" if shutil.which(tool) else "NOT FOUND"
        )

    status = (
        "PASS" if all(value == "INSTALLED"
                      for value in results.values())
        else "WARNING"
    )

    return {
        "check": "Developer Tools",
        "tools": results,
        "status": status
    }


def collect_diagnostics():
    """Collect all diagnostic results."""
    return {
        "system": platform.system(),
        "python_version": sys.version,
        "checks": [
            check_python(),
            check_disk_space(),
            check_environment_variables(),
            check_developer_tools()
        ]
    }