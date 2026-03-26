from flask import Flask, render_template, request

# Skapa en Flask-app
app = Flask(__name__)


# Ange vad som händer när man går in på startsidan '/'
@app.route("/")
def home():
    return render_template('homeTemplate.html')
@app.route("/quiz")
def quiz():
    return render_template('potionTemplate.html')
@app.route("/show", methods=["POST"])
def show():
    nameQuiz = request.form["nameQuiz"]
    nameUpper = nameQuiz.upper()
    return render_template('responseTemplate.html', nameQuiz=nameQuiz, nameUpper=nameUpper) 


# Starta webbappen när man kör python-filen
if __name__ == "__main__":
    app.run(debug=True)