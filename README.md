# cert-days

A PEM file, not a scan. cert-days prints the subject and the number of days until `notAfter`. Exit code is 1 when that number is under 14.

```
python cert-days.py cert.pem
```

```
subject: CN=demo
days: 9
```

That run used a certificate created with `openssl req -x509 -days 10`. The tool calls `openssl x509` on PATH and does not connect anywhere. A certificate with 14 or more days left exits 0.

```
python test_cert-days.py
```

Standard library plus openssl on PATH.

What is not built yet is in [ROADMAP.md](ROADMAP.md): a chain of more than one certificate, and reading the date without openssl.
