#!/usr/bin/env python3
"""E2E tests for Greeting App using Playwright."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = "http://localhost:8765"

def run_tests():
    with sync_playwright() as p:
        headless = os.getenv("HEADLESS", "1") != "0"
        browser = p.chromium.launch(headless=headless)
        page = browser.new_page()
        passed = 0
        failed = 0

        try:
            page.goto(f"{BASE_URL}/index.html", wait_until="networkidle", timeout=10000)
        except Exception as e:
            print(f"FAIL: Could not load app: {e}")
            print("Make sure the server is running: python -m http.server 8765")
            browser.close()
            return 1

        # Test 1: Label "Enter Your Name"
        try:
            label = page.locator("label:has-text('Enter Your Name')").first
            if label.count() > 0:
                print("PASS: Label 'Enter Your Name' is displayed")
                passed += 1
            else:
                print("FAIL: Label 'Enter Your Name' not found")
                failed += 1
        except Exception as e:
            print(f"FAIL: Label check - {e}")
            failed += 1

        # Test 2: Input with placeholder
        try:
            input_elem = page.locator("#name-input")
            if input_elem.get_attribute("placeholder") == "Type your name here":
                print("PASS: Text input has placeholder 'Type your name here'")
                passed += 1
            else:
                print("FAIL: Placeholder not found or incorrect")
                failed += 1
        except Exception as e:
            print(f"FAIL: Input placeholder - {e}")
            failed += 1

        # Test 3: Button labeled "Greet"
        try:
            btn = page.locator("#greet-btn")
            if btn.text_content().strip() == "Greet":
                print("PASS: Button labeled 'Greet' exists")
                passed += 1
            else:
                print("FAIL: Button text incorrect")
                failed += 1
        except Exception as e:
            print(f"FAIL: Button - {e}")
            failed += 1

        # Test 4: Greeting displays on click
        try:
            input_elem.fill("Alice")
            page.locator("#greet-btn").click()
            output = page.locator("#greeting-output").text_content().strip()
            if output == "Hello Alice":
                print("PASS: Greeting displays 'Hello Alice' on click")
                passed += 1
            else:
                print(f"FAIL: Expected 'Hello Alice', got '{output}'")
                failed += 1
        except Exception as e:
            print(f"FAIL: Greeting display - {e}")
            failed += 1

        # Test 5: Empty name shows "Hello Guest"
        try:
            page.locator("#name-input").fill("")
            page.locator("#greet-btn").click()
            output = page.locator("#greeting-output").text_content().strip()
            if output == "Hello Guest":
                print("PASS: Empty name shows 'Hello Guest'")
                passed += 1
            else:
                print(f"FAIL: Expected 'Hello Guest', got '{output}'")
                failed += 1
        except Exception as e:
            print(f"FAIL: Empty name - {e}")
            failed += 1

        # Test 6: Animation container exists
        try:
            container = page.locator("#animation-container")
            if container.count() > 0:
                print("PASS: Animation container exists")
                passed += 1
            else:
                print("FAIL: Animation container not found")
                failed += 1
        except Exception as e:
            print(f"FAIL: Animation container - {e}")
            failed += 1

        # Test 7: Click triggers animation (container gets children)
        try:
            page.locator("#greet-btn").click()
            page.wait_for_timeout(200)
            container = page.locator("#animation-container")
            children_count = page.evaluate("document.getElementById('animation-container').children.length")
            if children_count > 0:
                print("PASS: Animation triggered on click")
                passed += 1
            else:
                print("FAIL: Animation not triggered (container empty)")
                failed += 1
        except Exception as e:
            print(f"FAIL: Animation trigger - {e}")
            failed += 1

        # Test 8: GreetingAnimations available
        try:
            has_run_random = page.evaluate("typeof window.GreetingAnimations !== 'undefined' && typeof window.GreetingAnimations.runRandom === 'function'")
            if has_run_random:
                print("PASS: GreetingAnimations.runRandom available")
                passed += 1
            else:
                print("FAIL: GreetingAnimations.runRandom not found")
                failed += 1
        except Exception as e:
            print(f"FAIL: GreetingAnimations - {e}")
            failed += 1

        # Test 9: Animations clear properly
        try:
            page.evaluate("window.GreetingAnimations.clear()")
            count_before = page.evaluate("document.getElementById('animation-container').children.length")
            page.evaluate("window.GreetingAnimations.runRandom()")
            page.wait_for_timeout(300)
            count_during = page.evaluate("document.getElementById('animation-container').children.length")
            page.evaluate("window.GreetingAnimations.clear()")
            page.wait_for_timeout(100)
            count_after = page.evaluate("document.getElementById('animation-container').children.length")
            if count_during > 0 and count_after == 0:
                print("PASS: Animations clear properly (no overlap)")
                passed += 1
            else:
                print(f"FAIL: Clear behavior - during={count_during}, after={count_after}")
                failed += 1
        except Exception as e:
            print(f"FAIL: Animation clear - {e}")
            failed += 1

        browser.close()
        print(f"\n--- Total: {passed + failed} | Passed: {passed} | Failed: {failed} ---")
        return 1 if failed > 0 else 0

if __name__ == "__main__":
    import sys
    sys.exit(run_tests())
