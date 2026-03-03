# Greeting Web App

A modern greeting application with label, text input, "Greet" button, and three background animations (confetti, party popper, glowing burst). Each button click randomly triggers one animation; animations clear before the next one runs.

## Project Structure

```
greeting-webapp/
├── index.html          # Main app
├── css/
│   └── styles.css      # Styles
├── js/
│   ├── app.js          # Main logic
│   └── animations.js   # Confetti, party popper, glowing burst
├── tests/
│   └── test-runner.html # Browser-based test suite
└── README.md
```

## Features

- Label: "Enter Your Name"
- Text input with placeholder "Type your name here"
- "Greet" button
- Displays "Hello [name]" below button on click (or "Hello Guest" if empty)
- Three animations: confetti, party popper, glowing burst (one random per click)
- Animations do not overlap; previous animation clears before next

## Run the App

**Option 1 – npm dev server (auto-opens browser)**
```bash
cd greeting-webapp
npm install
npm run dev
```
This uses `live-server` on http://localhost:3000 and automatically opens your default browser.

**Option 2 – Open directly**
- Double-click `index.html` or open it in a browser.

**Option 3 – With a local server (Python, PHP, etc.)**
```bash
# If you have Python 3
python -m http.server 8080

# If you have PHP
php -S localhost:8080
```
Then open: http://localhost:8080

## Run Tests

**Option 1 - Python E2E tests (recommended):**
```bash
cd greeting-webapp
python -m http.server 8765
# In another terminal:
python tests/test_e2e.py
```

**Option 2 - Static verification:**
```bash
cd greeting-webapp
python tests/verify.py
```

**Option 3 - Browser test runner:**
1. Start a local server: `python -m http.server 8765`
2. Open: http://localhost:8765/tests/test-runner.html
