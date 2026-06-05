from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import requests
import numpy as np
import joblib

app = Flask(__name__)
CORS(app)

df = joblib.load("embeddings.joblib")

def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })
    return r.json()["embeddings"]

def inference(prompt):
    r = requests.post("http://localhost:11434/api/generate", json={
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False
    })
    return r.json()["response"]

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    incoming_query = data["question"]

    question_embedding = create_embedding([incoming_query])[0]

    similarities = cosine_similarity(
        np.vstack(df["embedding"]),
        [question_embedding]
    ).flatten()

    max_index = similarities.argsort()[::-1][:3]
    new_df = df.loc[max_index]

    prompt = f'''I am teaching python. here are video subtitle chunks:
{new_df[["title", "number", "start", "end", "text"]].to_json(orient="records")}

Question:
"{incoming_query}"

Answer where this topic is taught, video number, timestamp, and guide the user.
'''

    answer = inference(prompt)

    return jsonify({
        "answer": answer,
        "chunks": new_df[["title", "number", "start", "end", "text"]].to_dict(orient="records")
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)