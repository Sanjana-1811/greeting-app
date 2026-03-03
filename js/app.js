/**
 * Greeting App - Main logic
 */
(function () {
  'use strict';

  const input = document.getElementById('name-input');
  const button = document.getElementById('greet-btn');
  const output = document.getElementById('greeting-output');

  function getDisplayName() {
    const value = (input.value || '').trim();
    return value || 'Guest';
  }

  function updateGreeting() {
    const name = getDisplayName();
    output.textContent = `Hello ${name}`;
  }

  function handleGreet() {
    updateGreeting();
    if (window.GreetingAnimations) {
      window.GreetingAnimations.runRandom();
    }
  }

  if (button) {
    button.addEventListener('click', handleGreet);
  }

  if (input) {
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') handleGreet();
    });
  }

  window.GreetingApp = {
    getDisplayName,
    updateGreeting,
    handleGreet,
  };
})();
