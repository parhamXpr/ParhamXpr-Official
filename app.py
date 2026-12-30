from flask import Flask, render_template_string

app = Flask(__name__)

page = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>PARHAM XPR</title>
</head>
<body>
<h1>سلام! به سایت PARHAM XPR خوش آمدید 🚀</h1>
<p>برنامه‌نویس | سازنده ربات | عاشق تکنولوژی</p>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(page)

if __name__ == "__main__":
    app.run()
