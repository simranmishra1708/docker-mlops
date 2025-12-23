from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return '''
    <html>
        <body>
            <form action="/greet" method="post">
                Enter your name: <input type="text" name="username">
                <input type="submit" value="Submit">
            </form>
        </body>
    </html> 
    '''

@app.route('/greet', methods=['POST'])
def greet():
    user_input = request.form['username']
    return f"Hello, {user_input}! Welcome to this app for docker hands-on."

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)