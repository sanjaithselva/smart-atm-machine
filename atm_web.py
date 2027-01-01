

from flask import Flask, render_template_string, request, session, redirect, url_for
import secrets


from atm import SavingsAccount


account = SavingsAccount("Sanjaith", 5000)

app = Flask(__name__, static_folder="../wwwroot/images", static_url_path="/images")
app.secret_key = secrets.token_hex(32)
@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        pin = request.form.get("pin", "")

        if name.lower() == account.account_holder.lower() and pin == "1234":
            session["logged_in"] = True
            return redirect(url_for("home"))

        error = "Invalid name or PIN"

    return render_template_string("""
        <h1>Smart ATM Login</h1>
        <form method="POST">
            <input name="name" placeholder="Enter your name" required>
            <input type="password" name="pin" placeholder="Enter PIN" required>
            <button type="submit">Login</button>
        </form>
        <p style="color: red;">{{ error }}</p>
    """, error=error)

@app.route("/", methods=["GET", "POST"])
def home():
    if not session.get("logged_in"):
     return redirect(url_for("login"))
    message = ""
    if request.method == "POST":
        try:
            amount = int(request.form.get("amount", ""))
            if amount > 0:
                if request.form.get("action") == "withdraw":
                   message = account.withdraw(amount) 
                else:
                    account.deposit(amount)
        except ValueError:
            pass
    return render_template_string("""

    <html>
    <head>
        <title>Smart ATM</title>
        <style>
            body {
                background: url("/images/atm-bg2.jpg") center / cover no-repeat fixed;
                color: white;
                font-family: Arial;
                text-align: center;
                padding-top: 80px;
            }
            .atm {
                background: #1e293b;
                width: 320px;
                margin: auto;
                padding: 30px;
                border-radius: 20px;
            }
            input, button {
                width: 90%;
                padding: 12px;
                margin: 8px;
                border-radius: 8px;
                border: none;
            }
            button {
                background: #2563eb;
                color: white;
                cursor: pointer;
            }
        </style>
    </head>
    <body>
        <div class="atm">
            <h1>Smart ATM</h1>
            
<h2>Balance: Rs. {{ balance }}</h2>
{% if message %}
<p style="color: #ff8080;">{{ message }}</p>
{% endif %}
            <form method="POST">
    <input type="number" name="amount" placeholder="Enter amount" required>
    <button type="submit" name="action" value="deposit">Deposit</button>
    <button type="submit" name="action" value="withdraw">Withdraw</button>
</form>
            <form method="GET">
    <button type="submit">Check Balance</button>
</form>
           <form action="/exit" method="GET">
    <button type="submit">Exit</button>
</form> 
        </div>
    </body>
    </html>
    
        """, balance=account.get_balance(), message=message)
@app.route("/exit")
def exit_page():
    session.clear()
    return "<h1>Thank you for using Smart ATM!</h1>"
if __name__ == "__main__":
    app.run(port=5001)