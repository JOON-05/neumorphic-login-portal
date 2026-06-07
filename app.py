from flask import Flask, render_template, request

app = Flask(__name__)

# Sample credentials for testing
VALID_EMAIL = "user@example.com"
VALID_PASSWORD = "password123"

@app.route('/', methods=['GET', 'POST'])
def login():
    message = ""
    message_class = ""
    
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if email == VALID_EMAIL and password == VALID_PASSWORD:
            message = "🎉 Success! Logged in securely via Python."
            message_class = "success"
        else:
            message = "❌ Invalid email or password. Try again."
            message_class = "error"
            
    return render_template('index.html', message=message, message_class=message_class)

if __name__ == '__main__':
    app.run(debug=True)