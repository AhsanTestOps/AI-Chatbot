@echo off
call conda activate "C:\Users\ahsan\3D Objects\LangChain\venv"
cd /d "C:\Users\ahsan\3D Objects\LangChain"
python -m streamlit run chatbot\app.py
pause
