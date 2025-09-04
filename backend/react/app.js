//-----------------------------------------------------------------------
//  paste this code in your creates react files and run using npm start
//-----------------------------------------------------------------------

import axios from "axios";
import React, { useState } from "react";
import "./App.css"; // We'll style it separately

export default function Chatbot() {
 
  const [input, setInput] = useState("");
  const [chat, setChat] = useState([]);
console.log(chat);
  const sendMessage = async () => {
    if (!input.trim()) return;

    // Add user message
    const newMessages = { sender: "You", text: input };
    setChat(prev => [...prev, newMessages]);
    // setChat(newMessages);
          console.log(input);

    try {
      const res = await axios.post('http://localhost:8000/chat', { message: input });
      setTimeout(() => {
        setChat(prev => [...prev,{ sender: "🤖", text: res.data.response }
        ]);
      }, 800);
    } catch (err) {
      setChat(prev => [...prev, { sender: "🤖", text: "Error: Couldn't connect to backend." }]);
    }
    setInput("");
  };

  return (
    <div className="chat-container">
      <header className="chat-header">
        <h2>💬 Copilot</h2>
        <span className="status online">● Online</span>
      </header>

      <div className="chat-window">
        
        {chat.map((msg, idx) => (
          <div
          key={idx}
          className={`chat-msg ${msg.sender === "You" ? "user" : "bot"}`}
          >
            <strong>{msg.sender}:</strong> {msg.text}
          </div>
        ))}
      </div>

      <div className="input-area">
        <input
          type="text"
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={e => e.key === 'Enter' && sendMessage()}
          placeholder="Type your message..."
        />
        <button className="send" onClick={sendMessage}>➤</button>
      </div>
    </div>
  );
}
