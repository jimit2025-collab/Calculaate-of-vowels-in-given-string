from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    text = ""
    
    if request.method == "POST":
        text = request.form.get("text_input", "")
        result = sum(1 for char in text if char in "aeiou")
        
    return render_template("index.html", count=result, original_text=text)

if __name__ == "__main__":
    app.run(debug=True)