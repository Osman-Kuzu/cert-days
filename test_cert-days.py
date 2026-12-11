import subprocess, sys, tempfile, unittest
from pathlib import Path

class T(unittest.TestCase):
    def test_short_cert(self):
        with tempfile.TemporaryDirectory() as d:
            cert = Path(d) / "c.pem"
            key = Path(d) / "k.pem"
            cfg = Path(d) / "openssl.cnf"
            cfg.write_text("[req]\ndistinguished_name=dn\nprompt=no\n[dn]\nCN=demo\n", encoding="utf-8")
            subprocess.run([
                "openssl", "req", "-config", str(cfg), "-x509", "-newkey", "rsa:2048",
                "-keyout", str(key), "-out", str(cert),
                "-days", "10", "-nodes",
            ], check=True, capture_output=True)
            p = subprocess.run([sys.executable, "cert-days.py", str(cert)], capture_output=True, text=True, cwd=Path(__file__).parent)
            self.assertEqual(p.returncode, 1, p.stderr)
            self.assertIn("CN=demo", p.stdout)
            self.assertIn("days: ", p.stdout)

if __name__ == "__main__":
    unittest.main()
