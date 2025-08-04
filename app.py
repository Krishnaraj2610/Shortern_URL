from flask import Flask, request, jsonify, redirect
from shortener import shorten_url, get_original_url

app = Flask(__name__)

@app.route('/shorten', methods=['POST'])
def create_short_url():
    data = request.get_json()
    if not data or 'original_url' not in data:
        return jsonify({'error': "Missing URL"}), 400

    original_url = data['original_url']
    short_code = shorten_url(original_url)
    return jsonify({'short_url': f'http://localhost:5000/{short_code}'})

@app.route('/<short_code>')
def redirect_url(short_code):
    original_url = get_original_url(short_code)
    if original_url:
        return redirect(original_url)
    return jsonify({'error': 'URL not found'}), 404

if __name__ == '__main__':
    app.run(port=5000, debug=True)

