from flask import Flask, request, jsonify
import logging, os
app = Flask('chatops_stub')
logging.basicConfig(level=logging.INFO)

@app.route('/notify', methods=['POST'])
def notify():
    data = request.json or {}
    logging.info('[chatops_stub] Notification: %s', data)
    return jsonify({'status':'notified'})

@app.route('/approve', methods=['POST'])
def approve():
    payload = request.json or {}
    # simulate approval endpoint: accept {"action":"rollback","approve":true}
    logging.info('[chatops_stub] Approval received: %s', payload)
    return jsonify({'status':'ok','approved': payload.get('approve', False)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7000)
