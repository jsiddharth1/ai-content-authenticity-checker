from flask import Flask, request, jsonify
from agents.agents import image_agent, text_agent, decision_agent

app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['file']

    img = image_agent(file)
    txt = text_agent(file)

    final, verdict = decision_agent(img["image_score"], txt["text_score"])

    return jsonify({
        "image_score": img["image_score"],
        "text_score": txt["text_score"],
        "final_score": final,
        "verdict": verdict,
        "explanation": [
            "Basic prototype detection",
            "Scores generated using AI agents",
            "Extend with real models for accuracy"
        ]
    })

if __name__ == "__main__":
    app.run(debug=True)
