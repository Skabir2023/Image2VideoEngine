// mg.js (free kit): motion graphics on the plate — the beats a photograph cannot say.
// One call per scene, a list of specs, and every element is a pure function of t, so any frame
// renders on its own. Nothing animates by CSS transition; the timeline calls draw(t).
//
//   const mg = MG.mount($('mg'), [
//     { kind: 'route', top: 800, from: 'TURIN', to: 'DETROIT', at: 8.10, dur: 1.30 },
//     { kind: 'bars',  top: 800, at: 4.05, rows: [{ label: '$54,700', v: 54700, red: true },
//                                                  { label: '$21,316', v: 21316 }], note: '2.57×' },
//     { kind: 'grid',  top: 790, cols: 8, rows: 7, at: 10.40, step: 0.016 },
//     { kind: 'line',  top: 800, at: 14.50, ticks: 26 },
//     { kind: 'tally', top: 800, at: 21.03, bars: 7 },
//     { kind: 'count', top: 1080, at: 1.86, to: 1500000, round: 1000, bars: 15,
//                       kicker: 'VEHICLES RECALLED', note: '15 BARS · 100,000 CARS EACH' },
//     { kind: 'rows',  top: 1250, at: 0.90, rows: ['RECKLESS HOMICIDE', 'RECKLESS HOMICIDE'],
//                       note: 'SEPTEMBER 1978 · THE STATE’S THREE COUNTS' },
//   ], DUR);
//
// Do not give it a timeline or an hf-seek listener of its own: draw it from the scene's driver,
//   const mg = MG.mount($('mg'), [...], DUR);
//   const tl = S.driver(DUR, (t) => { mg.update(t); });
// A second listener costs a captured frame — measured on the Allante, it made one frame of a
// 124-frame scene render the camera a frame behind, which the scan reports as a pop.
//
// Scale is the style's, not a taste call: a lifted line of Anton at 104 px and a 14 px stroke, the
// same weight the cards beside it carry, so the graphic reads at 430 px in the feed instead of
// disappearing into the bodywork. Bone on ink with #E8412B accents; mono only for the small
// letterspaced tags. Coordinates are the film's own pixels (1080 x 1920).
//
// `at` is absolute film time; the builder shifts it to scene time.
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const { clamp, seg, E } = STAGE;
  const BONE = '#F5EFE6', RED = '#E8412B';
  const ANTON = "'Anton', sans-serif", MONO = "'JetBrains Mono', monospace";
  // Every glyph sits on a photograph that may be a white fender. The shadow is what keeps it
  // legible there; the pool behind the block is what keeps the whole drawing off the paint.
  const SHADOW = 'drop-shadow(0 5px 20px rgba(5,5,6,0.96)) drop-shadow(0 0 3px rgba(5,5,6,0.90))';

  function el(n, a) {
    const e = document.createElementNS(NS, n);
    for (const k in a) e.setAttribute(k, a[k]);
    return e;
  }

  // a headline: the cards' own face, one size down from them
  function head(x, y, text, o = {}) {
    const t = el('text', {
      x, y, fill: o.fill || BONE, 'font-family': ANTON,
      'font-size': o.size || 104, 'letter-spacing': '0.004em',
      'text-anchor': o.anchor || 'start', opacity: o.opacity == null ? 1 : o.opacity,
      style: 'filter:' + SHADOW,
    });
    t.textContent = text;
    return t;
  }
  // a small letterspaced tag — the kicker's face, never the whole message
  function tag(x, y, text, o = {}) {
    const t = el('text', {
      x, y, fill: o.fill || BONE, 'font-family': MONO,
      'font-size': o.size || 42, 'font-weight': 700,
      'letter-spacing': o.track == null ? 8 : o.track,
      'text-anchor': o.anchor || 'start', opacity: o.opacity == null ? 0.94 : o.opacity,
      style: 'filter:' + SHADOW,
    });
    t.textContent = text;
    return t;
  }
  function rule(x, y, w, h) {
    return el('rect', { x, y, width: w, height: h == null ? 8 : h, fill: RED });
  }

  // ---------- route: the air bridge, drawn left to right ----------
  // A thick arc between two named places, a red node at each end and a plane riding the head of
  // the line. The names are the claim, so they are set at card scale, not as footnotes.
  function route(root, o) {
    const W = o.width || 956, H = o.height || 460;
    const s = el('svg', { width: W, height: H, viewBox: `0 0 ${W} ${H}` });
    const x0 = 14, x1 = W - 14, yb = 300, cy = 20;
    const at = (u) => {
      const v = 1 - u;                       // quadratic Bezier, both ends on the baseline
      return [v * v * x0 + 2 * v * u * (W / 2) + u * u * x1,
              v * v * yb + 2 * v * u * cy + u * u * yb];
    };
    const d = `M ${x0} ${yb} Q ${W / 2} ${cy} ${x1} ${yb}`;
    const path = el('path', { d, fill: 'none', stroke: BONE, 'stroke-width': 10, opacity: 0.34 });
    const trail = el('path', { d, fill: 'none', stroke: BONE, 'stroke-width': 15,
      'stroke-linecap': 'round', 'stroke-dasharray': '5 21', opacity: 0.98,
      style: 'filter:' + SHADOW });
    const mask = el('mask', { id: 'mg-route-mask-' + o.uid });
    const reveal = el('rect', { x: 0, y: 0, width: 0, height: H, fill: '#fff' });
    mask.appendChild(reveal);
    trail.setAttribute('mask', `url(#mg-route-mask-${o.uid})`);
    s.appendChild(path); s.appendChild(mask); s.appendChild(trail);

    // Two solid nodes, no rings around them: a ring plus the plane's own head on the arrival node
    // reads as a red “no entry” sign at a glance — measured on the Allante's s04 at 9.20 s.
    const a0 = el('circle', { cx: x0, cy: yb, r: 17, fill: RED, style: 'filter:' + SHADOW });
    const a1 = el('circle', { cx: x1, cy: yb, r: 17, fill: RED, style: 'filter:' + SHADOW });
    const l0 = head(x0 - 4, yb + 118, o.from, { size: o.size || 104 });
    const l1 = head(x1 + 4, yb + 118, o.to, { size: o.size || 104, anchor: 'end' });
    s.appendChild(a0); s.appendChild(l0);
    s.appendChild(a1); s.appendChild(l1);
    if (o.tag) s.appendChild(tag(W / 2, yb + 206, o.tag, { anchor: 'middle', size: 40 }));

    // the plane: a solid arrow-head, turned into the tangent
    const plane = el('g', {});
    plane.appendChild(el('path', { d: 'M 0 -24 L 34 0 L 0 24 L 8 0 Z', fill: RED,
      style: 'filter:' + SHADOW }));
    s.appendChild(plane);
    root.appendChild(s);

    const u = (t) => E.inOutSine(clamp(seg(t, o.at, o.at + o.dur)));
    return (t) => {
      const p = u(t);
      reveal.setAttribute('width', (p * W).toFixed(1));
      a0.setAttribute('opacity', p > 0.02 ? 1 : 0);
      l0.setAttribute('opacity', p > 0.06 ? 1 : 0);
      a1.setAttribute('opacity', p > 0.97 ? 1 : 0.10);
      l1.setAttribute('opacity', p > 0.97 ? 1 : 0);
      // the plane hands over to the node a little before the end, never landing on top of it
      if (p <= 0.005 || p >= 0.90) { plane.setAttribute('opacity', 0); return; }
      const [px, py] = at(p), [qx, qy] = at(Math.min(0.999, p + 0.02));
      plane.setAttribute('transform',
        `translate(${px.toFixed(1)} ${py.toFixed(1)}) rotate(${(Math.atan2(qy - py, qx - px) * 180 / Math.PI).toFixed(1)})`);
      plane.setAttribute('opacity', 1);
    };
  }

  // ---------- bars: two values, measured against each other ----------
  // Each row is a headline above a solid bar; the note is the ratio, at card size in the accent.
  function bars(root, o) {
    const W = o.width || 956, rowH = o.rowH || 112, gapY = o.gapY || 236;
    const max = Math.max(...o.rows.map((r) => r.v));
    const H = o.rows.length * gapY + (o.note ? 130 : 20);
    const s = el('svg', { width: W, height: H, viewBox: `0 0 ${W} ${H}` });
    const fills = [];
    o.rows.forEach((r, i) => {
      const y = i * gapY + 96, len = (r.v / max) * (W - 8);
      s.appendChild(head(2, y - 20, r.label, {
        size: o.size || 92, fill: r.red ? RED : BONE }));
      s.appendChild(el('rect', { x: 0, y: y + rowH + 22, width: W, height: 3, fill: BONE,
        opacity: 0.22 }));
      const b = el('rect', { x: 0, y, width: len, height: rowH,
        fill: r.red ? RED : BONE, style: 'filter:' + SHADOW });
      s.appendChild(b);
      fills.push({ b, len, at: o.at + i * (o.stagger || 0.24) });
    });
    if (o.note) s.appendChild(head(W, H - 12, o.note, { size: 104, anchor: 'end', fill: RED }));
    root.appendChild(s);
    return (t) => {
      for (const f of fills) {
        const u = E.outQuint(clamp((t - f.at) / (o.dur || 0.5)));
        f.b.setAttribute('width', (f.len * u).toFixed(1));
      }
    };
  }

  // ---------- grid: a count you can see (56 bodies, one per cell) ----------
  function grid(root, o) {
    const cols = o.cols || 8, rows = o.rows || 7, cell = o.cell || 72,
      gap = o.gap == null ? 16 : o.gap;
    const W = cols * cell + (cols - 1) * gap, H = rows * cell + (rows - 1) * gap;
    const s = el('svg', { width: W, height: H, viewBox: `0 0 ${W} ${H}` });
    const cells = [];
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const x = c * (cell + gap), y = r * (cell + gap);
        s.appendChild(el('rect', { x, y, width: cell, height: cell,
          fill: 'none', stroke: BONE, 'stroke-width': 5, opacity: 0.46 }));
        const f = el('rect', { x, y, width: cell, height: cell, opacity: 0,
          fill: r * cols + c === cols * rows - 1 ? RED : BONE });
        s.appendChild(f);
        cells.push(f);
      }
    }
    root.appendChild(s);
    const step = o.step || 0.016;
    return (t) => {
      for (let i = 0; i < cells.length; i++) {
        const a = o.at + i * step, u = clamp((t - a) / 0.09);
        cells[i].setAttribute('opacity', (u > 0 ? 0.92 : 0).toFixed(2));
      }
    };
  }

  // ---------- line: a span that runs, ticked, with the head still moving ----------
  function line(root, o) {
    const W = o.width || 956, H = o.height || 300, ticks = o.ticks || 26;
    const s = el('svg', { width: W, height: H, viewBox: `0 0 ${W} ${H}` });
    const y = 116;
    s.appendChild(el('rect', { x: 0, y, width: W, height: 8, fill: BONE, opacity: 0.24 }));
    const run = el('rect', { x: 0, y: y - 3, width: 0, height: 14, fill: BONE,
      style: 'filter:' + SHADOW });
    s.appendChild(run);
    const marks = [];
    for (let i = 0; i <= ticks; i++) {
      const x = (i / ticks) * (W - 4);
      const major = i % 5 === 0;
      const m = el('rect', { x, y: y - (major ? 54 : 26), width: 5, height: major ? 62 : 32,
        fill: BONE, opacity: 0 });
      s.appendChild(m); marks.push(m);
    }
    const headDot = el('circle', { cx: 0, cy: y, r: 19, fill: RED, opacity: 0,
      style: 'filter:' + SHADOW });
    s.appendChild(headDot);
    if (o.from) s.appendChild(head(2, H - 24, o.from, { size: 92 }));
    if (o.to) s.appendChild(head(W - 2, H - 24, o.to, { size: 92, anchor: 'end' }));
    root.appendChild(s);
    const dur = o.dur || 1.15;
    return (t) => {
      const u = E.inOutCubic(clamp(seg(t, o.at, o.at + dur)));
      run.setAttribute('width', (u * W).toFixed(1));
      for (let i = 0; i < marks.length; i++) {
        marks[i].setAttribute('opacity', u >= (i / ticks) * 0.995 ? 0.72 : 0);
      }
      // the head stays lit at the far end: it marks where the line got to, it does not leave
      headDot.setAttribute('cx', (u * (W - 4)).toFixed(1));
      headDot.setAttribute('opacity', u > 0.01 ? 1 : 0);
    };
  }

  // ---------- tally: one solid mark per unit, the last in the accent ----------
  function tally(root, o) {
    const n = o.bars || 7, w = o.barW || 94, gap = o.gap == null ? 30 : o.gap,
      h = o.height || 380;
    const W = n * w + (n - 1) * gap, H = h + 8;
    const s = el('svg', { width: W, height: H, viewBox: `0 0 ${W} ${H}` });
    s.appendChild(el('rect', { x: 0, y: H - 4, width: W, height: 6, fill: BONE, opacity: 0.26 }));
    const bs = [];
    for (let i = 0; i < n; i++) {
      const b = el('rect', { x: i * (w + gap), y: H - 6, width: w, height: 0,
        fill: i === n - 1 ? RED : BONE, opacity: 0.94, style: 'filter:' + SHADOW });
      s.appendChild(b); bs.push(b);
    }
    root.appendChild(s);
    const step = o.step || 0.07;
    return (t) => {
      for (let i = 0; i < bs.length; i++) {
        const u = E.outQuint(clamp((t - (o.at + i * step)) / 0.34));
        const bh = h * u;
        bs[i].setAttribute('height', bh.toFixed(1));
        bs[i].setAttribute('y', (H - 6 - bh).toFixed(1));
      }
    };
  }

  // ---------- count: a number that arrives, over its own tally ----------
  // A photograph cannot say "one and a half million". `count` sets the cards' Anton number,
  // rolls it from `from` (0) to `to`, and — when `bars` is given — raises one solid mark per
  // `per` units behind it, so the size of the number is seen as well as read. The roll is rounded
  // to `round` on every frame: the last digit shown is never a lie about the last digit counted.
  const fmt = (n) => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
  function count(root, o) {
    const W = o.width || 956, size = o.size || 168, nb = o.bars || 0, bh = o.barH || 150;
    const H = (o.kicker ? 46 : 0) + size * 1.02 + (nb ? bh + 60 : 0) + (o.note ? 74 : 0) + 24;
    const s = el('svg', { width: W, height: H, viewBox: `0 0 ${W} ${H}` });
    const y0 = o.kicker ? 40 : 0;
    if (o.kicker) s.appendChild(tag(2, y0, o.kicker));
    const num = head(0, y0 + size * 0.94, fmt(o.from || 0), { size, fill: o.red ? RED : BONE });
    num.setAttribute('style', 'filter:' + SHADOW + ';font-variant-numeric:tabular-nums');
    s.appendChild(num);
    const yb = y0 + size * 1.02 + 34, bars = [];
    for (let i = 0; i < nb; i++) {
      const b = el('rect', { x: i * (o.barW || 46), y: yb + bh, width: (o.barW || 46) - 10,
        height: 0, fill: RED, opacity: 0.94, style: 'filter:' + SHADOW });
      s.appendChild(b); bars.push(b);
    }
    if (o.note) s.appendChild(tag(2, H - 8, o.note, { opacity: 0.7 }));
    root.appendChild(s);
    const from = o.from || 0, to = o.to == null ? 100 : o.to, round = o.round || 1;
    return (t) => {
      const u = E.outCubic(clamp(seg(t, o.at, o.at + (o.dur || 1.10))));
      num.textContent = fmt(Math.round((from + (to - from) * u) / round) * round);
      for (let i = 0; i < bars.length; i++) {
        const b = E.outQuint(clamp((t - (o.at + 0.06 + i * (o.step == null ? 0.042 : o.step))) / 0.42));
        const hh = bh * b;
        bars[i].setAttribute('height', hh.toFixed(1));
        bars[i].setAttribute('y', (yb + bh - hh).toFixed(1));
      }
    };
  }

  // ---------- rows: a list, wiped in one line at a time ----------
  // The charges, the counts, the reasons: `rows` sets the index in the accent, the label in the
  // mono tag face, and wipes a hairline in under each. The caller passes the index (`n`) or takes
  // the default 01, 02, 03 — so a list of three and a list of six both work.
  function rows(root, o) {
    const list = (o.rows || []).map((r) => (typeof r === 'string' ? { label: r } : r));
    const W = o.width || 760, gapY = o.gapY || 120, w = o.ruleW || W;
    const H = list.length * gapY + (o.note ? 84 : 8);
    const s = el('svg', { width: W, height: H, viewBox: `0 0 ${W} ${H}` });
    const each = [];
    list.forEach((r, i) => {
      const g = el('g', {}), y = i * gapY;
      const n = head(0, y + 62, r.n || String(i + 1).padStart(2, '0'),
        { size: o.size || 60, fill: RED });
      const l = tag(116, y + 52, r.label, { size: o.labelSize || 32, track: 7 });
      if (r.red) l.setAttribute('fill', RED);
      const line = el('rect', { x: 0, y: y + 84, width: 0, height: 3, fill: BONE, opacity: 0.34 });
      g.appendChild(n); g.appendChild(l); g.appendChild(line);
      s.appendChild(g);
      each.push({ g, line, at: o.at + i * (o.stagger == null ? 0.10 : o.stagger) });
    });
    if (o.note) s.appendChild(tag(2, H - 8, o.note, { opacity: 0.66 }));
    root.appendChild(s);
    return (t) => {
      for (const e of each) {
        const u = E.outCubic(clamp((t - e.at) / 0.26));
        e.g.setAttribute('transform', `translate(${(-46 * (1 - u)).toFixed(1)} 0)`);
        e.g.setAttribute('opacity', u.toFixed(2));
        e.line.setAttribute('width', (w * E.outCubic(clamp((t - e.at - 0.05) / 0.30))).toFixed(1));
      }
    };
  }

  // ---------- mount ----------
  const KINDS = { route, grid, bars, line, tally, count, rows };

  // A wide, soft pool of ink behind the block — the scrims' own device, no card and no edge,
  // stretched past the frame so a line never ends inside the picture.
  //
  // z-index is not decoration here. A positioned box paints above an in-flow one whatever the DOM
  // order, so a pool left at `auto` covers the drawing it was meant to sit behind and washes every
  // glyph down to a quarter of its value — the reason an earlier pass "blended into the paint".
  // Pool at 0, sheet at 1, both inside the block's own stacking context.
  function pool(w, h) {
    const pad = 120, d = document.createElement('div');
    d.style.cssText = 'position:absolute;left:' + (-(pad + 240)) + 'px;top:' + (-pad) + 'px;width:' +
      '1340px;height:' + (h + pad * 2) + 'px;pointer-events:none;z-index:0;background:' +
      'radial-gradient(ellipse 54% 50% at 42% 50%, rgba(5,5,6,0.94) 0%, rgba(5,5,6,0.84) 46%,' +
      ' rgba(5,5,6,0.42) 74%, rgba(5,5,6,0) 100%)';
    return d;
  }

  function mount(root, items, dur) {
    const draws = [];
    (items || []).forEach((spec, i) => {
      const make = KINDS[spec.kind];
      if (!make) { console.warn('MG: no kind', spec.kind); return; }
      const box = document.createElement('div');
      box.style.cssText = 'position:absolute;left:' + (spec.left == null ? 62 : spec.left) + 'px;top:' +
        (spec.top == null ? 780 : spec.top) + 'px;';
      root.appendChild(box);
      const draw = make(box, Object.assign({ uid: i }, spec));
      const sheet = box.firstElementChild;
      if (sheet) {
        const w = +sheet.getAttribute('width'), h = +sheet.getAttribute('height');
        sheet.style.position = 'relative';
        sheet.style.zIndex = '1';
        box.insertBefore(pool(w, h), sheet);
      }
      draws.push(draw);
    });
    return {
      duration: dur,
      update(t) { for (const d of draws) d(t); },
    };
  }

  window.MG = { mount, KINDS };
})();
