from flask import Flask, jsonify

app = Flask(__name__)

STARTED = False


@app.route('/start/')
def start():
    global STARTED
    STARTED = True
    return jsonify({'status': 'started'}), 200


@app.route('/stop/')
def stop():
    global STARTED
    STARTED = False
    return jsonify({'status': 'stopped'}), 200


@app.route('/check/')
def check():
    global STARTED
    if not STARTED:
        return jsonify({'status': 'idle'}), 404
    return jsonify({'status': 'running'}), 200


if __name__ == '__main__':
    app.run(port=5002)
