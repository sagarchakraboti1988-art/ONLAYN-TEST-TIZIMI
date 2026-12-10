from flask import Flask, request, render_template_string

app = Flask(name)

questions = [
    {
        "question": "2 + 2 = ?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    },
    {
        "question": "5 * 6 = ?",
        "options": ["25", "30", "35", "40"],
        "answer": "30"
    },
    {
        "question": "√81 = ?",
        "options": ["7", "8", "9", "10"],
        "answer": "9"
    },
    {
        "question": "12² = ?",
        "options": ["124", "144", "154", "164"],
        "answer": "144"
    },
    {
        "question": "15 + 25 = ?",
        "options": ["35", "40", "45", "50"],
        "answer": "40"
    }
]

HTML = """
<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Online Test Tizimi</title>
<style>
body {
    font-family: Arial;
    background: #eef2f7;
    padding: 30px;
}
.container {
    max-width: 650px;
    margin: auto;
    background: white;
    padding: 25px;
    border-radius: 15px;
}
h1 { color: #174ea6; text-align: center; }
.question {
    padding: 15px;
    margin: 15px 0;
    background: #f2f5fa;
    border-radius: 10px;
}
button {
    background: #174ea6;
    color: white;
    padding: 13px 25px;
    border: none;
    border-radius: 8px;
    cursor: pointer;
}
.result {
    text-align: center;
    font-size: 22px;
    color: green;
}
</style>
</head>
<body>
<div class="container">
<h1>ONLINE TEST TIZIMI</h1>
<p>Matematika fanidan bilimlaringizni sinab ko'ring!</p>

{% if score is none %}
<form method="POST">
{% for q in questions %}
{% set q_index = loop.index0 %}
<div class="question">
<b>{{ loop.index }}. {{ q.question }}</b><br><br>
{% for option in q.options %}
<label>
<input type="radio" name="q{{ q_index }}"
value="{{ option }}" required>
{{ option }}
</label><br>
{% endfor %}
</div>
{% endfor %}
<button type="submit">Natijani hisoblash</button>
</form>
{% else %}
<div class="result">
<h2>Test yakunlandi!</h2>
<p>Natijangiz: {{ score }} / {{ total }}</p>
<p>{{ score * 100 // total }}%</p>
</div>
<a href="/">Testni qayta ishlash</a>
{% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    score = None

    if request.method == "POST":
        score = 0
        for i, q in enumerate(questions):
            if request.form.get(f"q{i}") == q["answer"]:
                score += 1

    return render_template_string(
        HTML,
        questions=questions,
        score=score,
        total=len(questions)
    )

if name == "main":
    app.run(debug=True)
