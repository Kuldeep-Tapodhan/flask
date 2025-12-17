from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    if request.method == 'POST':
        # Get marks from form
        marks = request.form.get('marks', type=int)
        if marks is not None:
            result = "Pass" if marks >= 40 else "Fail"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
