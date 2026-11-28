#!/usr/bin/env node
// plates.mjs — the ten boards of the Pinto film, drawn locally and deterministically.
//
//   node video-projects/vintage-motor-house/1971-ford-pinto/plates.mjs
//
// Each board is a 1080x1920 "archive negative": near-black ground, one hairline grid, bone
// linework, one red annotation. No photograph is claimed, no living being, and no number that is
// not a row in plan/FACTCHECK.md. The look is deliberate: the cards sit over these as type on
// paper, so the plates stay low-contrast where the cards land and readable where they do not.
import fs from 'node:fs';
import path from 'node:path';
import puppeteer from 'puppeteer-core';

const HERE = path.dirname(new URL(import.meta.url).pathname);
const FONTS = path.resolve(HERE, '../../../assets/fonts.css');
const OUT = path.join(HERE, 'stills');
const CHROME = '/usr/bin/google-chrome';

const CSS = `
@import url("file://${FONTS}");
html,body{margin:0;width:1080px;height:1920px;background:#06060A;overflow:hidden}
.board{position:relative;width:1080px;height:1920px;background:
  radial-gradient(120% 80% at 22% 12%, rgba(70,78,96,.20) 0%, rgba(6,6,10,0) 62%),
  linear-gradient(178deg,#0A0B10 0%,#06060A 52%,#08080C 100%);
  color:#F5EFE6;font-family:'JetBrains Mono',monospace;overflow:hidden}
.grid{position:absolute;inset:0;background-image:
  repeating-linear-gradient(0deg, rgba(245,239,230,.052) 0 1px, transparent 1px 90px),
  repeating-linear-gradient(90deg, rgba(245,239,230,.052) 0 1px, transparent 1px 90px);
  opacity:.85}
.noise{position:absolute;inset:0;opacity:.13;mix-blend-mode:screen;pointer-events:none}
.edge{position:absolute;left:0;right:0;height:2px;background:rgba(245,239,230,.10)}
.reg{position:absolute;width:26px;height:26px;opacity:.55}
.reg:before,.reg:after{content:"";position:absolute;background:#F5EFE6}
.reg:before{left:0;top:12px;width:26px;height:1px}
.reg:after{left:12px;top:0;width:1px;height:26px}
.lab{font:700 22px/1 'JetBrains Mono',monospace;letter-spacing:.34em;color:rgba(245,239,230,.52);text-transform:uppercase}
.red{color:#E8412B}
.mono-s{font:700 19px/1.5 'JetBrains Mono',monospace;letter-spacing:.18em;color:rgba(245,239,230,.60);text-transform:uppercase}
svg{position:absolute;inset:0}
.anton{font-family:'Anton',sans-serif;font-weight:400;letter-spacing:-.01em}
.stamp{border:5px solid #E8412B;color:#E8412B;font-family:'JetBrains Mono',monospace;
  font-weight:700;letter-spacing:.16em;text-transform:uppercase}
`;

const marks = () => `
  <div class="reg" style="left:34px;top:34px"></div>
  <div class="reg" style="right:34px;top:34px"></div>
  <div class="reg" style="left:34px;bottom:34px"></div>
  <div class="reg" style="right:34px;bottom:34px"></div>`;

const ticks = () => {
  let h = '';
  for (let y = 240; y < 1700; y += 60) {
    const long = (y - 240) % 300 === 0;
    h += `<rect x="${1080 - 46}" y="${y}" width="${long ? 26 : 12}" height="1.5" fill="rgba(245,239,230,.30)"/>`;
    h += `<rect x="20" y="${y}" width="${long ? 26 : 12}" height="1.5" fill="rgba(245,239,230,.30)"/>`;
  }
  return h;
};

const noise = () => `
<svg class="noise" width="1080" height="1920" viewBox="0 0 1080 1920" preserveAspectRatio="none">
  <filter id="g"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="7"/>
  <feColorMatrix type="saturate" values="0"/></filter>
  <rect width="1080" height="1920" filter="url(#g)" opacity=".55"/>
</svg>`;

const shell = (n, inner, extra = '') => `<!doctype html><html><head><meta charset="utf-8">
<style>${CSS}${extra}</style></head><body><div class="board">
<div class="grid"></div>${inner}${noise()}${marks()}${ticks()}
<div class="lab" style="left:72px;top:96px">1971 &nbsp;FORD &nbsp;PINTO</div>
<div class="mono-s" style="right:72px;top:96px;text-align:right">PLATE ${String(n).padStart(2, '0')} / 10</div>
<div class="edge" style="top:150px"></div><div class="edge" style="bottom:150px"></div>
</div></body></html>`;

// ---------------------------------------------------------------- board 1 — side elevation
const board1 = shell(1, `
<svg width="1080" height="1920" viewBox="0 0 1080 1920">
  <g stroke="rgba(245,239,230,.82)" fill="none" stroke-width="2.4" stroke-linejoin="round">
    <path d="M168 1232 L168 1170 Q172 1140 208 1132 L470 1104 Q516 1098 546 1064 L664 950
             Q676 938 700 936 L868 936 Q886 940 898 956 L968 1064 Q986 1096 1016 1106 L1032 1180 L1032 1232"/>
    <path d="M168 1232 L1032 1232"/>
    <path d="M700 942 L700 1108 M898 956 L860 1108"/>
    <circle cx="356" cy="1232" r="86"/><circle cx="356" cy="1232" r="42"/>
    <circle cx="902" cy="1232" r="86"/><circle cx="902" cy="1232" r="42"/>
    <path d="M168 1170 L120 1178 M1032 1180 L1064 1186"/>
  </g>
  <g stroke="rgba(245,239,230,.30)" fill="none" stroke-width="1.6" stroke-dasharray="7 9">
    <path d="M60 1232 L1060 1232"/>
  </g>
  <!-- tank, called out -->
  <g>
    <rect x="900" y="1100" width="106" height="56" fill="rgba(232,65,43,.22)" stroke="#E8412B" stroke-width="3"/>
    <path d="M820 856 L1010 856 L1010 1098" stroke="#E8412B" stroke-width="3" fill="none"/>
    <text x="560" y="796" font-family="JetBrains Mono, monospace" font-size="38" font-weight="700"
          letter-spacing="6" fill="#E8412B">FUEL TANK</text>
    <text x="560" y="840" font-family="JetBrains Mono, monospace" font-size="26" font-weight="700"
          letter-spacing="5" fill="rgba(245,239,230,.66)">BEHIND THE AXLE</text>
  </g>
  <g font-family="JetBrains Mono, monospace" font-size="22" fill="rgba(245,239,230,.45)" letter-spacing="4">
    <text x="150" y="1352">REAR AXLE</text>
    <text x="900" y="1352">BUMPER</text>
    <text x="150" y="1440" letter-spacing="3">SIDE ELEVATION · SCALE NTS</text>
  </g>
  <g stroke="rgba(232,65,43,.55)" stroke-width="2">
    <path d="M900 1162 L900 1200 M1006 1162 L1006 1200"/>
    <path d="M900 1190 L1006 1190"/>
  </g>
`);

// ---------------------------------------------------------------- board 2 — top view
const board2 = shell(2, `
<svg width="1080" height="1920" viewBox="0 0 1080 1920">
  <g stroke="rgba(245,239,230,.78)" fill="none" stroke-width="2.4">
    <rect x="196" y="600" width="688" height="700" rx="66"/>
    <rect x="250" y="700" width="580" height="470" rx="20" stroke-dasharray="10 10" stroke="rgba(245,239,230,.28)"/>
    <rect x="236" y="640" width="608" height="90" rx="16" stroke="rgba(245,239,230,.42)"/>
    <circle cx="300" cy="1268" r="46"/><circle cx="780" cy="1268" r="46"/>
    <rect x="466" y="1196" width="150" height="72" rx="10" stroke="rgba(245,239,230,.45)"/>
  </g>
  <!-- the subject: tank behind the axle, in front of the bumper -->
  <rect x="446" y="1064" width="190" height="104" rx="8" fill="rgba(232,65,43,.18)" stroke="#E8412B" stroke-width="3"/>
  <path d="M636 1116 L768 1116 L768 1170" stroke="#E8412B" stroke-width="3" fill="none"/>
  <text x="782" y="1140" font-family="JetBrains Mono, monospace" font-size="30" font-weight="700"
        letter-spacing="5" fill="#E8412B">TANK</text>
  <g stroke="rgba(232,65,43,.75)" stroke-width="2.5">
    <path d="M446 1200 L446 1280 M636 1200 L636 1280 M446 1262 L636 1262"/>
    <path d="M446 1262 l18 -9 M446 1262 l18 9 M636 1262 l-18 -9 M636 1262 l-18 9"/>
  </g>
  <g stroke="rgba(245,239,230,.55)" stroke-width="2">
    <circle cx="400" cy="1236" r="12" fill="rgba(245,239,230,.16)"/>
    <circle cx="452" cy="1216" r="12" fill="rgba(245,239,230,.16)"/>
    <circle cx="508" cy="1250" r="12" fill="rgba(245,239,230,.16)"/>
    <circle cx="566" cy="1214" r="12" fill="rgba(245,239,230,.16)"/>
  </g>
  <text x="196" y="1396" font-family="JetBrains Mono, monospace" font-size="23" letter-spacing="4"
        fill="rgba(245,239,230,.50)">DIFFERENTIAL</text>
  <text x="196" y="1432" font-family="JetBrains Mono, monospace" font-size="23" letter-spacing="4"
        fill="rgba(245,239,230,.50)">BOLTS</text>
  <g stroke="rgba(245,239,230,.28)" stroke-width="1.6">
    <path d="M330 1388 L400 1300 M330 1424 L452 1264"/>
  </g>
  <g font-family="JetBrains Mono, monospace" font-size="26" fill="rgba(245,239,230,.55)" letter-spacing="5">
    <text x="540" y="1358" text-anchor="middle">AXLE</text>
    <text x="540" y="580" text-anchor="middle">TOP VIEW · 1971 PINTO</text>
  </g>
`);

// ---------------------------------------------------------------- board 3 — rupture section
const board3 = shell(3, `
<svg width="1080" height="1920" viewBox="0 0 1080 1920">
  <g stroke="rgba(245,239,230,.70)" fill="none" stroke-width="2.4">
    <path d="M180 900 L180 760 L480 760 L500 700 L560 700 L580 760 L900 760 L900 900 Z"/>
    <path d="M180 830 L900 830" stroke-dasharray="8 10" stroke="rgba(245,239,230,.35)"/>
  </g>
  <!-- the split seam -->
  <path d="M520 760 L534 800 L518 848 L540 900" stroke="#E8412B" stroke-width="5" fill="none"/>
  <path d="M560 760 L574 802 L556 852 L580 900" stroke="#E8412B" stroke-width="5" fill="none"/>
  <!-- fuel as hairlines leaving the seam -->
  <g stroke="rgba(232,65,43,.72)" stroke-width="2" fill="none">
    ${Array.from({ length: 22 }, (_, i) => {
      const x = 300 + i * 34;
      const h = 60 + ((i * 37) % 190);
      return `<path d="M${x} 910 q ${i % 2 ? 16 : -16} ${h / 2} ${i % 2 ? -10 : 14} ${h}"/>`;
    }).join('')}
  </g>
  <!-- heat hatching -->
  <g stroke="rgba(232,65,43,.30)" stroke-width="2">
    ${Array.from({ length: 16 }, (_, i) => `<path d="M${700 + i * 12} 1180 l-40 90"/>`).join('')}
  </g>
  <text x="180" y="660" font-family="JetBrains Mono, monospace" font-size="26" letter-spacing="6"
        fill="rgba(245,239,230,.55)">SECTION A–A · FUEL TANK</text>
  <text x="620" y="700" font-family="JetBrains Mono, monospace" font-size="32" font-weight="700"
        letter-spacing="6" fill="#E8412B">RUPTURE</text>
  <text x="180" y="1340" font-family="JetBrains Mono, monospace" font-size="23" letter-spacing="4"
        fill="rgba(245,239,230,.45)">MODERATE-SPEED REAR IMPACT</text>
`);

// ---------------------------------------------------------------- board 4 — defect determination
const board4 = shell(4, `
<svg width="1080" height="1920" viewBox="0 0 1080 1920">
  <rect x="96" y="420" width="888" height="1080" rx="4" fill="rgba(245,239,230,.030)" stroke="rgba(245,239,230,.22)" stroke-width="2"/>
  <g font-family="JetBrains Mono, monospace" fill="rgba(245,239,230,.88)">
    <text x="150" y="540" font-size="40" font-weight="700" letter-spacing="7">DEFECT</text>
    <text x="150" y="596" font-size="40" font-weight="700" letter-spacing="7">DETERMINATION</text>
    <text x="150" y="668" font-size="21" letter-spacing="4" fill="rgba(245,239,230,.55)">NATIONAL HIGHWAY TRAFFIC SAFETY ADMINISTRATION</text>
    <text x="150" y="706" font-size="21" letter-spacing="4" fill="rgba(245,239,230,.55)">OFFICE OF DEFECTS INVESTIGATION</text>
  </g>
  <g stroke="rgba(245,239,230,.30)" stroke-width="1.6">
    <path d="M150 740 L930 740"/>
  </g>
  <g font-family="JetBrains Mono, monospace" font-size="24" letter-spacing="3" fill="rgba(245,239,230,.80)">
    <text x="150" y="800">DATE</text><text x="360" y="800" fill="#F5EFE6">8 MAY 1978</text>
    <text x="150" y="852">SUBJECT</text><text x="360" y="852">FUEL SYSTEM · 1971–1976 PINTO</text>
    <text x="150" y="904">FINDING</text><text x="360" y="904" fill="#E8412B">DEFECTIVE</text>
  </g>
  <!-- greeked body copy: bars, never fake words -->
  <g fill="rgba(245,239,230,.24)">
    ${[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map((i) => {
      const w = 780 - ((i * 137) % 300);
      return `<rect x="150" y="${960 + i * 42}" width="${w}" height="9" rx="4"/>`;
    }).join('')}
  </g>
  <g transform="rotate(-7 760 1290)">
    <rect x="560" y="1230" width="400" height="118" fill="none" stroke="#E8412B" stroke-width="6"/>
    <text x="600" y="1310" font-family="JetBrains Mono, monospace" font-size="46" font-weight="700"
          letter-spacing="8" fill="#E8412B">DEFECTIVE</text>
  </g>
`);

// ---------------------------------------------------------------- board 5 — recall order
const board5 = shell(5, `
<svg width="1080" height="1920" viewBox="0 0 1080 1920">
  <rect x="96" y="380" width="888" height="1160" rx="4" fill="rgba(245,239,230,.028)" stroke="rgba(245,239,230,.20)" stroke-width="2"/>
  <g font-family="JetBrains Mono, monospace" font-size="21" letter-spacing="5" fill="rgba(245,239,230,.55)">
    <text x="150" y="460">SAFETY RECALL CAMPAIGN</text>
    <text x="150" y="498" fill="rgba(245,239,230,.80)">78V-143</text>
    <text x="930" y="460" text-anchor="end">9 JUNE 1978</text>
  </g>
  <text x="150" y="760" font-family="Anton, sans-serif" font-size="214" fill="#F5EFE6" letter-spacing="-6">1,500,000</text>
  <text x="150" y="820" font-family="JetBrains Mono, monospace" font-size="30" font-weight="700" letter-spacing="9" fill="#E8412B">VEHICLES RECALLED</text>
  <g stroke="rgba(245,239,230,.28)" stroke-width="1.6"><path d="M150 880 L930 880"/></g>
  <g font-family="JetBrains Mono, monospace" font-size="23" letter-spacing="3" fill="rgba(245,239,230,.72)">
    <text x="150" y="940">1971–1976 PINTO</text>
    <text x="150" y="986">1975–1976 BOBCAT</text>
    <text x="150" y="1032" fill="rgba(245,239,230,.48)">SEDAN AND HATCHBACK · NOT WAGON</text>
  </g>
  <!-- tally block: 15 columns of 100,000 -->
  <g fill="#E8412B" opacity=".85">
    ${Array.from({ length: 15 }, (_, i) => `<rect x="${150 + i * 52}" y="1120" width="34" height="${60 + ((i * 29) % 70)}" rx="2"/>`).join('')}
  </g>
  <text x="150" y="1250" font-family="JetBrains Mono, monospace" font-size="21" letter-spacing="4"
        fill="rgba(245,239,230,.45)">EACH MARK = 100,000 VEHICLES</text>
  <!-- barcode -->
  <g fill="rgba(245,239,230,.72)">
    ${Array.from({ length: 46 }, (_, i) => `<rect x="${150 + i * 17}" y="1330" width="${(i * 7) % 3 === 0 ? 9 : 4}" height="92"/>`).join('')}
  </g>
`);

// ---------------------------------------------------------------- board 6 — parts sheet
const board6 = shell(6, `
<svg width="1080" height="1920" viewBox="0 0 1080 1920">
  <!-- shield -->
  <g stroke="rgba(245,239,230,.78)" fill="none" stroke-width="2.6">
    <path d="M220 620 L470 620 Q520 620 520 668 L520 900 Q520 948 470 948 L220 948 Q172 948 172 900 L172 668 Q172 620 220 620 Z"/>
    <path d="M196 656 L496 656 M196 912 L496 912" stroke="rgba(245,239,230,.30)" stroke-dasharray="9 9"/>
  </g>
  <path d="M520 784 L640 784 L700 700" stroke="#E8412B" stroke-width="3" fill="none"/>
  <text x="712" y="700" font-family="JetBrains Mono, monospace" font-size="32" font-weight="700" letter-spacing="6" fill="#E8412B">SHIELD</text>
  <text x="712" y="744" font-family="JetBrains Mono, monospace" font-size="21" letter-spacing="3" fill="rgba(245,239,230,.55)">POLYETHYLENE · ×2</text>

  <!-- filler neck -->
  <g stroke="rgba(245,239,230,.70)" fill="none" stroke-width="2.6">
    <path d="M196 1110 Q196 1060 246 1060 L330 1060 Q380 1060 380 1110 L380 1300"/>
    <path d="M196 1110 Q196 1160 246 1160 L330 1160 Q380 1160 380 1300"/>
  </g>
  <path d="M380 1220 L560 1220 L620 1160" stroke="rgba(245,239,230,.35)" stroke-width="2.4" fill="none" stroke-dasharray="8 8"/>
  <text x="640" y="1148" font-family="JetBrains Mono, monospace" font-size="32" font-weight="700" letter-spacing="6" fill="rgba(245,239,230,.85)">FILLER NECK</text>
  <text x="640" y="1192" font-family="JetBrains Mono, monospace" font-size="21" letter-spacing="3" fill="rgba(245,239,230,.50)">LONGER · WITH CLAMP</text>

  <!-- clamp ring -->
  <g stroke="rgba(232,65,43,.85)" fill="none" stroke-width="3">
    <circle cx="270" cy="1420" r="76"/>
    <circle cx="270" cy="1420" r="52" stroke-dasharray="10 10"/>
    <path d="M214 1364 l-30 -30 M326 1476 l30 30"/>
  </g>
  <text x="400" y="1400" font-family="JetBrains Mono, monospace" font-size="32" font-weight="700" letter-spacing="6" fill="#E8412B">CLAMP</text>
  <text x="400" y="1444" font-family="JetBrains Mono, monospace" font-size="21" letter-spacing="3" fill="rgba(245,239,230,.50)">TANK SEAL</text>
  <text x="172" y="1600" font-family="JetBrains Mono, monospace" font-size="23" letter-spacing="4"
        fill="rgba(245,239,230,.42)">RECALL KIT · EXPLODED</text>
`);

// ---------------------------------------------------------------- board 7 — docket
const board7 = shell(7, `
<svg width="1080" height="1920" viewBox="0 0 1080 1920">
  <rect x="96" y="400" width="888" height="1120" rx="4" fill="rgba(245,239,230,.026)" stroke="rgba(245,239,230,.20)" stroke-width="2"/>
  <g font-family="JetBrains Mono, monospace" fill="rgba(245,239,230,.86)">
    <text x="150" y="486" font-size="20" letter-spacing="6" fill="rgba(245,239,230,.50)">ELKHART COUNTY · INDIANA</text>
    <text x="150" y="570" font-size="44" font-weight="700" letter-spacing="4">STATE OF INDIANA</text>
    <text x="150" y="630" font-size="30" letter-spacing="8" fill="rgba(245,239,230,.45)">v.</text>
    <text x="150" y="706" font-size="44" font-weight="700" letter-spacing="4">FORD MOTOR</text>
    <text x="150" y="762" font-size="44" font-weight="700" letter-spacing="4">COMPANY</text>
  </g>
  <g stroke="rgba(245,239,230,.30)" stroke-width="1.6"><path d="M150 812 L930 812"/></g>
  <g font-family="JetBrains Mono, monospace" font-size="30" letter-spacing="5" fill="rgba(245,239,230,.85)">
    <text x="150" y="892">COUNT 1<tspan fill="rgba(245,239,230,.45)" font-size="23" letter-spacing="3" dx="180">RECKLESS HOMICIDE</tspan></text>
    <text x="150" y="952">COUNT 2<tspan fill="rgba(245,239,230,.45)" font-size="23" letter-spacing="3" dx="180">RECKLESS HOMICIDE</tspan></text>
    <text x="150" y="1012">COUNT 3<tspan fill="rgba(245,239,230,.45)" font-size="23" letter-spacing="3" dx="180">RECKLESS HOMICIDE</tspan></text>
  </g>
  <g fill="rgba(245,239,230,.20)">
    ${[0, 1, 2, 3, 4, 5, 6].map((i) => `<rect x="150" y="${1080 + i * 40}" width="${760 - ((i * 151) % 280)}" height="9" rx="4"/>`).join('')}
  </g>
  <g font-family="JetBrains Mono, monospace" font-size="22" letter-spacing="4" fill="rgba(245,239,230,.55)">
    <text x="150" y="1408" font-size="22">INDICTED · SEPTEMBER 1978</text>
    <text x="150" y="1448" font-size="19" letter-spacing="3" fill="#E8412B">FIRST TIME A US CORPORATION</text>
    <text x="150" y="1484" font-size="19" letter-spacing="3" fill="#E8412B">FACED HOMICIDE CHARGES</text>
  </g>
`);

// ---------------------------------------------------------------- board 8 — the charge
const board8 = shell(8, `
<svg width="1080" height="1920" viewBox="0 0 1080 1920">
  <g fill="rgba(245,239,230,.10)">
    ${[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13].map((i) => `<rect x="96" y="${520 + i * 62}" width="${888 - ((i * 173) % 360)}" height="11" rx="5"/>`).join('')}
  </g>
  <g transform="rotate(-4 540 980)">
    <rect x="70" y="800" width="940" height="380" fill="rgba(6,6,10,.55)" stroke="#E8412B" stroke-width="9"/>
    <text x="540" y="910" text-anchor="middle" font-family="Anton, sans-serif" font-size="120"
          letter-spacing="2" fill="#E8412B">RECKLESS</text>
    <text x="540" y="1050" text-anchor="middle" font-family="Anton, sans-serif" font-size="120"
          letter-spacing="2" fill="#E8412B">HOMICIDE</text>
  </g>
  <text x="540" y="1270" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="26"
        letter-spacing="8" fill="rgba(245,239,230,.55)">THREE COUNTS · 1978</text>
  <g stroke="rgba(232,65,43,.45)" stroke-width="2">
    <path d="M120 1290 L960 1290"/>
  </g>
`);

// ---------------------------------------------------------------- board 9 — verdict
const board9 = shell(9, `
<svg width="1080" height="1920" viewBox="0 0 1080 1920">
  <rect x="96" y="460" width="888" height="640" rx="4" fill="rgba(245,239,230,.026)" stroke="rgba(245,239,230,.18)" stroke-width="2"/>
  <g font-family="JetBrains Mono, monospace" font-size="22" letter-spacing="5" fill="rgba(245,239,230,.50)">
    <text x="150" y="540">WINAMAC · PULASKI COUNTY</text>
    <text x="150" y="584">VERDICT ENTERED</text>
    <text x="930" y="540" text-anchor="end" fill="rgba(245,239,230,.72)">13 MARCH 1980</text>
  </g>
  <g font-family="JetBrains Mono, monospace" font-size="28" letter-spacing="4" fill="rgba(245,239,230,.80)">
    <text x="150" y="700">AS TO COUNT 1</text><text x="700" y="700" fill="rgba(245,239,230,.45)">—</text>
    <text x="150" y="760">AS TO COUNT 2</text><text x="700" y="760" fill="rgba(245,239,230,.45)">—</text>
    <text x="150" y="820">AS TO COUNT 3</text><text x="700" y="820" fill="rgba(245,239,230,.45)">—</text>
  </g>
  <g stroke="rgba(245,239,230,.26)" stroke-width="1.6">
    <path d="M150 680 L930 680 M150 730 L930 730 M150 790 L930 790 M150 850 L930 850"/>
  </g>
  <g transform="rotate(-9 540 1180)">
    <rect x="130" y="1040" width="820" height="260" fill="none" stroke="#E8412B" stroke-width="12"/>
    <rect x="152" y="1062" width="776" height="216" fill="none" stroke="#E8412B" stroke-width="3" opacity=".6"/>
    <text x="540" y="1216" text-anchor="middle" font-family="Anton, sans-serif" font-size="150"
          letter-spacing="6" fill="#E8412B">NOT GUILTY</text>
  </g>
  <text x="540" y="1430" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="24"
        letter-spacing="7" fill="rgba(245,239,230,.45)">TEN-WEEK TRIAL · CORPORATE DEFENDANT</text>
`);

// ---------------------------------------------------------------- board 10 — closing
const board10 = shell(10, `
<svg width="1080" height="1920" viewBox="0 0 1080 1920">
  <g stroke="#E8412B" stroke-width="9">
    <path d="M330 760 L330 1030"/><path d="M470 760 L470 1030"/><path d="M610 760 L610 1030"/>
  </g>
  <g fill="rgba(245,239,230,.16)">
    ${[0, 1, 2].map((i) => `<rect x="330" y="${1120 + i * 46}" width="${300 - i * 60}" height="10" rx="5"/>`).join('')}
  </g>
  <text x="330" y="700" font-family="JetBrains Mono, monospace" font-size="24" letter-spacing="9"
        fill="rgba(245,239,230,.50)">THREE COUNTS</text>
  <text x="330" y="1300" font-family="JetBrains Mono, monospace" font-size="23" letter-spacing="5"
        fill="rgba(245,239,230,.38)">THE RECORD ENDS HERE</text>
`);

const boards = [board1, board2, board3, board4, board5, board6, board7, board8, board9, board10];
const names = ['01-rear-quarter', '02-top-layout', '03-rupture', '04-defect-determination',
  '05-recall-order', '06-parts-sheet', '07-docket', '08-charge', '09-verdict', '10-closing'];

fs.mkdirSync(OUT, { recursive: true });
const browser = await puppeteer.launch({
  executablePath: CHROME,
  args: ['--no-sandbox', '--disable-lcd-text', '--font-render-hinting=none', '--hide-scrollbars'],
});
const page = await browser.newPage();
await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });

const tmp = path.join(HERE, '.plate-tmp.html');
for (let i = 0; i < boards.length; i++) {
  fs.writeFileSync(tmp, boards[i]);
  await page.goto('file://' + tmp, { waitUntil: 'networkidle0' });
  await page.evaluate(() => document.fonts.ready);
  await new Promise((r) => setTimeout(r, 120));
  const file = path.join(OUT, names[i] + '.png');
  await page.screenshot({ path: file });
  console.log('  ' + path.basename(file));
}
fs.unlinkSync(tmp);
await browser.close();
console.log(`\n${boards.length} plates -> ${path.relative(process.cwd(), OUT)}`);
