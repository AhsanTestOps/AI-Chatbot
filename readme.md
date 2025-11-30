# 🤖 AI Chatbot with Gemini

A conversational AI chatbot built with Google's Gemini AI and Streamlit.

## 🌟 Features

- 💬 Real-time chat interface
- 🧠 Powered by Google Gemini 2.5 Flash
- 📝 Chat history preservation
- 🎨 Clean and modern UI
- ⚡ Fast and responsive

## 🚀 Quick Start

### Prerequisites

- Python 3.13+
- Google Gemini API key ([Get one here](https://aistudio.google.com/apikey))

### Installation

1. Clone the repository:
```bash
git clone https://github.com/AhsanTestOps/AI-Chatbot.git
cd AI-Chatbot
```

2. Create and activate a virtual environment:
```bash
# Using conda
conda create -p venv python=3.13
conda activate ./venv

# Or using venv
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the root directory:
```env
GOOGLE_API_KEY=your_api_key_here
```

### Running the Application

```bash
streamlit run chatbot/app.py
```

The app will open in your browser at `http://localhost:8501`

## 📁 Project Structure

```
AI-Chatbot/
├── chatbot/
│   └── app.py           # Main Streamlit application
├── .env                 # Environment variables (not in repo)
├── .gitignore          # Git ignore rules
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🛠️ Technologies Used

- **Streamlit** - Web framework
- **Google Generative AI** - Gemini AI model
- **Python-dotenv** - Environment variable management

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 👨‍💻 Author

**Ahsan**
- GitHub: [@AhsanTestOps](https://github.com/AhsanTestOps)

## ⭐ Show your support

Give a ⭐️ if you like this project!