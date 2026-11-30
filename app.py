from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>موقعي اشتغل بنجاح</h1><p>أهلا بيك في موقعي على Render</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
