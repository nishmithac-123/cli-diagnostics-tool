import json
import argparse
import sys
from pathlib import Path
from .diagnostics import collect_diagnostics


def main():
    parser = argparse.ArgumentParser(
        description="Developer Environment Diagnostics Tool"
    )

    parser.add_argument(
        "--format",
        choices=["text", "json"],
        default="text",
        help="Choose report format"
    )

    parser.add_argument(
        "--output",
        help="Save report to a file"
    )

    args = parser.parse_args()

    try:
        report = collect_diagnostics()

        if args.format == "json":
            output = json.dumps(report, indent=4)
        else:
            output = "DEVELOPER ENVIRONMENT HEALTH REPORT\n"
            output += "=" * 40 + "\n"
            output += f"System: {report['system']}\n"
            output += f"Python: {report['python_version']}\n\n"

            for check in report["checks"]:
                output += f"{check['check']}: {check['status']}\n"
                output += json.dumps(check, indent=4) + "\n"

        print(output)

        if args.output:
            Path(args.output).write_text(output, encoding="utf-8")

        return 0

    except (ValueError, FileNotFoundError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    except Exception as error:
        print(f"Unexpected error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())