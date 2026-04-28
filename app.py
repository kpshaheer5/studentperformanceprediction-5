from flask import Flask, render_template, request, redirect, session
import pickle

app = Flask(__name__)
app.secret_key = "secret123"

model = pickle.load(open("model.pkl", "rb"))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    cat1 = float(request.form['cat1'])
    cat2 = float(request.form['cat2'])

    pred = model.predict([[cat1, cat2]])[0]

    if pred < 50:
        suggestion = "High Risk"
    elif pred < 75:
        suggestion = "Average"
    else:
        suggestion = "Excellent"

    return render_template('index.html', prediction=round(pred,2), suggestion=suggestion)

@app.route('/admin', methods=['GET','POST'])
def admin():
    if request.method == 'POST':
        if request.form['user']=="admin" and request.form['pass']=="admin123":
            session['admin']=True
            return redirect('/dashboard')
    return render_template('admin.html')

@app.route('/dashboard')
def dashboard():
    if 'admin' not in session:
        return redirect('/admin')
    return render_template('dashboard.html')

if __name__ == "__main__":
    app.run()
