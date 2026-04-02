# HeaderHound

HeaderHound is a beginner-friendly Python CLI for spotting common web security header and response misconfigurations.

## Features

- Scan a single URL or a file of URLs
- Follow redirects and report redirect chains
- Check common security headers:
  - Content-Security-Policy
  - Strict-Transport-Security
  - X-Frame-Options
  - X-Content-Type-Options
  - Referrer-Policy
  - Permissions-Policy
- Review cookies for missing `Secure`, `HttpOnly`, and `SameSite`
- Detect broad or reflective CORS behavior
- Report server/banner disclosure
- Output as readable text or JSON

## Install

```bash
cd headerhound
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

## Usage

### Scan one URL
```bash
python3 -m headerhound.cli --url https://example.com
```

### Scan multiple URLs from a file
```bash
python3 -m headerhound.cli --file sample_targets.txt
```

### JSON output
```bash
python3 -m headerhound.cli --url https://example.com --format json
```

### Save results
```bash
python3 -m headerhound.cli --file sample_targets.txt --format json --output results.json
```

## Findings currently checked

- Missing recommended security headers
- Cookie flag weaknesses
- Wildcard or reflective CORS behavior
- Server disclosure through `Server` or `X-Powered-By`
- Redirect chain summary

## Roadmap

- Async/concurrent scanning
- TLS certificate summary
- Tech fingerprinting
- Severity scoring
- HTML report output

## Disclaimer

Use only on systems you own or are authorized to test.
