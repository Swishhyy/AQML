import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class WorkerTest(unittest.TestCase):
    def invoke(self, **settings):
        env = {**os.environ, "PYTHONPATH": str(ROOT / "python"),
               "AQML_COMPUTE": "cpu", "AQML_THREADS": "2", **settings}
        return subprocess.run([sys.executable, "-m", "aqml_worker", "info"],
                              env=env, capture_output=True, text=True)

    def test_info(self):
        result = self.invoke(AQML_COMPUTE="hybrid")
        self.assertEqual(result.returncode, 0)
        data = json.loads(result.stdout)
        self.assertEqual(data["requested_compute"], "hybrid")
        self.assertEqual(data["cpu_threads"], 2)
        self.assertFalse(data["gpu_acceleration"])
        self.assertFalse(data["training_available"])

    def test_invalid_settings(self):
        self.assertNotEqual(self.invoke(AQML_COMPUTE="invalid").returncode, 0)
        self.assertNotEqual(self.invoke(AQML_THREADS="0").returncode, 0)
