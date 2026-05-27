import { useState } from "react";
import {
  Upload,
  Send,
  FileText,
  Bot,
  User,
  Trash2,
} from "lucide-react";

export default function App() {
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState([
    {
      role: "bot",
      text: "Hello 👋 Upload a PDF and ask questions about it.",
    },
  ]);

  const handleSend = () => {
    if (!input.trim()) return;

    const userMessage = {
      role: "user",
      text: input,
    };

    const botMessage = {
      role: "bot",
      text: "This is a demo response from DocMind AI 🚀",
    };

    setMessages((prev) => [...prev, userMessage, botMessage]);
    setInput("");
  };

  return (
    <div className="min-h-screen bg-black text-white flex">
      
      {/* Sidebar */}
      <div className="w-72 bg-zinc-900 border-r border-zinc-800 p-4 flex flex-col">
        
        <div className="flex items-center gap-2 text-2xl font-bold mb-6">
          <Bot className="text-blue-500" />
          <span>DocMind</span>
        </div>

        <button className="bg-blue-600 hover:bg-blue-700 transition rounded-xl p-3 flex items-center justify-center gap-2">
          <Upload size={18} />
          Upload PDF
        </button>

        <div className="mt-6">
          <div className="bg-zinc-800 rounded-xl p-3 flex items-center gap-2">
            <FileText size={18} />
            <span className="truncate">Resume.pdf</span>
          </div>
        </div>
      </div>

      {/* Chat Section */}
      <div className="flex-1 flex flex-col">
        
        {/* Header */}
        <div className="border-b border-zinc-800 p-4 text-xl font-semibold">
          AI PDF Chatbot
        </div>

        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-6 space-y-4">
          {messages.map((msg, index) => (
            <div
              key={index}
              className={`flex ${
                msg.role === "user"
                  ? "justify-end"
                  : "justify-start"
              }`}
            >
              <div
                className={`max-w-[70%] p-4 rounded-2xl ${
                  msg.role === "user"
                    ? "bg-blue-600"
                    : "bg-zinc-800"
                }`}
              >
                <div className="flex items-start gap-2">
                  {msg.role === "bot" ? (
                    <Bot size={18} />
                  ) : (
                    <User size={18} />
                  )}

                  <p>{msg.text}</p>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Input */}
        <div className="border-t border-zinc-800 p-4">
          <div className="flex gap-3">
            
            <input
              type="text"
              placeholder="Ask something about your PDF..."
              value={input}
              onChange={(e) => setInput(e.target.value)}
              className="flex-1 bg-zinc-900 border border-zinc-700 rounded-xl px-4 py-3 outline-none"
            />

            <button
              onClick={handleSend}
              className="bg-blue-600 hover:bg-blue-700 transition p-3 rounded-xl"
            >
              <Send size={18} />
            </button>

            <button className="bg-red-600 hover:bg-red-700 transition p-3 rounded-xl">
              <Trash2 size={18} />
            </button>

          </div>
        </div>

      </div>
    </div>
  );
}