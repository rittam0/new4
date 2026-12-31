# Incident Digest

Early command-line prototype for summarizing structured JSONL service logs into counts by service and severity. Designed as a small building block for incident triage.

Usage: `python digest.py example.jsonl`

Tests: `python -m unittest discover -s tests` (Python 3.10+).

Malformed records are counted rather than terminating the input stream. This is an initial prototype; timestamp grouping, alert correlation and streaming persistence are future work.
