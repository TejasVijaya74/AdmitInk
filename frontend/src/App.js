import React, { useState, useEffect, useRef } from 'react';
import './App.css'; // Assume standard chat styling

const API_URL = process.env.REACT_APP_API_URL || "http://localhost:8000";

function App() {
  const [userId] = useState("student_" + Math.random().toString(36).substr(2, 9));
  const [messages, setMessages] = useState([
    { sender: "agent", text: "Hi! I'm AdmitInk. Tell me a bit about yourself to get started." }
  ]);
  const [input, setInput] = useState("");
  const [currentPhase, setCurrentPhase] = useState("mining"); // mining, structuring, writer
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(scrollToBottom, [messages]);

  const sendMessage = async () => {
    if (!input.trim()) return;

    const userMsg = { sender: "user", text: input };
    setMessages((prev) => [...prev, userMsg]);
    setInput("");
    setIsLoading(true);

    try {
      const response = await fetch(`${API_URL}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ user_id: userId, message: userMsg.text })
      });
      
      const data = await response.json();
      
      // Handle the specific phases from your Python backend
      if (data.phase === "structuring") {
         // Special UI logic could go here (e.g., show an "Approve Outline" button)
         setMessages((prev) => [...prev, { 
           sender: "agent", 
           text: "I've created an outline based on your stories. Please review it below.",
           isSpecial: true 
         }]);
      }

      setMessages((prev) => [...prev, { sender: "agent", text: data.response }]);
      setCurrentPhase(data.phase);

    } catch (error) {
      setMessages((prev) => [...prev, { sender: "system", text: "Error connecting to agent." }]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="chat-header">
        <h1>AdmitInk 🎓</h1>
        <span className="badge">{currentPhase.toUpperCase()} PHASE</span>
      </header>

      <div className="chat-window">
        {messages.map((msg, idx) => (
          <div key={idx} className={`message ${msg.sender}`}>
            <div className="bubble">
              {msg.text.split('\n').map((line, i) => <p key={i}>{line}</p>)}
            </div>
          </div>
        ))}
        {isLoading && <div className="message agent"><div className="typing-indicator">Thinking...</div></div>}
        <div ref={messagesEndRef} />
      </div>

      <div className="input-area">
        <textarea 
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && !e.shiftKey && sendMessage()}
          placeholder="Type your memory here..."
          disabled={isLoading}
        />
        <button onClick={sendMessage} disabled={isLoading}>Send ➢</button>
      </div>
    </div>
  );
}

export default App;
