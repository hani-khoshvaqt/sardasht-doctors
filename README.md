# Sardasht Doctors

A simple, mobile-friendly web directory of doctors in Sardasht.

## Features
- Doctor list with specialty, address and working hours
- Search by name or specialty
- One-tap call button
- Right-to-left Persian interface

## Tech Stack
Python, Flask, SQLite, HTML, CSS

## Run Locally (Windows)
```
python -m venv venv
venv\Scripts\activate
pip install flask
python database.py
python seed.py
python app.py
```
Then open http://127.0.0.1:5000

## Note
The current data is sample data.

## Next Steps
- Add real, verified doctor information
- Deploy online