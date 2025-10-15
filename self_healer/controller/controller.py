# Simple webhook controller that receives a JSON alert, calls ML server, and executes playbook.
from flask import Flask, request, jsonify
import requests, subprocess, json, os, sys, time

app = Flask(__name__)
ML_URL = os.environ.get('ML_URL', 'http://mlserve:8000')

DRY_RUN = os.environ.get('DRY_RUN', 'true').lower() == 'true'

@app.route('/webhook', methods=['POST'])
def webhook():
    payload = request.get_json()
    alert = payload.get('alertname') or payload.get('group', {}).get('name')
    print('[controller] Received alert:', alert)
    # call ml anomaly check (simplified)
    try:
        r = requests.get(f'{ML_URL}/predict', timeout=2)
        pred = r.json()
    except Exception as e:
        pred = {'error':str(e)}
    # load sample playbook
    with open('self_healer/playbooks/sample_playbook.yaml') as f:
        pb = f.read()
    # Simulate playbook execution
    actions_taken = []
    if DRY_RUN:
        actions_taken.append('dry-run: would execute playbook for ' + str(alert))
    else:
        actions_taken.append('executing playbook...')
    print('[controller] actions:', actions_taken)
    return jsonify({'status':'ok','actions':actions_taken, 'prediction': pred})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
