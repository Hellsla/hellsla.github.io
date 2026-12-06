// Booklet cover mock-ups drawn without Canva: same layout as the approved FY1 cover, real fonts and logos.
const { chromium } = require('playwright');
const fs = require("fs");
const path = require('path');
const ROOT = path.resolve(__dirname, '../../..');  // fysiikkalabra/
const OUT = path.resolve(process.argv[2] || 'kannet-out');  // node covers.js <output folder>
fs.mkdirSync(OUT, { recursive: true });
const G = '#1a4b2e', C = '#d76a10', S = '#dfe6d5', W = '#f7f3ec', M = '#7d9a86';
const st = `fill="none" stroke="${G}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"`;

const ILLU = {
FY3: `<g transform="translate(18 0)">
  <!-- steam -->
  <g fill="none" stroke="${M}" stroke-width="2" stroke-linecap="round">
    <path d="M118 40c-6-6 6-11 0-18"/><path d="M135 42c-6-7 6-13 0-21"/><path d="M152 40c-6-6 6-11 0-18"/></g>
  <!-- thermometer -->
  <path d="M33 27a7 7 0 0 1 14 0V119.5a15 15 0 1 1-14 0Z" fill="${W}" stroke="${G}" stroke-width="2.2" stroke-linejoin="round"/>
  <rect x="37" y="62" width="6" height="68" rx="3" fill="${C}"/><circle cx="40" cy="132.8" r="9.5" fill="${C}"/>
  <g stroke="${G}" stroke-width="1.6" stroke-linecap="round"><path d="M52 36h7M52 50h5M52 64h7M52 78h5M52 92h7M52 106h5"/></g>
  <!-- beaker with water -->
  <path d="M102 72H168V112a6 6 0 0 1-6 6H108a6 6 0 0 1-6-6Z" fill="${S}"/>
  <path d="M102 50V112a6 6 0 0 0 6 6H162a6 6 0 0 0 6-6V50" ${st}/>
  <path d="M97 50H173" ${st}/><path d="M102 72H168" fill="none" stroke="${G}" stroke-width="1.6"/>
  <g stroke="${G}" stroke-width="1.6" stroke-linecap="round"><path d="M154 62h8M157 84h5M154 96h8M157 108h5"/></g>
  <!-- stand, burner, flame -->
  <path d="M90 124H180M97 124L91 166M173 124L179 166" ${st}/>
  <path d="M135 127C143 136 143 141 142 143a7 7 0 0 1-14 0C127 141 127 136 135 127Z" fill="${C}" stroke="${G}" stroke-width="1.8" stroke-linejoin="round"/>
  <rect x="130.5" y="150" width="9" height="10" fill="${S}" stroke="${G}" stroke-width="2"/>
  <rect x="119" y="160" width="32" height="7" rx="3" fill="${S}" stroke="${G}" stroke-width="2.2"/>
</g>`,
FY6: `<g transform="translate(4 4)">
  <!-- light rays -->
  <g stroke="${C}" stroke-width="2.2" stroke-linecap="round"><path d="M70 12v-8M43 24l-6-6M97 24l6-6M33 50h-8M107 50h8"/></g>
  <!-- wires -->
  <path d="M30 135H14V92H50" fill="none" stroke="${G}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M116 135H128V92H90" fill="none" stroke="${C}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- bulb in a holder -->
  <path d="M61 72c-1-6-13-11-13-24a22 22 0 0 1 44 0c0 13-12 18-13 24Z" fill="${W}" stroke="${G}" stroke-width="2.2" stroke-linejoin="round"/>
  <path d="M63 70l-3-16 5 5 5-6 5 6 5-5-3 16" fill="none" stroke="${C}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>
  <rect x="60" y="72" width="20" height="12" fill="${S}" stroke="${G}" stroke-width="2.2" stroke-linejoin="round"/>
  <path d="M60 78h20" stroke="${G}" stroke-width="1.6"/>
  <rect x="48" y="84" width="44" height="14" rx="3" fill="${G}"/>
  <circle cx="54" cy="91" r="2.2" fill="${W}"/><circle cx="86" cy="91" r="2.2" fill="${W}"/>
  <!-- battery -->
  <rect x="30" y="120" width="80" height="30" rx="4" fill="${S}" stroke="${G}" stroke-width="2.2"/>
  <path d="M88 120h18a4 4 0 0 1 4 4v22a4 4 0 0 1-4 4H88Z" fill="${C}" stroke="${G}" stroke-width="2.2" stroke-linejoin="round"/>
  <rect x="110" y="129" width="6" height="12" rx="1.5" fill="${G}"/>
  <!-- multimeter -->
  <path d="M164 140C164 160 147 154 143 170" fill="none" stroke="${G}" stroke-width="2.4" stroke-linecap="round"/>
  <path d="M186 140C186 162 203 154 205 170" fill="none" stroke="${C}" stroke-width="2.4" stroke-linecap="round"/>
  <rect x="150" y="34" width="50" height="112" rx="8" fill="${S}" stroke="${G}" stroke-width="2.2"/>
  <rect x="158" y="44" width="34" height="22" rx="2" fill="${W}" stroke="${G}" stroke-width="1.8"/>
  <path d="M164 59h9M177 59h9" stroke="${G}" stroke-width="2" stroke-linecap="round"/>
  <circle cx="175" cy="96" r="15" fill="${W}" stroke="${G}" stroke-width="2"/>
  <path d="M175 96l7-9" stroke="${C}" stroke-width="3" stroke-linecap="round"/><circle cx="175" cy="96" r="2.5" fill="${G}"/>
  <g stroke="${G}" stroke-width="1.5" stroke-linecap="round"><path d="M175 76v3M195 96h-3M155 96h3M161 82l2 2M189 82l-2 2"/></g>
  <circle cx="164" cy="132" r="4" fill="${G}"/><circle cx="186" cy="132" r="4" fill="${C}" stroke="${G}" stroke-width="1.4"/>
</g>`,
FY7: `<g transform="translate(6 6)">
  <!-- horseshoe magnet -->
  <path d="M22 44V110a36 36 0 0 0 72 0V44H74V110a16 16 0 0 1-32 0V44Z" fill="${S}" stroke="${G}" stroke-width="2.2" stroke-linejoin="round"/>
  <rect x="22" y="44" width="20" height="22" fill="${C}" stroke="${G}" stroke-width="2.2" stroke-linejoin="round"/>
  <rect x="74" y="44" width="20" height="22" fill="${G}" stroke="${G}" stroke-width="2.2" stroke-linejoin="round"/>
  <!-- coil on a core -->
  <path d="M124 60C120 74 114 76 108 80M198 32C204 22 208 22 212 16" fill="none" stroke="${C}" stroke-width="2.6" stroke-linecap="round"/>
  <rect x="116" y="34" width="90" height="24" rx="5" fill="${S}" stroke="${G}" stroke-width="2.2"/>
  <g stroke="${C}" stroke-width="3.4" stroke-linecap="round">
    <path d="M124 61l6-30M134 61l6-30M144 61l6-30M154 61l6-30M164 61l6-30M174 61l6-30M184 61l6-30M194 61l6-30"/></g>
  <!-- compass -->
  <circle cx="162" cy="126" r="34" fill="${W}" stroke="${G}" stroke-width="2.2"/>
  <circle cx="162" cy="126" r="27" fill="none" stroke="${M}" stroke-width="1.4"/>
  <g stroke="${G}" stroke-width="1.6" stroke-linecap="round"><path d="M162 96v5M162 151v5M132 126h5M187 126h5"/></g>
  <g transform="rotate(-52 162 126)">
    <path d="M162 104l6 22h-12Z" fill="${C}" stroke="${G}" stroke-width="1.4" stroke-linejoin="round"/>
    <path d="M162 148l6-22h-12Z" fill="${G}" stroke="${G}" stroke-width="1.4" stroke-linejoin="round"/>
  </g>
  <circle cx="162" cy="126" r="2.6" fill="${W}" stroke="${G}" stroke-width="1.4"/>
</g>`,
FY8: `<g transform="translate(2 4)">
  <!-- hydrogen atom, Bohr model -->
  <g fill="none" stroke="${M}" stroke-width="1.9"><circle cx="74" cy="92" r="20"/><circle cx="74" cy="92" r="40"/><circle cx="74" cy="92" r="62"/></g>
  <circle cx="74" cy="92" r="7" fill="${C}" stroke="${G}" stroke-width="1.8"/>
  <circle cx="104.6" cy="66.3" r="5" fill="${G}"/>
  <!-- emitted photon -->
  <g transform="translate(131 56) rotate(-28)" fill="none" stroke="${C}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
    <path d="M0 0q4-9 8 0t8 0t8 0t8 0t8 0t8 0h9"/><path d="M50-6l8 6-8 6"/></g>
  <!-- line spectrum of hydrogen (Balmer lines, violet on the left) -->
  <rect x="136" y="118" width="72" height="34" rx="3" fill="${G}"/>
  <g stroke-width="2.6" stroke-linecap="butt">
    <path d="M143 121v28M148.5 121v28M160.5 121v28" stroke="${S}"/><path d="M199.5 121v28" stroke="${C}"/></g>
</g>`,
};

const COURSES = [
  { code: 'FY3', n: 4, title: 'Energia ja lämpö', chs: ['Voima vuorovaikutuksen mittana ja paino <i>G</i> = <i>mg</i>', 'Työ ja energia', 'Termodynaaminen systeemi, tilanmuuttujat ja lämpötila', 'Absoluuttisen nollapisteen määrittäminen'] },
  { code: 'FY6', n: 4, title: 'Sähkö', chs: ['Virtapiiri, sähkövirta ja jännite', 'Mittaukset virtapiirissä', 'Resistanssi ja Ohmin laki', 'Vastusten sarja- ja rinnankytkennät', 'Kirchhoffin lait ja potentiaali virtapiirissä'] },
  { code: 'FY7', n: 4, title: 'Sähkömagnetismi ja valo', chs: ['Magneetit, magneettinen dipoli ja magneettikenttä', 'Varatun hiukkasen liike sähkö- ja magneettikentässä', 'Virtajohtimen ja käämin magneettikenttä', 'Voima virtajohtimeen: sähkömoottori ja kaiutin'] },
  { code: 'FY8', n: 5, title: 'Aine, säteily ja kvantittuminen', chs: ['Valosähköinen ilmiö ja fotoni', 'Spektrit paljastavat atomin energiatasot', 'Vetyatomin energiatasot ja Bohrin malli', 'Valo ja elektroni aaltoina ja hiukkasina'] },
];

function html(c) {
  const F = `file://${ROOT}/templates/vendor/fonts`, B = `file://${ROOT}/assets/shared/brand`;
  const top = 466 + 24 * (c.chs.length - 4);
  return `<!doctype html><html lang="fi"><meta charset="utf-8"><style>
@font-face{font-family:"Fraunces";font-weight:100 900;src:url(${F}/fraunces-latin-wght-normal.woff2) format("woff2")}
@font-face{font-family:"Plus Jakarta Sans";font-weight:200 800;src:url(${F}/plus-jakarta-sans-latin-wght-normal.woff2) format("woff2")}
@font-face{font-family:"Plus Jakarta Sans";font-style:italic;font-weight:200 800;src:url(${F}/plus-jakarta-sans-latin-wght-italic.woff2) format("woff2")}
@page{size:148mm 210mm;margin:0}html,body{margin:0}
body{width:559.37px;height:793.7px;position:relative;overflow:hidden;background:${W};font-family:"Plus Jakarta Sans",Arial,sans-serif;color:#14171e;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body>*{position:absolute}
.logo{top:83px;left:60px;width:347.5px}
.rule{top:203px;left:60px;width:151px;height:6px;background:linear-gradient(to right,#1a4b2e 0 72%,#d76a10 72% 100%)}
.code{top:238px;left:60px;font:700 53.3px/1.2 "Fraunces",Georgia,serif;color:#1a4b2e;white-space:nowrap}
.code span{font-size:29.3px;font-weight:600}
h1{top:309px;left:60px;margin:0;font:600 26.7px/1.2 "Fraunces",Georgia,serif;color:#14532d;white-space:nowrap}
ul{top:374px;left:60px;margin:0;padding:0;list-style:none;font-size:13px;font-weight:500;line-height:15.5px}
li{display:flex;height:24px}li b{flex:none;width:26px;font-family:"Fraunces",Georgia,serif;font-weight:700;color:#14532d}
.illu{top:${top}px;left:280px;width:220px;height:180px}
.school{top:711.7px;left:60px;width:204px}
</style><body>
<img class="logo" src="${B}/ruukkilabra-logo-fi.svg" alt="Ruukkilabra">
<div class="rule"></div>
<div class="code">${c.code}<span>, osa 1/${c.n}</span></div>
<h1>${c.title}</h1>
<ul>${c.chs.map((t, i) => `<li><b>${i + 1}</b><span>${t}</span></li>`).join('')}</ul>
<svg class="illu" viewBox="0 0 220 180" xmlns="http://www.w3.org/2000/svg">${ILLU[c.code]}</svg>
<img class="school" src="${B}/kiviruukin-lukio-rivi-musta.svg" alt="Kiviruukin lukio">
</body></html>`;
}

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 560, height: 794 }, deviceScaleFactor: 2 });
  for (const c of COURSES) {
    const f = `${OUT}/${c.code}-fi-osa1-kansi`;
    fs.writeFileSync(f + '.html', html(c));
    fs.writeFileSync(`${OUT}/${c.code}-kuvitus.svg`, `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 180" width="220" height="180">${ILLU[c.code]}</svg>\n`);
    const p = await ctx.newPage();
    await p.goto('file://' + f + '.html'); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: f + '.png' });
    const m = await p.evaluate(() => ({ h1: document.querySelector('h1').getBoundingClientRect().right, li: [...document.querySelectorAll('li span')].map(e => Math.round(e.getBoundingClientRect().right)) }));
    console.log(c.code, JSON.stringify(m));
    await p.pdf({ path: f + '.pdf', width: '148mm', height: '210mm', printBackground: true });
    await p.close();
  }
  await b.close();
})();
