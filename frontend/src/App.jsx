import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [chunks, setChunks] = useState([]);
  const [loading, setLoading] = useState(false);

  const askQuestion = async () => {
    if (!question.trim()) return;

    setLoading(true);
    setAnswer("");
    setChunks([]);

    try {
      const res = await axios.post("http://127.0.0.1:5000/ask", {
        question: question,
      });

      setAnswer(res.data.answer);
      setChunks(res.data.chunks);
    } catch (error) {
      setAnswer("Error: Backend is not responding. Check Flask server.");
    }

    setLoading(false);
  };

  return (
    <div className="container">
      <h1>RAG Based Ai Teaching Assistant</h1>

      <input
        type="text"
        placeholder="Ask: where is continue keyword?"
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <button onClick={askQuestion}>
        {loading ? "Searching..." : "Search Answer"}
      </button>

      {answer && (
        <div className="answer">
          <h2>Answer</h2>
          <p>{answer}</p>
        </div>
      )}

      {chunks.length > 0 && (
        <div>
          <h2>Matched Video Chunks</h2>
          {chunks.map((chunk, index) => (
            <div className="card" key={index}>
              <h3>Video #{chunk.number}</h3>
              <p>{chunk.title}</p>
              <p>
                <b>Time:</b> {chunk.start}s - {chunk.end}s
              </p>
              <p>{chunk.text}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default App;