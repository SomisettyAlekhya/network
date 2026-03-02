Installation & Setup
1) Create a Virtual Environment
   python -m venv venv

2) Activate the Virtual Environment

Windows

venv\Scripts\activate

3) Install Dependencies

If using requirements.txt:

pip install -r requirements.txt

4) Start Packet Capture

Open Terminal 1

Run:
python capture.py

5) Start Dashboard

Open Terminal 2

Run:
streamlit run dashboard.py

6) Open in Browser

Go to:
http://localhost:8501

7) Test the System

Open multiple websites

Generate network traffic

You will see logs updating and suspicious activity detection in real time.