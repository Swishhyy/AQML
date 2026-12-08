"""Initial worker interface; no model training is enabled yet."""
import argparse
import json
import os


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["info"])
    args = parser.parse_args()
    mode = os.environ.get("AQML_COMPUTE", "cpu")
    if mode not in {"cpu", "gpu", "hybrid"}:
        parser.error("AQML_COMPUTE must be cpu, gpu, or hybrid")
    try:
        threads = int(os.environ.get("AQML_THREADS", str(os.cpu_count() or 1)))
        if threads < 1:
            raise ValueError
    except ValueError:
        parser.error("AQML_THREADS must be a positive integer")
    if args.command == "info":
        print(json.dumps({
            "protocol_version": 1,
            "requested_compute": mode,
            "cpu_threads": threads,
            "gpu_acceleration": False,
            "training_available": False,
        }))


if __name__ == "__main__":
    main()
