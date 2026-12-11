#!/usr/bin/env python3
"""Print a PEM certificate subject and days until notAfter. Exit 1 under 14 days. Uses openssl on PATH. Does not connect anywhere."""
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def main(argv):
    if len(argv) != 2:
        print("usage: python cert-days.py <cert.pem>", file=sys.stderr)
        return 2
    path = Path(argv[1])
    try:
        out = subprocess.run(
            ["openssl", "x509", "-in", str(path), "-noout", "-subject", "-enddate"],
            capture_output=True, text=True, check=True,
        )
    except FileNotFoundError:
        print("cert-days: openssl is not on PATH", file=sys.stderr)
        return 2
    except subprocess.CalledProcessError as exc:
        print(exc.stderr.strip() or "cert-days: openssl failed", file=sys.stderr)
        return 2
    subject = ""
    end = None
    for line in out.stdout.splitlines():
        if line.startswith("subject="):
            subject = line.split("=", 1)[1].strip()
        if line.startswith("notAfter="):
            end = datetime.strptime(line.split("=", 1)[1].strip(), "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc)
    if end is None:
        print("cert-days: no notAfter", file=sys.stderr)
        return 2
    days = (end - datetime.now(timezone.utc)).days
    print(f"subject: {subject}")
    print(f"days: {days}")
    if days < 14:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
