from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory list to store students
students = []

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        # Get data from form
        name = request.form.get('name')
        marks = request.form.get('marks', type=int)
        if name and marks is not None:
            students.append({'name': name, 'marks': marks})
        # Redirect to avoid form resubmission
        return redirect(url_for('home'))
    
    # Render template with current list of students
    return render_template('jinjatempalte.html', students=students)

if __name__ == "__main__":
    app.run(debug=True)
