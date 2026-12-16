// @sportikit/render — turns a badge or kit spec into an SVG string.
// Isomorphic: no Node or DOM dependencies. The 3D shirt overlay (designed in Figma)
// is passed in once with setShirtOverlay(svgString); the "elegant" tee template with setShirtElegant(svgString).

let counter = 0;
const uidNext = () => `si${(counter++).toString(36)}`;
let SHIRT_OVERLAY = null;

/** Register the Figma-exported shirt shading overlay (library/garments/shirt-3d-overlay.svg). */
export function setShirtOverlay(svg) { SHIRT_OVERLAY = svg; }
let SHIRT_ELEGANT = null;
/** Register the elegant tee template (library/garments/shirt-elegant.svg, made by scripts/dev/elegant-template.py). */
export function setShirtElegant(svg) { SHIRT_ELEGANT = svg; }

// ---------- colour helpers ----------
const hexToRgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const luminance = (h) => {
  const [r, g, b] = hexToRgb(h).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};
const shade = (h, f) => '#' + hexToRgb(h).map((v) => Math.max(0, Math.min(255, Math.round(f < 0 ? v * (1 + f) : v + (255 - v) * f)))
  .toString(16).padStart(2, '0')).join('');
export const contrastText = (h) => (luminance(h) > 0.45 ? '#111111' : '#FFFFFF');
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

// Rewrite every id in an SVG fragment so several renders can live on one page.
function scopeIds(fragment, prefix) {
  const ids = [...fragment.matchAll(/\bid="([^"]+)"/g)].map((m) => m[1]);
  for (const id of ids) {
    const safe = id.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    fragment = fragment.replace(new RegExp(`id="${safe}"`, 'g'), `id="${prefix}-${id}"`)
      .replace(new RegExp(`url\\(#${safe}\\)`, 'g'), `url(#${prefix}-${id})`)
      .replace(new RegExp(`href="#${safe}"`, 'g'), `href="#${prefix}-${id}"`);
  }
  return fragment;
}

// ---------- patterns (drawn over the base colour, inside a clip) ----------
function pattern(kind, w, h, c, scale = 1, c2) {
  if (!kind || kind === 'solid' || !c) return '';
  const s = scale;
  switch (kind) {
    case 'checks': {
      const sq = 50 * s; let out = '';
      for (let y = 0, r = 0; y < h; y += sq, r++) for (let x = (r % 2) * sq; x < w; x += sq * 2) out += `<rect x="${x}" y="${y}" width="${sq}" height="${sq}" fill="${c}"/>`;
      return out;
    }
    case 'stripes': {
      const bw = 36 * s, step = 72 * s; let out = '';
      // With a second colour the stripes alternate c, c2 (tricolour stripes such as red-white-blue).
      for (let x = w / 2 - bw / 2 - step * Math.ceil(w / step), i = 0; x < w; x += step, i++) out += `<rect x="${x}" y="0" width="${bw}" height="${h}" fill="${c2 && i % 2 ? c2 : c}"/>`;
      return out;
    }
    case 'pinstripes': {
      const bw = 5 * s, step = 30 * s; let out = '';
      for (let x = w / 2 - bw / 2 - step * Math.ceil(w / step); x < w; x += step) out += `<rect x="${x}" y="0" width="${bw}" height="${h}" fill="${c}"/>`;
      return out;
    }
    case 'hoops': {
      const bh = 40 * s, step = 80 * s; let out = '';
      for (let y = 60 * s; y < h; y += step) out += `<rect x="0" y="${y}" width="${w}" height="${bh}" fill="${c}"/>`;
      return out;
    }
    case 'halves': return `<rect x="${w / 2}" y="0" width="${w / 2}" height="${h}" fill="${c}"/>`;
    case 'quartered': return `<rect x="${w / 2}" y="0" width="${w / 2}" height="${h / 2}" fill="${c}"/><rect x="0" y="${h / 2}" width="${w / 2}" height="${h / 2}" fill="${c}"/>`;
    case 'sash': return c2
      ? `<polygon points="${w * 0.06},0 ${w * 0.2},0 ${w * 0.75},${h} ${w * 0.61},${h}" fill="${c}"/><polygon points="${w * 0.2},0 ${w * 0.34},0 ${w * 0.89},${h} ${w * 0.75},${h}" fill="${c2}"/>`
      : `<polygon points="${w * 0.1},0 ${w * 0.35},0 ${w * 0.9},${h} ${w * 0.65},${h}" fill="${c}"/>`;
    case 'band': return `<rect x="${w * 0.36}" y="0" width="${w * 0.28}" height="${h}" fill="${c}"/>`;
    case 'chevron': return `<polygon points="0,${h * 0.2} ${w / 2},${h * 0.47} ${w},${h * 0.2} ${w},${h * 0.35} ${w / 2},${h * 0.62} 0,${h * 0.35}" fill="${c}"/>`;
    default: return '';
  }
}

// ---------- shirt (Vlad's 400x424 template) ----------
const SHIRT = 'M0 72L122 0H170C190 26.6667 210 26.6667 230 0H279L400 72L360 172L310 146V424H90V146L40 172L0 72Z';
const SLEEVE_L = 'M0 72L122 0L90 146L40 172L0 72Z';
const SLEEVE_R = 'M279 0L400 72L360 172L310 146L279 0Z';
const COLLAR = 'M170 0C190 26.6667 210 26.6667 230 0';

function shirtBody(spec, style, id) {
  const collar = spec.collar || shade(spec.colour, luminance(spec.colour) > 0.5 ? -0.25 : 0.3);
  let g = `<clipPath id="${id}-shirt"><path d="${SHIRT}"/></clipPath><g clip-path="url(#${id}-shirt)">`;
  g += `<rect width="400" height="424" fill="${spec.colour}"/>${pattern(spec.pattern, 400, 424, spec.patternColour, 1, spec.patternColour2)}`;
  if (spec.sleeves) g += `<path d="${SLEEVE_L}" fill="${spec.sleeves}"/><path d="${SLEEVE_R}" fill="${spec.sleeves}"/>`;
  g += `<path d="${COLLAR}" fill="none" stroke="${collar}" stroke-width="14"/></g>`;
  if (style === '3d' && SHIRT_OVERLAY) {
    const inner = SHIRT_OVERLAY.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '');
    g += `<g fill="none">${scopeIds(inner, `${id}-ov`)}</g>`;
  } else {
    g += `<path d="${SHIRT}" fill="none" stroke="#000" stroke-opacity="0.18" stroke-width="3" stroke-linejoin="round"/>`;
  }
  return g;
}

// ---------- elegant tee (460x454 template; shirts only) ----------
// Panels carry fill="{body|sleeve|collar|cuff}" placeholders; the pattern goes in at <!--PATTERN-->,
// clipped to the body panels (and the sleeves unless they have their own colour).
// tee silhouette spans x 100.5–358.3, y 67.6–389.1; crop so it fills the frame like the 3D shirt (424 of 454 tall)
const ELEGANT_VIEW = '55 56 349 344';
const ELEGANT_BOX = { x: 104, y: 70, w: 252, h: 320 };
function elegantShirt(spec, id) {
  const inner = SHIRT_ELEGANT.replace(/^[\s\S]*?<svg[^>]*>/, '').replace(/<\/svg>\s*$/, '');
  const sleeve = spec.sleeves || spec.colour;
  const fills = { body: spec.colour, sleeve, collar: spec.collar || shade(spec.colour, luminance(spec.colour) > 0.5 ? -0.25 : 0.3), cuff: spec.cuffs || sleeve };
  let g = inner.replace(/fill="\{(body|sleeve|collar|cuff)\}"/g, (m, r) => `fill="${fills[r]}"`);
  if (spec.pattern && spec.pattern !== 'solid') {
    const roles = spec.sleeves ? ['body'] : ['body', 'sleeve'];
    const clip = [...g.matchAll(/<path data-part="(\w+)" d="([^"]+)"/g)].filter((m) => roles.includes(m[1])).map((m) => `<path d="${m[2]}"/>`).join('');
    const B = ELEGANT_BOX;
    g = g.replace('<!--PATTERN-->', `<clipPath id="pat">${clip}</clipPath><g clip-path="url(#pat)"><g transform="translate(${B.x} ${B.y})">${pattern(spec.pattern, B.w, B.h, spec.patternColour, B.w / 400, spec.patternColour2)}</g></g>`);
  }
  return scopeIds(g, `${id}-el`);
}

// ---------- shorts (300x186) ----------
const SHORTS = 'M22 0H278L300 168C262 182 214 184 168 176L150 92L132 176C86 184 38 182 0 168Z';
function shortsBody(spec, style, id) {
  let g = `<clipPath id="${id}-shorts"><path d="${SHORTS}"/></clipPath><g clip-path="url(#${id}-shorts)">`;
  g += `<rect width="300" height="190" fill="${spec.colour}"/>${pattern(spec.pattern, 300, 190, spec.patternColour, 0.6)}`;
  if (spec.trim) g += `<path d="M6 120L14 60M294 120L286 60" stroke="${spec.trim}" stroke-width="10"/>`;
  g += `<rect width="300" height="14" fill="#000" fill-opacity="0.12"/></g>`;
  if (style === '3d') {
    g += `<defs><linearGradient id="${id}-sh-x" x1="0" x2="300" y1="0" y2="0" gradientUnits="userSpaceOnUse"><stop stop-opacity="0.3"/><stop offset="0.12" stop-opacity="0.06"/><stop offset="0.3" stop-color="#fff" stop-opacity="0.16"/><stop offset="0.5" stop-opacity="0.05"/><stop offset="0.7" stop-color="#fff" stop-opacity="0.1"/><stop offset="0.88" stop-opacity="0.08"/><stop offset="1" stop-opacity="0.32"/></linearGradient>`
      + `<linearGradient id="${id}-sh-y" x1="0" x2="0" y1="0" y2="186" gradientUnits="userSpaceOnUse"><stop stop-color="#fff" stop-opacity="0.12"/><stop offset="0.5" stop-opacity="0"/><stop offset="1" stop-opacity="0.22"/></linearGradient>`
      + `<radialGradient id="${id}-sh-c" cx="150" cy="150" r="40" gradientTransform="translate(150 150) scale(0.6 1.6) translate(-150 -150)" gradientUnits="userSpaceOnUse"><stop stop-opacity="0.3"/><stop offset="1" stop-opacity="0"/></radialGradient></defs>`
      + `<g clip-path="url(#${id}-shorts)"><rect width="300" height="190" fill="url(#${id}-sh-x)"/><rect width="300" height="190" fill="url(#${id}-sh-y)"/><rect x="100" y="80" width="100" height="110" fill="url(#${id}-sh-c)"/></g>`;
  } else {
    g += `<path d="${SHORTS}" fill="none" stroke="#000" stroke-opacity="0.18" stroke-width="3" stroke-linejoin="round"/>`;
  }
  return g;
}

// ---------- socks (one sock 70x160; drawn as a pair) ----------
const SOCK = 'M0 0H70V118C70 142 58 160 34 160H-14C-24 160 -28 150 -20 142L0 124Z';
function socksBody(spec, style, id) {
  const top = spec.trim || shade(spec.colour, luminance(spec.colour) > 0.5 ? -0.2 : 0.25);
  const one = (tx, flip) => {
    const t = flip ? `translate(${tx + 70} 0) scale(-1 1)` : `translate(${tx} 0)`;
    let g = `<g transform="${t}"><clipPath id="${id}-sock${tx}"><path d="${SOCK}"/></clipPath><g clip-path="url(#${id}-sock${tx})">`;
    g += `<rect x="-30" width="110" height="170" fill="${spec.colour}"/><rect x="-30" width="110" height="22" fill="${top}"/>`;
    if (style === '3d') g += `<rect x="-30" width="110" height="170" fill="url(#${id}-sock-g)"/>`;
    g += `</g>`;
    if (style !== '3d') g += `<path d="${SOCK}" fill="none" stroke="#000" stroke-opacity="0.18" stroke-width="3" stroke-linejoin="round"/>`;
    return g + '</g>';
  };
  const defs = style === '3d' ? `<defs><linearGradient id="${id}-sock-g" x1="0" x2="70" y1="0" y2="0" gradientUnits="userSpaceOnUse"><stop stop-opacity="0.3"/><stop offset="0.35" stop-color="#fff" stop-opacity="0.2"/><stop offset="0.6" stop-opacity="0"/><stop offset="1" stop-opacity="0.35"/></linearGradient></defs>` : '';
  return defs + one(0, false) + one(150, true);
}

// ---------- kit composition ----------
const PARTS = { shirt: ['shirt'], 'shirt-shorts': ['shirt', 'shorts'], kit: ['shirt', 'shorts', 'socks'] };
const LAYOUT = { shirt: { h: 424, x: 0 }, shorts: { h: 186, x: 50 }, socks: { h: 160, x: 115 } };

/**
 * Render a kit.
 * @param {object} kit  { shirt, shorts, socks } part specs
 * @param {object} opts { parts: 'shirt'|'shirt-shorts'|'kit'|string[], style: 'flat'|'3d'|'elegant' (shirt only), size: px (height) }
 */
export function renderKit(kit, opts = {}) {
  const parts = Array.isArray(opts.parts) ? opts.parts : (PARTS[opts.parts || 'shirt'] || String(opts.parts).split(','));
  const id = opts.uid || uidNext();
  if (opts.style === 'elegant' && SHIRT_ELEGANT && kit.shirt) {  // shirt only, in the template's own frame
    const size = opts.size ? ` height="${opts.size}" width="${opts.size}"` : '';
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${ELEGANT_VIEW}"${size} role="img" aria-label="${esc(opts.label || 'Kit')}">${elegantShirt(kit.shirt, id)}</svg>`;
  }
  const style = opts.style === '3d' ? '3d' : 'flat';
  let y = 0, body = '';
  for (const p of ['shirt', 'shorts', 'socks']) {
    if (!parts.includes(p) || !kit[p]) continue;
    const L = LAYOUT[p];
    const g = p === 'shirt' ? shirtBody(kit.shirt, style, id) : p === 'shorts' ? shortsBody(kit.shorts, style, id) : socksBody(kit.socks, style, id);
    body += `<g transform="translate(${L.x} ${y})">${g}</g>`;
    y += L.h + 10;
  }
  const H = Math.max(1, y - 10);
  const pad = 30;
  const vb = `-${pad} -${pad / 2} ${400 + pad * 2} ${H + pad}`;
  const size = opts.size ? ` height="${opts.size}" width="${Math.round(opts.size * (400 + pad * 2) / (H + pad))}"` : '';
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb}"${size} role="img" aria-label="${esc(opts.label || 'Kit')}">${body}</svg>`;
}

// ---------- badges (120x140) ----------
const BADGE_SHAPES = {
  'shield-a': 'M10 14Q60 -4 110 14L110 66Q110 108 60 134Q10 108 10 66Z',
  'shield-b': 'M14 18Q14 10 22 9Q60 2 98 9Q106 10 106 18L104 74Q102 106 60 132Q18 106 16 74Z',
  round: 'M60 12A58 58 0 1 1 59.99 12Z',
};

/**
 * Render a generic badge (never a real crest): our own shape + the team's colours + optional initials.
 * @param {object} badge { shape, pattern, colours[], border?, initials? }
 * @param {object} opts  { style: 'flat'|'3d', size: px (height), initials: bool }
 */
export function renderBadge(badge, opts = {}) {
  const id = opts.uid || uidNext();
  const shape = BADGE_SHAPES[badge.shape] || BADGE_SHAPES['shield-a'];
  const [c1, c2 = '#FFFFFF', c3] = badge.colours;
  const border = badge.border || (luminance(c1) > 0.7 ? '#1C1C1C' : shade(c1, -0.45));
  let g = `<clipPath id="${id}-b"><path d="${shape}"/></clipPath><g clip-path="url(#${id}-b)">`;
  g += `<rect width="120" height="140" fill="${c1}"/>`;
  const p = badge.pattern;
  if (p === 'stripes') for (let x = 60 - 8 - 32; x < 120; x += 32) g += `<rect x="${x}" width="16" height="140" fill="${c2}"/>`;
  else if (p === 'hoops') {
    // tricolour-style hoops when three colours are given
    if (c3) g += `<rect y="56" width="120" height="40" fill="${c2}"/><rect y="96" width="120" height="44" fill="${c3}"/>`;
    else for (let y = 30; y < 140; y += 32) g += `<rect y="${y}" width="120" height="16" fill="${c2}"/>`;
  } else g += pattern(p, 120, 140, c2, 0.3);
  const showInitials = badge.initials && opts.initials !== false;
  if (showInitials && p !== 'solid') {
    g += `<rect x="0" y="50" width="120" height="38" fill="${c1}"/><rect x="0" y="50" width="120" height="3" fill="${c2}"/><rect x="0" y="85" width="120" height="3" fill="${c2}"/>`;
  }
  if (opts.style === '3d') {
    g += `<defs><radialGradient id="${id}-hl" cx="42" cy="34" r="80" gradientUnits="userSpaceOnUse"><stop stop-color="#fff" stop-opacity="0.38"/><stop offset="0.55" stop-color="#fff" stop-opacity="0.05"/><stop offset="1" stop-opacity="0.25"/></radialGradient></defs>`
      + `<rect width="120" height="140" fill="url(#${id}-hl)"/>`;
  }
  g += `</g><path d="${shape}" fill="none" stroke="${border}" stroke-width="6" stroke-linejoin="round"/>`;
  g += `<path d="${shape}" fill="none" stroke="#fff" stroke-opacity="${opts.style === '3d' ? 0.45 : 0.25}" stroke-width="1.5" transform="translate(60 70) scale(0.9) translate(-60 -70)"/>`;
  if (showInitials) {
    const txt = badge.initials;
    const fs = txt.length >= 4 ? 24 : 30;
    const fill = contrastText(c1);
    g += `<text x="60" y="${69 + fs / 3}" text-anchor="middle" font-family="Inter, 'Helvetica Neue', Arial, sans-serif" font-weight="800" font-size="${fs}" letter-spacing="1" fill="${fill}">${esc(txt)}</text>`;
  }
  const size = opts.size ? ` height="${opts.size}" width="${Math.round(opts.size * 120 / 140)}"` : '';
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 140"${size} role="img" aria-label="${esc(opts.label || 'Badge')}">${g}</svg>`;
}

/** Small colour chip (dot or split circle) for lists and odds tables. */
export function renderChip(colours, opts = {}) {
  const [a, b] = colours;
  const id = opts.uid || uidNext();
  const s = opts.size || 16;
  const body = b
    ? `<clipPath id="${id}-c"><circle cx="8" cy="8" r="7"/></clipPath><g clip-path="url(#${id}-c)"><rect width="8" height="16" fill="${a}"/><rect x="8" width="8" height="16" fill="${b}"/></g>`
    : `<circle cx="8" cy="8" r="7" fill="${a}"/>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" width="${s}" height="${s}">${body}<circle cx="8" cy="8" r="7" fill="none" stroke="#000" stroke-opacity="0.2"/></svg>`;
}
