# ml-flask-app

A cool kid‑friendly web application that lets children add two or three numbers together. The app uses a simple Flask backend and a playful HTML/JavaScript front‑end.

## Features
- Friendly UI with big buttons and easy‑to‑read inputs.
- Supports adding two numbers (mandatory) and an optional third number.
- Instant result displayed without page reload.
- Python function `add(x, y)` (provided snippet) used for the calculation.

## How it works
- **Frontend** (`index.html`) presents a form where kids can type numbers.
- When the form is submitted, JavaScript sends a JSON POST request to `/add`.
- **Backend** (`app.py`) receives the numbers, uses the `add` function to compute the sum, and returns it as JSON.
- The result is shown on the page.

## Setup & Run

```bash
# Clone the repository (if hosted)
git clone https://github.com/yourusername/ml-flask-app.git
cd ml-flask-app

# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # On Windows use `venv\\Scripts\\activate`

# Install dependencies
pip install -r requirements.txt

# Start the app
python app.py
```

Open a browser and go to `http://127.0.0.1:5000/`. Have fun adding numbers!

## License
This project is licensed under the MIT License – feel free to use and share!