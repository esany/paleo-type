"""Exercise the connector adapter in the existing test discovery, without live I/O."""
import os
from pathlib import Path
import shutil
import subprocess
import unittest


class SkillReadTests(unittest.TestCase):
    def test_connector_reads(self):
        node = shutil.which("node")
        if not node and os.environ.get("GITHUB_ACTIONS") != "true":
            self.skipTest("Node fehlt, Connector-Leser lokal ungeprüft")
        self.assertIsNotNone(node, "CI needs Node to verify the connector adapter")
        subprocess.run(
            [node, str(Path(__file__).with_name("skill_reads.mjs"))],
            check=True, timeout=15,
        )
