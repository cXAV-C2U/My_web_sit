# appp.py
from flask import Flask
from flask import render_template_string, request, redirect, url_for

app = Flask(__name__)

# صفحة login مدمجة HTML + CSS + JS
login_page = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Login Page</title>
<style>
body {
  margin: 0;
  height: 100vh;
  background-color: #282c34;
  font-family: Arial;
  color: white;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding-top: 40px;
}

.terminal {
  width: 350px;
  padding: 40px;
  background: linear-gradient(135deg, #001aff, #00c3ff);
  border-radius: 15px;
  text-align: center;
  box-shadow: 0 0 20px rgba(0,0,0,0.6);
}

.terminal input, .terminal button {
  width: 100%;
  padding: 12px;
  margin: 10px 0;
  border-radius: 5px;
  border: none;
}

.terminal button {
  background: black;
  color: white;
  cursor: pointer;
}

.terminal button:hover { background: #111; }

#message { margin-top: 10px; color: yellow; }

#clock {
  margin-top: 20px;
  font-size: 50px;
  opacity: 0.8;
}

.menu {
  margin-top: 40px;
}

.menu ul { list-style: none; padding: 0; }

.menu li { margin: 10px 0; }

.menu a {
  text-decoration: none;
  color: white;
  font-size: 20px;
  display: block;
  padding: 10px 20px;
  background: #333;
  border-radius: 5px;
}

.menu a:hover { background: #00bfff; }

</style>
</head>
<body>

<div class="terminal">
  <h2>Login</h2>
  <form method="POST">
    <input type="text" name="username" placeholder="Username" required>
    <input type="password" name="password" placeholder="Password" required>
    <button type="submit">Login</button>
  </form>
  <div id="message">{{ message }}</div>
</div>

<div id="clock"></div>

<div class="menu">
  <ul>
    <li><a href="#">Home</a></li>
    <li><a href="#">About</a></li>
    <li><a href="#">Service</a></li>
    <li><a href="#">Contact</a></li>
  </ul>
</div>

<script>
function updateClock() {
  const now = new Date();
  const h = String(now.getHours()).padStart(2,'0');
  const m = String(now.getMinutes()).padStart(2,'0');
  const s = String(now.getSeconds()).padStart(2,'0');
  document.getElementById("clock").innerText = h + ":" + m + ":" + s;
}
setInterval(updateClock, 1000);
updateClock();
</script>

</body>
</html>
"""

# صفحة dashboard بعد login
dashboard_page = """
<!DOCTYPE html>
<html>
<head>
<title>Dashboard</title>
<style>
body { background:black; color:white; text-align:center; font-family:Arial; }
h1 { font-size:50px; margin-top:100px; }
</style>
</head>
<body>
<h1>🔥 Welcome Admin 🔥</h1>
<p>Login success!</p>
</body>
</html>
"""

@app.route("/", methods=["GET","POST"])
def home():
    message = ""
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username == "admin" and password == "admin":
            return redirect(url_for("dashboard"))
        else:
            message = "❌ Wrong username or password"
    return render_template_string(login_page, message=message)

@app.route("/digital")
def dashboard():
    return dashboard_page

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
