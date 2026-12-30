(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  document.querySelectorAll('canvas[data-waves]').forEach(c => {
    const x = c.getContext('2d');
    const opt = (k, d) => Number(c.dataset[k] ?? d);
    const mode = c.dataset.waves;
    let W = 0, H = 0, t = 0, last = 0, id = 0, seen = false;

    const y = (u, p) => {
      const A = H * opt('amp', 22) / 100, T = Math.PI * 2;
      if (mode === 'flujo') return H * (.15 + .7 * p) + A * .45 * Math.sin(u * T * 1.4 - t * 1.5 + p * 3);
      if (mode === 'ducto') return H / 2 + (p - .5) * H * .56 + A * .3 * Math.sin(u * T * 2 - t * 2 + p * 9) * Math.sin(p * Math.PI);
      return H / 2 + A * Math.sin(u * T * 1.2 + t + p * 2.6) * Math.cos(u * T * .55 - t * .6 + p * 1.4);
    };

    const draw = () => {
      const n = Math.max(2, Math.round(opt('lines', 28) * (W < 600 ? .6 : 1)));
      x.clearRect(0, 0, W, H);
      x.lineWidth = .8;
      x.strokeStyle = getComputedStyle(c).getPropertyValue('--kpi-orange').trim() || '#ff7a00';
      for (let i = 0; i < n; i++) {
        const p = i / (n - 1);
        x.globalAlpha = opt('opacity', 45) / 100 * (.35 + .65 * Math.sin(p * Math.PI));
        x.beginPath();
        x.moveTo(0, y(0, p));
        for (let s = 1; s <= 100; s++) x.lineTo(s / 100 * W, y(s / 100, p));
        x.stroke();
      }
    };

    const frame = now => {
      t += Math.min(now - last, 50) / 1000 * opt('speed', 35) / 60;
      last = now;
      draw();
      id = requestAnimationFrame(frame);
    };

    const sync = () => {
      cancelAnimationFrame(id);
      if (seen && !still.matches) { last = performance.now(); id = requestAnimationFrame(frame); }
      else draw();
    };

    new ResizeObserver(() => {
      const d = Math.min(devicePixelRatio || 1, 2);
      W = c.clientWidth; H = c.clientHeight;
      c.width = W * d; c.height = H * d;
      x.setTransform(d, 0, 0, d, 0, 0);
      draw();
    }).observe(c);
    new IntersectionObserver(e => { seen = e[e.length - 1].isIntersecting; sync(); }).observe(c);
    still.addEventListener('change', sync);
  });
})();
