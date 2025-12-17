
### Integrate HTML With Flask
### HTTP verb GET And POST

##Jinja2 template engine
'''
{%...%} conditions,for loops
{{    }} expressions to print output
{#....#} this is for comments
'''

from flask import Flask,render_template,url_for,Request

# WSGI Application
app=Flask(__name__)

@app.route('/')
def home():
    return "Hello this is first flask project"
    
@app.route('/login')
def login():
    return render_template("login.html")

# Dynamic route to check pass/fail
@app.route('/check/<int:marks>')
def check(marks):
    status = "Pass" if marks >= 40 else "Fail"
    return f"Student scored {marks} marks → {status}"


@app.route('/user')
def index():
    # Dynamically build URL for 'user_profile' route
    profile_url = url_for('user_profile', username='john_doe')
    return f'<a href="{profile_url}">Go to John’s Profile</a>'

@app.route('/user/<username>')
def user_profile(username):
    return f'Welcome, {username}!'


if __name__=="__main__":
    app.run(debug=True)