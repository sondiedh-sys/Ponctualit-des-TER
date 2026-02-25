from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/heure')
def heure():
    maintenant = datetime.now().strftime("%H:%M:%S")
    return render_template('heure.html', heure_actuelle=maintenant)

if __name__ == '__main__':
    app.run(debug=True)
