"""Cross-platform development commands. Run from any directory."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def run(*command):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(ROOT / "python")
    subprocess.run(command, cwd=ROOT, env=env, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["info", "worker", "build", "test", "check"])
    args = parser.parse_args()
    commands = {
        "info": [("cargo", "run", "--locked", "-p", "aqml-cli", "--", "info")],
        "worker": [(sys.executable, "-m", "aqml_worker", "info")],
        "build": [("cargo", "build", "--locked", "--workspace")],
        "test": [("cargo", "test", "--locked", "--workspace"),
                 (sys.executable, "-m", "unittest", "discover", "-s", "tests")],
        "check": [("cargo", "fmt", "--all", "--", "--check"),
                  ("cargo", "clippy", "--locked", "--workspace", "--all-targets", "--", "-D", "warnings")],
    }
    try:
        for command in commands[args.command]:
            run(*command)
    except FileNotFoundError as error:
        parser.exit(1, f"Required tool unavailable: {error.filename}\n")
    except subprocess.CalledProcessError as error:
        raise SystemExit(error.returncode) from error


if __name__ == "__main__":
    main()
