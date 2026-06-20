#!/usr/bin/env python3
"""Generate consolidated HTML report for all phases 5-9"""
import os, json, base64
from datetime import datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P9 = os.path.dirname(os.path.abspath(__file__))
REPORTS = os.path.join(P9, 'reports')

def load_json(path):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return None

def generate():
    os.makedirs(REPORTS, exist_ok=True)
    summary = load_json(os.path.join(REPORTS, 'final-summary.json'))
    if not summary:
        summary = {'overall': {'passed': 0, 'failed': 0, 'total': 0}, 'phases': {}}
    s = summary['overall']
    rate = f'{s["passed"]/s["total"]*100:.1f}%' if s['total'] > 0 else 'N/A'
    html = f'''<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>SHRTMS — Final Test Report</title>
<style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ font-family: 'Segoe UI',Arial,sans-serif; background: #f5f7fa; color: #333; padding: 20px; }}
.container {{ max-width: 1000px; margin: auto; }}
.header {{ background: linear-gradient(135deg,#1a237e,#283593); color: #fff; padding: 30px; border-radius: 12px; margin-bottom: 24px; }}
.header h1 {{ font-size: 1.8rem; margin-bottom: 4px; }}
.header p {{ opacity: .85; font-size: .95rem; }}
.summary-grid {{ display: grid; grid-template-columns: repeat(4,1fr); gap: 16px; margin-bottom: 24px; }}
.stat-card {{ background: #fff; border-radius: 10px; padding: 20px; text-align: center; box-shadow: 0 2px 8px rgba(0,0,0,.06); }}
.stat-card .num {{ font-size: 2rem; font-weight: 700; }}
.stat-card .label {{ font-size: .85rem; color: #666; margin-top: 4px; }}
.green {{ color: #2e7d32; }} .red {{ color: #c62828; }} .blue {{ color: #1565c0; }}
.phase-block {{ background: #fff; border-radius: 10px; padding: 20px; margin-bottom: 16px; box-shadow: 0 2px 8px rgba(0,0,0,.06); }}
.phase-block h2 {{ font-size: 1.1rem; margin-bottom: 12px; color: #1a237e; }}
.phase-stats {{ display: flex; gap: 24px; font-size: .95rem; }}
.footer {{ text-align: center; color: #999; font-size: .85rem; margin-top: 40px; }}
table {{ width: 100%; border-collapse: collapse; margin-top: 8px; }}
th,td {{ text-align: left; padding: 8px 12px; border-bottom: 1px solid #e0e0e0; font-size: .9rem; }}
th {{ color: #666; font-weight: 600; }}
</style></head><body>
<div class="container">
<div class="header">
<h1>🏥 SHRTMS — Final Test Report</h1>
<p>SE4343 Automated Software Testing &bull; {datetime.now().strftime("%d %B %Y")}</p>
</div>

<div class="summary-grid">
<div class="stat-card"><div class="num green">{s["passed"]}</div><div class="label">Passed</div></div>
<div class="stat-card"><div class="num red">{s["failed"]}</div><div class="label">Failed</div></div>
<div class="stat-card"><div class="num blue">{s["total"]}</div><div class="label">Total Tests</div></div>
<div class="stat-card"><div class="num">{rate}</div><div class="label">Pass Rate</div></div>
</div>'''
    for phase, data in summary.get('phases', {}).items():
        p = data.get('passed', 0)
        f = data.get('failed', 0)
        t = data.get('total', 0)
        pr = f'{p/t*100:.1f}%' if t > 0 else 'N/A'
        html += f'''<div class="phase-block">
<h2>{phase}</h2>
<div class="phase-stats"><span>✅ {p} passed</span><span>❌ {f} failed</span><span>📊 {t} total</span><span>🎯 {pr}</span></div>
</div>'''
    html += '''<div class="footer">
<p>SHRTMS — Smart Hospital Report Test Management System &bull; Capital University of Science & Technology</p>
</div></div></body></html>'''
    path = os.path.join(REPORTS, 'final-report.html')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Final report: {path}')

if __name__ == '__main__':
    generate()
