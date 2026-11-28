// vfx.js (free kit): atmosphere on the plate — light, rain, dust. Same contract as mg.js: a list
// of specs, one draw(t) each, screen-blended over the still, and never a CSS transition.
//
//   const fx = VFX.mount($('fx'), [
//     { kind: 'sweep', at: 3.20, dur: 1.10 },
//     { kind: 'rain',  at: 0, speed: 1150, n: 110 },
//     { kind: 'motes', at: 0, n: 70, drift: 26 },
//   ], DUR);
//
// Do not give it a timeline or an hf-seek listener of its own: draw it from the scene's driver,
//   const mg = VFX.mount($('mg'), [...], DUR);
//   const tl = S.driver(DUR, (t) => { mg.update(t); });
// A second listener costs a captured frame — measured on the Allante, it made one frame of a
// 124-frame scene render the camera a frame behind, which the scan reports as a pop.
//
// These sit on top of a photograph that already carries grain and a vignette from BROLL, so they
// are built to be seen at 430 px without becoming a flash: a wide, warm specular band rather than
// a thin white line, streaks thick enough to read, dust large enough to catch. If a sweep reads as
// a strobe instead of light crossing the paint, the gain is too high — the scan reports that too.
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const { clamp, seg, E, mulberry32 } = STAGE;
  const BONE = '#F5EFE6';
  const W = 1080, H = 1920;

  function svg(w, h) {
    const s = document.createElementNS(NS, 'svg');
    s.setAttribute('width', w); s.setAttribute('height', h);
    s.setAttribute('viewBox', `0 0 ${w} ${h}`);
    s.style.cssText = 'position:absolute;left:0;top:0;pointer-events:none;';
    return s;
  }

  // ---------- sweep: a specular band crossing the bodywork once ----------
  // Screen blend, skewed, with a soft envelope so the band never switches on or off.
  function sweep(root, o) {
    const band = document.createElement('div');
    const w = o.bandW || 420;
    band.style.cssText = ['position:absolute', 'top:-10%', 'left:0', 'height:120%',
      `width:${w}px`, 'pointer-events:none', 'mix-blend-mode:screen', 'opacity:0',
      'transform-origin:50% 50%', 'will-change:transform,opacity',
      'background:linear-gradient(90deg, rgba(255,246,232,0) 0%, rgba(255,244,226,0.16) 26%,' +
      ' rgba(255,250,240,0.34) 44%, rgba(255,252,244,0.52) 50%, rgba(255,250,240,0.34) 56%,' +
      ' rgba(255,244,226,0.16) 74%, rgba(255,246,232,0) 100%)',
    ].join(';');
    root.appendChild(band);
    const dur = o.dur || 1.1, from = o.from == null ? -w - 120 : o.from, to = o.to == null ? W + 120 : o.to;
    return (t) => {
      const u = clamp(seg(t, o.at, o.at + dur));
      band.style.transform = `translateX(${(from + (to - from) * E.inOutSine(u)).toFixed(1)}px) skewX(-16deg)`;
      band.style.opacity = (Math.sin(Math.PI * u) * (o.gain == null ? 0.85 : o.gain)).toFixed(3);
    };
  }

  // ---------- rain: deterministic streaks ----------
  function rain(root, o) {
    const n = o.n || 110, rnd = mulberry32(o.seed || 7), s = svg(W, H);
    const drops = [];
    for (let i = 0; i < n; i++) {
      const x = rnd() * (W + 240) - 120, sp = (o.speed || 1150) * (0.78 + rnd() * 0.5);
      const len = 70 + rnd() * 74, alpha = 0.22 + rnd() * 0.26, lw = 2.2 + rnd() * 2.0;
      const g = document.createElementNS(NS, 'line');
      g.setAttribute('x1', 0); g.setAttribute('y1', 0); g.setAttribute('x2', 3); g.setAttribute('y2', -len);
      g.setAttribute('stroke', BONE); g.setAttribute('stroke-width', lw.toFixed(2));
      g.setAttribute('opacity', alpha.toFixed(2));
      s.appendChild(g);
      drops.push({ x, sp, len, ph: rnd() * (H + len), g });
    }
    root.appendChild(s);
    const tilt = o.tilt == null ? 0.12 : o.tilt;   // radians off vertical
    return (t) => {
      const fade = o.fadeIn == null ? 1 : Math.min(1, clamp(seg(t, o.at || 0, (o.at || 0) + o.fadeIn)));
      s.setAttribute('opacity', fade.toFixed(2));
      for (const d of drops) {
        const y = ((d.ph + t * d.sp) % (H + d.len)) - d.len;
        d.g.setAttribute('transform',
          `translate(${d.x.toFixed(1)} ${(H - y).toFixed(1)}) rotate(${(tilt * 57.2958).toFixed(1)})`);
      }
    };
  }

  // ---------- motes: air you can see in a shaft of light ----------
  function motes(root, o) {
    const n = o.n || 70, rnd = mulberry32(o.seed || 11), s = svg(W, H);
    const dots = [];
    for (let i = 0; i < n; i++) {
      const c = document.createElementNS(NS, 'circle');
      const r = 2.0 + rnd() * 3.4;
      c.setAttribute('r', r.toFixed(2));
      c.setAttribute('fill', o.red ? '#E8412B' : BONE);
      c.setAttribute('opacity', (0.18 + rnd() * 0.26).toFixed(2));
      s.appendChild(c);
      dots.push({ x: rnd() * W, y: rnd() * H, r, ph: rnd() * 6.283, sw: 0.4 + rnd() * 1.1 });
    }
    root.appendChild(s);
    const drift = o.drift == null ? 26 : o.drift;
    return (t) => {
      for (const d of dots) {
        const y = mod(d.y - t * drift, H);
        const x = d.x + Math.sin(t * d.sw + d.ph) * 9;
        d.c.setAttribute('cx', x.toFixed(1));
        d.c.setAttribute('cy', y.toFixed(1));
      }
    };
  }
  const mod = (a, b) => ((a % b) + b) % b;

  const KINDS = { sweep, rain, motes };
  // Light falls on the subject, so it goes under the type; weather is between the lens and the
  // frame, so it goes over everything. A spec can override with { layer: 'behind' | 'front' }.
  const BACK = { sweep: true };

  function mount(roots, items, dur) {
    const draws = [];
    (items || []).forEach((spec, i) => {
      const make = KINDS[spec.kind];
      if (!make) { console.warn('VFX: no kind', spec.kind); return; }
      const back = spec.layer ? spec.layer === 'behind' : !!BACK[spec.kind];
      const root = back ? roots.behind : roots.front;
      if (!root) { console.warn('VFX: no', back ? 'behind' : 'front', 'layer for', spec.kind); return; }
      draws.push(make(root, Object.assign({ uid: i }, spec)));
    });
    return { duration: dur, update(t) { for (const d of draws) d(t); } };
  }

  window.VFX = { mount, KINDS };
})();
