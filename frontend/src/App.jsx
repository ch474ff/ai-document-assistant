
import { useState } from "react";
import "./App.css";

function App() {
  const [documents, setDocuments] = useState([]);
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");

  return (
    <div className="app">
      <aside className="sidebar">
        <h2>DocuMind AI</h2>

        <button className="new-chat">
          + New Chat
        </button>

        <h4>Documents</h4>

        {documents.map((doc, index) => (
          <div className="document-item" key={index}>
            📄 {doc}
          </div>
        ))}

        <div className="sidebar-footer">
          AI Document Assistant
        </div>
      </aside>

      <main className="main">
        <header>
          <h2>AI Document Assistant</h2>
          <p>Ask questions about your documents</p>
        </header>

        <section className="chat">
          {messages.length === 0 ? (
            <div className="welcome">
              <h1>How can I help you?</h1>
              <p>Upload a document and start asking questions.</p>
            </div>
          ) : (
            messages.map((message, index) => (
              <div className="message" key={index}>
                <strong>{message.role}</strong>
                <p>{message.text}</p>
              </div>
            ))
          )}
        </section>

        <div className="input-area">
          <textarea
            placeholder="Ask something about your documents..."
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
          />

          <button
            onClick={() => {
              if (!question.trim()) return;

              setMessages([
                ...messages,
                { role: "You", text: question }
              ]);

              setQuestion("");
            }}
          >
            Send
          </button>
        </div>
      </main>
    </div>
  );
}

export default App;
