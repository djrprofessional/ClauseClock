# ClauseClock ⏰

**An explainable contract notice-window calculator for legal operations.**

Missing a contractual notice window can trigger an unwanted renewal or jeopardize a termination right. ClauseClock turns human-verified notice rules into a transparent date calculation, preserving the source excerpt alongside the arithmetic and a legal review checklist.

## What makes this project different?

Rather than asking a language model to invent a legal deadline, ClauseClock separates legal interpretation from deterministic computation. The reviewer supplies the rule; the application shows exactly how the result was derived. This is an independently designed portfolio prototype, not a claim that no similar product exists.

## Features

- Earliest and latest permissible notice dates for bounded calendar-day windows.
- Upcoming, Open and Missed status relative to a user-selected assessment date.
- Signed countdown to the latest notice date.
- Source-clause traceability and visible calculation trail.
- Printable assessment and human-review checklist.
- Input validation, HTML escaping, automated tests and GitHub Actions workflow.
- No database, API keys, external AI service or persistent clause storage.

## Quick start

Requires Python 3.10 or newer.

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell (instead of the preceding command)
# .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Demonstration

Use this fictional clause: “Either party may elect not to renew by providing written notice no fewer than 30 and no more than 90 calendar days before expiration.”

| Input | Value |
| --- | --- |
| Expiry | 2027-06-30 |
| Minimum notice | 30 days |
| Maximum notice | 90 days |
| Assessment date | 2027-05-01 |

Expected result: earliest notice **2027-04-01**, latest notice **2027-05-31**, status **Open**, 30 days until close.

## Architecture

Browser form → Flask request validation → pure Python date calculation → server-rendered assessment.

The calculation subtracts the maximum advance notice from expiry to determine the opening date, and subtracts the minimum to determine the closing date. Both boundaries are inclusive. A negative countdown indicates a passed deadline. The optional source excerpt is displayed but never parsed or treated as verified evidence.

## Testing

```bash
python -m unittest discover -s tests -v
```

Tests cover inclusive boundaries, leap years, invalid intervals, form handling and escaped source text. CI runs on pushes and pull requests.

## Legal and security limitations

This is an educational prototype, not legal advice or a production docketing system. It supports only bounded calendar-day windows, not business days, unbounded rules, receipt-versus-dispatch distinctions, time-of-day cutoffs, holidays, tolling, amendments or jurisdiction-specific counting rules. A qualified reviewer must verify the governing contract and applicable law. The app does not send notices or reminders. It is intended for local use; do not expose the development server publicly. Use fictional or redacted text: submitted text is processed in memory and may appear in browser or print history. Production deployment would require authentication, HTTPS, security review and a data-retention policy.

## Roadmap

Potential extensions include jurisdiction-aware business-day calendars, versioned clause review, multi-contract tracking and calendar exports with explicit reviewer approval.

## Repository layout

- `app.py` — Flask interface and deterministic calculation engine
- `tests/test_app.py` — automated regression tests
- `requirements.txt` — runtime dependency
- `.github/workflows/tests.yml` — continuous integration
- `.gitignore` — local environment exclusions

## License

No license is selected yet. The repository owner should choose a license before inviting reuse or contributions.
