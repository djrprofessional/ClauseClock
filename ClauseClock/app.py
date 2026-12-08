"""ClauseClock: deterministic contract notice-window calculator."""
from datetime import date, timedelta
from flask import Flask, render_template_string, request

app = Flask(__name__)


def calculate(expiry: date, minimum: int, maximum: int, as_of: date):
    if not 0 <= minimum <= maximum <= 3650:
        raise ValueError('Require 0 ≤ minimum ≤ maximum ≤ 3650 days.')
    opens = expiry - timedelta(days=maximum)
    closes = expiry - timedelta(days=minimum)
    status = 'Upcoming' if as_of < opens else 'Missed' if as_of > closes else 'Open'
    return {'opens': opens, 'closes': closes, 'status': status,
            'days_to_close': (closes - as_of).days}


PAGE = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ClauseClock</title><style>
*{box-sizing:border-box}body{font:16px/1.6 system-ui,sans-serif;background:#eef2f3;color:#172d36;margin:0}main{max-width:800px;margin:48px auto;padding:24px}h1{font-size:48px;letter-spacing:-2px;margin:0} .tag{color:#39766e;font-weight:bold;letter-spacing:2px;font-size:12px}section{background:white;border:1px solid #d4dfe0;border-radius:16px;padding:28px;margin:24px 0}label{display:block;font-weight:600;margin-top:14px}input,textarea{display:block;width:100%;padding:10px;border:1px solid #9aafb3;border-radius:6px;font:inherit}button{background:#205b55;color:white;border:0;border-radius:8px;padding:12px 22px;font:inherit;margin-top:20px;cursor:pointer}button:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid #c68b30}small{color:#50666d}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px}.metric{background:#edf5f2;padding:16px;border-radius:8px}.error{color:#9b2525}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}footer{font-size:13px;color:#50666d}</style></head><body><main><div class="tag">LEGAL OPERATIONS / NOTICE INTELLIGENCE</div><h1>ClauseClock</h1><p>Turn a verified contract notice clause into an auditable calendar window.</p><section><form method="post"><label for="clause">Source clause (optional, for traceability)</label><textarea id="clause" name="clause" maxlength="4000" rows="3">{{ values.clause }}</textarea><small>Enter the timing rules manually after reviewing the contract. Text is not automatically interpreted.</small><div class="grid"><div><label for="expiry">Contract expiry</label><input required type="date" id="expiry" name="expiry" value="{{ values.expiry }}"></div><div><label for="as_of">Assessment date</label><input required type="date" id="as_of" name="as_of" value="{{ values.as_of }}"></div><div><label for="minimum">Minimum advance notice (days)</label><input required type="number" min="0" max="3650" id="minimum" name="minimum" value="{{ values.minimum }}"></div><div><label for="maximum">Maximum advance notice (days)</label><input required type="number" min="0" max="3650" id="maximum" name="maximum" value="{{ values.maximum }}"></div></div><button>Calculate notice window</button></form>{% if error %}<p role="alert" class="error">{{ error }}</p>{% endif %}</section>{% if result %}<section aria-live="polite"><div class="tag">ASSESSMENT / {{ result.status|upper }}</div><h2>Notice window</h2><div class="grid"><div class="metric">Earliest notice<br><strong>{{ result.opens }}</strong></div><div class="metric">Latest notice<br><strong>{{ result.closes }}</strong></div><div class="metric">Days until close<br><strong>{{ result.days_to_close }}</strong></div></div><h3>Calculation trail</h3><p>{{ values.expiry }} minus {{ values.maximum }} calendar days = {{ result.opens }}.<br>{{ values.expiry }} minus {{ values.minimum }} calendar days = {{ result.closes }}.</p>{% if values.clause %}<h3>Source excerpt (unverified)</h3><pre>{{ values.clause }}</pre>{% endif %}<h3>Human review checklist</h3><p>Confirm delivery method, recipient, receipt versus dispatch, time zone, holidays, amendments and any jurisdiction-specific counting rules before acting.</p><button onclick="window.print()">Print assessment</button></section>{% endif %}<footer>Educational prototype, not legal advice. Inclusive calendar-day boundaries only. No accounts, database or external AI calls. Use synthetic or redacted clauses.</footer></main></body></html>'''

@app.route('/', methods=['GET', 'POST'])
def index():
    values = {'clause': '', 'expiry': '', 'as_of': date.today().isoformat(), 'minimum': '30', 'maximum': '90'}
    result = error = None
    if request.method == 'POST':
        values = {key: request.form.get(key, '') for key in values}
        try:
            if len(values['clause']) > 4000:
                raise ValueError('Clause exceeds 4000 characters.')
            result = calculate(date.fromisoformat(values['expiry']), int(values['minimum']), int(values['maximum']), date.fromisoformat(values['as_of']))
        except (ValueError, OverflowError) as exc:
            error = str(exc)
    return render_template_string(PAGE, values=values, result=result, error=error)

app.config['MAX_CONTENT_LENGTH'] = 32 * 1024

if __name__ == '__main__':
    app.run(host='127.0.0.1', debug=False)
