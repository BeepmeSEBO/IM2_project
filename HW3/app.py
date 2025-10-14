from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def registration():
    return render_template('registration.html')

@app.route('/output', methods=['POST'])
def output():
    surname = request.form['surname']
    firstname = request.form['firstname']
    sex = request.form['sex']
    institution = request.form['institution']
    email = request.form['email']

    return render_template('output.html',
                           surname=surname,
                           firstname=firstname,
                           sex=sex,
                           institution=institution,
                           email=email)

if __name__ == '__main__':
    app.run(debug=True)
