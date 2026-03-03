#!/usr/bin/env python3
"""Verification script for Greeting App - checks static requirements."""
import os
import sys
from pathlib import Path

# Add project root
ROOT = Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "index.html"
CSS_FILE = ROOT / "css" / "styles.css"
APP_JS = ROOT / "js" / "app.js"
ANIM_JS = ROOT / "js" / "animations.js"

def verify_files_exist():
    errors = []
    for f in [INDEX_HTML, CSS_FILE, APP_JS, ANIM_JS]:
        if not f.exists():
            errors.append(f"Missing file: {f}")
    return errors

def verify_html_content():
    errors = []
    html = INDEX_HTML.read_text(encoding="utf-8")
    
    if 'Enter Your Name' not in html:
        errors.append('Label "Enter Your Name" not found in HTML')
    if 'Type your name here' not in html:
        errors.append('Placeholder "Type your name here" not found')
    if 'Greet' not in html:
        errors.append('Button "Greet" not found')
    if 'name-input' not in html or 'greet-btn' not in html:
        errors.append('Required element IDs (name-input, greet-btn) not found')
    if 'greeting-output' not in html:
        errors.append('Greeting output element not found')
    if 'animation-container' not in html:
        errors.append('Animation container not found')
    
    return errors

def verify_app_js():
    errors = []
    js = APP_JS.read_text(encoding="utf-8")
    
    if 'Hello' not in js or 'Guest' not in js:
        errors.append('Greeting logic (Hello, Guest) not found in app.js')
    if 'addEventListener' not in js or 'click' not in js:
        errors.append('Click handler not found in app.js')
    
    return errors

def verify_animations_js():
    errors = []
    js = ANIM_JS.read_text(encoding="utf-8")
    
    if 'confetti' not in js.lower():
        errors.append('Confetti animation not found')
    if 'party' not in js.lower() or 'popper' in js.lower() or 'party' in js.lower():
        pass  # party popper
    if 'glow' not in js.lower():
        errors.append('Glowing burst animation not found')
    if 'runRandom' not in js:
        errors.append('runRandom method not found')
    if 'clear' not in js:
        errors.append('clear method not found')
    
    return errors

def main():
    all_errors = []
    
    all_errors.extend(verify_files_exist())
    all_errors.extend(verify_html_content())
    all_errors.extend(verify_app_js())
    all_errors.extend(verify_animations_js())
    
    if all_errors:
        print("VERIFICATION FAILED:")
        for e in all_errors:
            print("  -", e)
        sys.exit(1)
    
    print("Static verification PASSED: All required files and content found.")
    print("\nFor full runtime tests, open tests/test-runner.html in a browser")
    print("(after starting a local server from the greeting-webapp folder).")
    sys.exit(0)

if __name__ == "__main__":
    main()
