
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/health')
def health():
    return {'status': 'ok'}, 200

@app.route('/about')
def about():
    return "Welcome to My Photo Gallery!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7002, debug=False)
