import { useState, useEffect, useRef } from "react";
import axios from "axios";
import {
  FiSend,
  FiMic,
  FiUpload,
  FiHeart,
  FiMessageSquare,
  FiFileText,
  FiClock,
  FiBookmark,
  FiSettings,
  FiHelpCircle,
} from "react-icons/fi";

function App() {

  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [file, setFile] = useState(null);
  const [reportResult, setReportResult] = useState(null);

  const messagesEndRef = useRef(null);

  useEffect(() => {

    const saved =
      localStorage.getItem("messages");

    if(saved){

      setMessages(JSON.parse(saved));

    } else {

      setMessages([
        {
          role:"assistant",
          content:
          "Hello 👋 I am your Healthcare AI Assistant. How can I help you today?"
        }
      ]);
    }

  }, []);

  useEffect(() => {

    localStorage.setItem(
      "messages",
      JSON.stringify(messages)
    );

    scrollToBottom();

  }, [messages]);

  const scrollToBottom = () => {

    messagesEndRef.current?.scrollIntoView({
      behavior:"smooth"
    });
  };

  const sendMessage = async () => {

    if(!question.trim()) return;

    const updatedMessages = [

      ...messages,

      {
        role:"user",
        content:question
      }
    ];

    setMessages(updatedMessages);

    setLoading(true);

    try{

      const history =
        updatedMessages.map(
          msg =>
          `${msg.role}: ${msg.content}`
        );

      const res =
        await axios.post(
          "http://127.0.0.1:8000/ask",
          {
            question,
            chat_history: history
          }
        );

      setMessages([

        ...updatedMessages,

        {
          role:"assistant",
          content:res.data.answer
        }
      ]);

    }catch(error){

      alert("Backend connection failed");

    }

    setLoading(false);

    setQuestion("");
  };

  const startVoice = () => {

    const recognition =
      new window.webkitSpeechRecognition();

    recognition.lang = "en-US";

    recognition.onresult = (event) => {

      const text =
        event.results[0][0].transcript;

      setQuestion(text);
    };

    recognition.start();
  };

  const uploadReport = async () => {

    if(!file){

      alert("Select PDF");

      return;
    }

    const formData =
      new FormData();

    formData.append("file", file);

    try{

      const res =
        await axios.post(
          "http://127.0.0.1:8000/upload-report",
          formData
        );

      setReportResult(res.data);

    }catch(error){

      alert("Upload failed");
    }
  };

  return (

    <div className="app-container">

      <aside className="sidebar">

        <div className="logo">

          <div className="logo-icon">
            <FiHeart />
          </div>

          <div>
            <h2>Health AI</h2>
            <p>Assistant</p>
          </div>

        </div>

        <nav className="nav">

          <button className="nav-item active">
            <FiMessageSquare />
            <span>Chat Assistant</span>
          </button>

          <button className="nav-item">
            <FiFileText />
            <span>Upload Report</span>
          </button>

          <button className="nav-item">
            <FiClock />
            <span>History</span>
          </button>

          <button className="nav-item">
            <FiBookmark />
            <span>Saved</span>
          </button>

          <button className="nav-item">
            <FiSettings />
            <span>Settings</span>
          </button>

          <button className="nav-item">
            <FiHelpCircle />
            <span>Help & Support</span>
          </button>

        </nav>

        <div className="sidebar-footer">

          <div className="ai-card">

            <h3>AI-Powered</h3>
            <h2>Medical Assistant</h2>

            <p>
              Your personal healthcare companion powered by AI.
            </p>

          </div>

        </div>

      </aside>

      <main className="main-content">

        <div className="topbar">

          <div>

            <h1>
              Healthcare AI Assistant
            </h1>

            <p>
              AI-powered medical assistant
            </p>

          </div>

          <div className="online-status">
            ● AI Online
          </div>

        </div>

        <div className="feature-grid">

          <div className="feature-card">
            <h3>🩺 Symptom Checker</h3>
            <p>Describe symptoms and get AI insights</p>
          </div>

          <div className="feature-card">
            <h3>📄 Medical Reports</h3>
            <p>Upload and analyze medical reports</p>
          </div>

          <div className="feature-card">
            <h3>🚨 Emergency Info</h3>
            <p>Get guidance for urgent situations</p>
          </div>

        </div>

        <div className="chat-container">

          <div className="chat-header">
            💬 Chat with AI Assistant
          </div>

          <div className="messages">

            {
              messages.map((msg, index) => (

                <div
                  key={index}
                  className={
                    msg.role === "user"
                    ? "message user"
                    : "message bot"
                  }
                >

                  {msg.content}

                </div>
              ))
            }

            {
              loading && (

                <div className="message bot">

                  AI is typing...

                </div>
              )
            }

            <div ref={messagesEndRef}></div>

          </div>

          <div className="input-area">

            <input
              type="text"
              placeholder="Ask any healthcare question..."
              value={question}
              onChange={(e)=>
                setQuestion(e.target.value)
              }
            />

            <button
              className="voice-btn"
              onClick={startVoice}
            >
              <FiMic />
            </button>

            <button
              className="send-btn"
              onClick={sendMessage}
            >
              <FiSend />
            </button>

          </div>

        </div>

        <div className="upload-section">

          <div className="upload-title">
            <FiUpload />
            Upload Medical Report
          </div>

          <div className="upload-box">

            <input
              type="file"
              onChange={(e)=>
                setFile(e.target.files[0])
              }
            />

            <button onClick={uploadReport}>
              Upload
            </button>

          </div>

          {
            reportResult && (

              <div className="report-result">

                <h3>
                  AI Report Analysis
                </h3>

                {
                  reportResult.analysis.map(
                    (item,index)=>(

                      <p key={index}>
                        ✅ {item}
                      </p>
                    )
                  )
                }

              </div>
            )
          }

        </div>

      </main>

    </div>
  );
}

export default App;