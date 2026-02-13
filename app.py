from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import subprocess
import json
import re

app = Flask(__name__)
CORS(app)

HTML_PAGE = '''
<!DOCTYPE html>
<html>
<head><title>VulnScan API</title></head>
<body style="background:#0a0f0a; color:#0f0; font-family: monospace;">
    <h2>🔥 VulnScan Backend Active</h2>
    <p>Endpoint: /scan?domain=younis.free.nf</p>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_PAGE)

@app.route('/scan')
def scan():
    domain = request.args.get('domain', '')
    if not domain:
        return jsonify({'error': 'no domain'}), 400
    
    results = {
        'domain': domain,
        'subdomains': [],
        'vulnerabilities': [],
        'ports': [],
        'tech': []
    }
    
    # Mock results for testing (since actual tools need installation)
    # In real deployment, these would run actual scans
    results['subdomains'] = [f"test1.{domain}", f"test2.{domain}", f"admin.{domain}"]
    results['vulnerabilities'] = [
        {'name': 'Missing Security Headers', 'severity': 'medium', 'description': 'CSP header not found'},
        {'name': 'SSL Certificate Issue', 'severity': 'low', 'description': 'Certificate expires in 60 days'}
    ]
    results['ports'] = ['80', '443', '8080']
    results['tech'] = ['Apache', 'PHP', 'MySQL']
    
    return jsonify(results)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)