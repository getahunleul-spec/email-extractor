import re
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Email Extractor</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 40px auto; padding: 0 20px; }
        textarea { width: 100%; height: 200px; margin: 10px 0; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th, td { border: 1px solid #ccc; padding: 8px 12px; text-align: left; }
        th { background: #f0f0f0; }
        button { padding: 10px 20px; background: #007bff; color: white; border: none; cursor: pointer; border-radius: 4px; }
    </style>
</head>
<body>
    <h1>Email Extractor</h1>
    <form method="POST">
        <textarea name="text" placeholder="Paste your text here...">{{ input_text }}</textarea>
        <button type="submit">Extract Emails</button>
    </form>

    {% if emails is not none %}
        <h2>Found {{ emails|length }} email(s)</h2>
        {% if emails %}
        <table>
           <tr><th>Email Address</th></tr>
            {% for email in emails %}
            <tr><td>{{ email }}</td></tr>
            {% endfor %}
        </table>
        {% else %}
            <p>No email addresses found.</p>
        {% endif %}
    {% endif %}
</body>
</html>
"""

def extract_emails(text):
    pattern = r'[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}'
    return sorted(set(re.findall(pattern, text)))  # deduplicated + sorted

@app.route("/", methods=["GET", "POST"])
def index():
    emails = None
    input_text = ""
    if request.method == "POST":
        input_text = request.form.get("text", "")
        emails = extract_emails(input_text)
    return render_template_string(HTML, emails=emails, input_text=input_text)

import os
port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port, debug=False)
