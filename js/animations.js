/**
 * Animation system for greeting app.
 * Three effects: confetti, party popper, glowing burst.
 * Only one runs per click; previous animation is cleared before next.
 */
(function () {
  'use strict';

  const container = document.getElementById('animation-container');
  const DURATIONS = {
    confetti: 3000,
    partyPopper: 2500,
    glowingBurst: 2000,
  };

  let activeTimeout = null;

  function clear() {
    if (container) container.innerHTML = '';
    if (activeTimeout) {
      clearTimeout(activeTimeout);
      activeTimeout = null;
    }
  }

  function confetti() {
    const colors = ['#7c5cff', '#ff5c7c', '#5cff7c', '#ffb35c', '#5cb3ff'];
    const count = 80;

    for (let i = 0; i < count; i++) {
      const x = (Math.random() - 0.5) * 800;
      const y = (Math.random() - 0.5) * 600;
      const r = Math.random() * 360;
      const el = document.createElement('div');
      el.className = 'confetti-piece';
      el.style.cssText = `
        position: absolute;
        left: 50%;
        top: 50%;
        width: 10px;
        height: 10px;
        background: ${colors[Math.floor(Math.random() * colors.length)]};
        border-radius: ${Math.random() > 0.5 ? '50%' : '2px'};
        animation: confetti-fly-${i} 2.5s ease-out forwards;
        animation-delay: ${Math.random() * 0.3}s;
      `;
      const style = document.createElement('style');
      style.textContent = `
        @keyframes confetti-fly-${i} {
          0% { transform: translate(-50%, -50%) translate(0, 0) rotate(0deg); opacity: 1; }
          100% { transform: translate(-50%, -50%) translate(${x}px, ${y}px) rotate(${r}deg); opacity: 0; }
        }
      `;
      document.head.appendChild(style);
      setTimeout(function () { style.remove(); }, 3000);
      container.appendChild(el);
    }
  }

  function partyPopper() {
    // Confetti-style party popper: pieces burst from top and fall down
    const particleCount = 80;
    const colors = ['#ff5c7c', '#5cff7c', '#5cb3ff', '#ffb35c', '#7c5cff'];

    for (let i = 0; i < particleCount; i++) {
      const startX = 10 + Math.random() * 80; // percentage across width
      const endX = startX + (Math.random() - 0.5) * 10; // slight horizontal drift
      const delay = Math.random() * 0.3;
      const duration = 2 + Math.random() * 0.7;

      const el = document.createElement('div');
      el.style.cssText = `
        position: fixed;
        left: ${startX}vw;
        top: -5vh;
        width: 10px;
        height: 18px;
        background: ${colors[i % colors.length]};
        border-radius: 4px;
        transform-origin: center;
        opacity: 0;
        animation: party-fall-${i} ${duration}s cubic-bezier(0.2, 0.5, 0.4, 1) ${delay}s forwards;
      `;

      const style = document.createElement('style');
      style.textContent = `
        @keyframes party-fall-${i} {
          0% {
            transform: translate3d(0, 0, 0) rotate(0deg);
            opacity: 0;
          }
          10% {
            opacity: 1;
          }
          60% {
            transform: translate3d(${(endX - startX) * 0.5}vw, 55vh, 0) rotate(${Math.random() * 360}deg);
            opacity: 1;
          }
          100% {
            transform: translate3d(${endX - startX}vw, 110vh, 0) rotate(${180 + Math.random() * 360}deg);
            opacity: 0;
          }
        }
      `;
      document.head.appendChild(style);
      setTimeout(function () { style.remove(); }, (duration + delay + 0.5) * 1000);
      container.appendChild(el);
    }
  }

  function glowingBurst() {
    const ringCount = 5;
    for (let i = 0; i < ringCount; i++) {
      const ring = document.createElement('div');
      ring.className = 'glow-ring';
      ring.style.cssText = `
        position: absolute;
        left: 50%;
        top: 50%;
        width: 60px;
        height: 60px;
        margin-left: -30px;
        margin-top: -30px;
        border: 3px solid rgba(124, 92, 255, 0.8);
        border-radius: 50%;
        transform: translate(-50%, -50%);
        animation: glow-burst 1.8s ease-out forwards;
        animation-delay: ${i * 0.15}s;
      `;
      container.appendChild(ring);
    }

    const core = document.createElement('div');
    core.style.cssText = `
      position: absolute;
      left: 50%;
      top: 50%;
      width: 40px;
      height: 40px;
      margin-left: -20px;
      margin-top: -20px;
      background: radial-gradient(circle, rgba(124, 92, 255, 0.9) 0%, transparent 70%);
      border-radius: 50%;
      transform: translate(-50%, -50%);
      animation: glow-core 1.5s ease-out forwards;
    `;
    container.appendChild(core);
  }

  function injectStyles() {
    if (document.getElementById('greeting-anim-styles')) return;
    const style = document.createElement('style');
    style.id = 'greeting-anim-styles';
    style.textContent = `
      @keyframes glow-burst {
        0% { transform: translate(-50%, -50%) scale(0); opacity: 1; }
        100% { transform: translate(-50%, -50%) scale(8); opacity: 0; }
      }
      @keyframes glow-core {
        0% { transform: translate(-50%, -50%) scale(0); opacity: 1; }
        50% { opacity: 1; }
        100% { transform: translate(-50%, -50%) scale(3); opacity: 0; }
      }
    `;
    document.head.appendChild(style);
  }

  const effects = [confetti, partyPopper, glowingBurst];
  const durations = [DURATIONS.confetti, DURATIONS.partyPopper, DURATIONS.glowingBurst];

  window.GreetingAnimations = {
    runRandom() {
      injectStyles();
      clear();
      const idx = Math.floor(Math.random() * 3);
      effects[idx]();
      activeTimeout = setTimeout(clear, durations[idx]);
    },
    runEffect(index) {
      if (index >= 0 && index <= 2) {
        injectStyles();
        clear();
        effects[index]();
        activeTimeout = setTimeout(clear, durations[index]);
      }
    },
    clear,
  };
})();
