// engine.js — renderer, painterly materials, sky, light presets, camera, post. Pure function of frame.
import * as THREE from 'three';
export { THREE };
export const W = 1080, H = 1920, FPS = 30;
// preview scale: index.html?s=0.5 renders at half size (layout, timing and line weight stay the same)
export const SC = Math.max(.2, Math.min(2, +(new URLSearchParams(location.search).get('s') || 1))), RW = Math.round(W * SC), RH = Math.round(H * SC);
export const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const mix3 = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
const bez = (x1, y1, x2, y2) => t => { if (t <= 0 || t >= 1) return clamp(t); let s = t; for (let i = 0; i < 7; i++) { const q = 1 - s, x = 3 * q * q * s * x1 + 3 * q * s * s * x2 + s ** 3 - t, d = 3 * q * q * x1 + 6 * q * s * (x2 - x1) + 3 * s * s * (1 - x2); s = clamp(s - x / Math.max(.05, d)); } const q = 1 - s; return 3 * q * q * s * y1 + 3 * q * s * s * y2 + s ** 3; };
// e1 = the everyday move, median of 49 measured reference moves; e2 = hits early, settles long (reveals, pushes through an opening)
export const ease = {
  e1: bez(.37, 0, .59, 1), e2: bez(.2, 0, .4, 1),
  linear: t => t, inOut: t => t < .5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2, sine: t => -(Math.cos(Math.PI * t) - 1) / 2,
  out: t => 1 - (1 - t) ** 3, in: t => t * t * t, outBack: t => 1 + 2.5 * (t - 1) ** 3 + 1.5 * (t - 1) ** 2,
  smoother: t => t * t * t * (t * (t * 6 - 15) + 10),
};
export const ramp = (f, a, b, e = 'sine') => ease[e](clamp((f - a) / Math.max(1e-6, b - a)));
export const bump = (f, a, m, b) => f < m ? ramp(f, a, m) : 1 - ramp(f, m, b);
export const rng = (s) => { let x = s * 9301 + 49297; return () => { x = (x * 1664525 + 1013904223) % 4294967296; return x / 4294967296; }; };
export const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };

// ---------------------------------------------------------------- renderer
export const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(1); renderer.setSize(RW, RH); document.body.appendChild(renderer.domElement);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.shadowMap.autoUpdate = true;
renderer.toneMapping = THREE.NoToneMapping;
const rtOpt = { samples: 4, type: THREE.HalfFloatType, colorSpace: THREE.NoColorSpace };
const RT = [0, 1].map(() => { const r = new THREE.WebGLRenderTarget(RW, RH, rtOpt); r.depthTexture = new THREE.DepthTexture(RW, RH, THREE.UnsignedIntType); return r; });

export const scene = new THREE.Scene();
export const camera = new THREE.PerspectiveCamera(45, W / H, 0.2, 3200);
export const sun = new THREE.DirectionalLight(0xffffff, 3.6); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.05;
scene.add(sun, sun.target);
export const hemi = new THREE.HemisphereLight(0x88aaff, 0x4433aa, 1.6); scene.add(hemi);

export const lamps = [0, 1].map(() => { const l = new THREE.PointLight('#ffc98a', 0, 60, 1.2); l.visible = false; scene.add(l); return l; });
// shared uniforms for every world material
export const G = {
  uFogC: { value: new THREE.Color('#b9cdf5') }, uFogK: { value: 0.0011 }, uAbyC: { value: new THREE.Color('#1a2ba6') }, uAbyK: { value: 0.006 },
  uAbyY: { value: new THREE.Vector2(150, 10) }, uT: { value: 0 }, uNight: { value: 0 }, uRim: { value: new THREE.Color('#ffcf9a') },
  uUw: { value: 0 }, uWf: { value: 0 }, tCau: { value: null }, uUwS: { value: new THREE.Color('#5fbf9a') }, uUwD: { value: new THREE.Color('#0a2c36') }, uSwayA: { value: 0 }, uSwayB: { value: 0 }, uGrowA: { value: 1e4 }, uGrowB: { value: 1e4 }, uHeatA: { value: 0 }, uHeatB: { value: 0 }, uPopB: { value: 0 },
};
const FOG_FRAG = `
  { float d = distance(cameraPosition, vWP); float ab = smoothstep(uAbyY.x, uAbyY.y, vWP.y) * (1. - exp(-d * uAbyK));
    vec3 mid = mix(uAbyC, vec3(.62,.10,.55), smoothstep(.25,.0,abs(ab-.35))*.35);
    gl_FragColor.rgb = mix(gl_FragColor.rgb, mid, clamp(ab,0.,.97));
    vec3 fc_ = uFogC; if (uUw > 0.) { vec2 q_ = (vWP.xz - vec2(3000., 0.)) * .15 + vWP.y * vec2(.055, .04); float ca_ = min(texture2D(tCau, q_ + uWf * vec2(.0009, .0006)).r, texture2D(tCau, q_ * 1.31 + uWf * vec2(-.0008, .0010)).r); gl_FragColor.rgb *= 1. + uUw * (3.4 * ca_ * ca_ + 1.0 * ca_ - .12) * exp(min(vWP.y, 0.) * .075); fc_ = mix(uUwD, uUwS, smoothstep(-.80, .80, normalize(vWP - cameraPosition).y)); }
    gl_FragColor.rgb = mix(gl_FragColor.rgb, fc_, 1. - exp(-pow(d * uFogK, 1.35))); }`;
// tower deform: x shift by height (cantilever first mode)
const SWAY = `float swayOf(float y, float s){ float t = clamp(y / 330., 0., 1.15); return s * pow(t, 2.5); }`;
export const sway = (y, s) => { const t = clamp(y / 330, 0, 1.15); return s * Math.pow(t, 2.5); };
export const swayRot = (y, s) => -Math.atan((sway(y + 1, s) - sway(y - 1, s)) / 2);

// M(opts): Lambert material with painterly fog. opts.tower = 'A'|'B' adds sway/grow/heat; opts.lit = emissive window map
export const M = (o = {}) => {
  const { tower, lit, heat, std, vheat, night = 1, ink: inkA = 1, ...p } = o;
  const m = std ? new THREE.MeshStandardMaterial(p) : new THREE.MeshLambertMaterial(p);
  if (lit) { m.emissiveMap = lit; m.emissive = new THREE.Color('#ffffff'); }
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, G);
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\nvarying vec3 vWP; uniform float uSwayA,uSwayB; ${vheat ? 'attribute float aHeat; varying float vHeat;' : ''} ${SWAY}`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>\n${vheat ? 'vHeat = aHeat;' : ''}${tower ? `{ vec4 w0 = modelMatrix * vec4(transformed,1.); transformed.x += swayOf(w0.y, uSway${tower}); }` : ''}`)
      .replace('#include <fog_vertex>', `vec4 wp_ = vec4(transformed,1.);\n#ifdef USE_INSTANCING\n wp_ = instanceMatrix * wp_;\n#endif\n vWP = (modelMatrix * wp_).xyz;`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec3 vWP; uniform float uUw,uWf; uniform sampler2D tCau; uniform vec3 uUwS,uUwD; uniform vec3 uFogC,uAbyC; uniform float uFogK,uAbyK,uNight,uGrowA,uGrowB,uHeatA,uHeatB; uniform vec2 uAbyY; ${vheat ? 'varying float vHeat;' : ''}
      vec3 heatRamp(float t){ vec3 a=vec3(.20,.02,.62), b=vec3(.86,.03,.55), c=vec3(1.,.42,.12), d=vec3(1.,.86,.18), e=vec3(1.25,1.2,.85);
        return t<.25? mix(a,b,t/.25) : t<.5? mix(b,c,(t-.25)/.25) : t<.75? mix(c,d,(t-.5)/.25) : mix(d,e,(t-.75)/.25); }`)
      .replace('void main() {', `void main() {\n${tower ? `if (vWP.y > uGrow${tower}) discard;` : ''}`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n${lit ? `totalEmissiveRadiance *= uNight * ${night.toFixed(2)};` : ''}`)
      .replace('#include <opaque_fragment>', `${vheat ? `{ float hl = dot(diffuseColor.rgb, vec3(.33)); outgoingLight = mix(outgoingLight, heatRamp(clamp(vHeat,0.,1.)) * (.72 + .75 * hl), smoothstep(0.02, .22, vHeat) * .95); }` : ''}${heat ? `{ float hT = uHeat${tower}; float hv = clamp(hT * (1.25 - vWP.y / 300.), 0., 1.); float hl = dot(diffuseColor.rgb, vec3(.33)); outgoingLight = mix(outgoingLight, heatRamp(hv) * (.62 + .85 * hl), smoothstep(0.02, .35, hT) * .86); }` : ''}\n#include <opaque_fragment>`)
      .replace('#include <fog_fragment>', FOG_FRAG + (p.transparent ? '' : `\n gl_FragColor.a = ${(+inkA).toFixed(3)};`));
  };
  m.customProgramCacheKey = () => `${tower || ''}|${!!lit}|${night}|${!!heat}|${!!std}|${!!vheat}|${inkA}|${!!p.transparent}`;
  return m;
};
export const basic = (o) => { const m = new THREE.MeshBasicMaterial({ fog: false, ...o }); return m; };

// ---------------------------------------------------------------- textures
export const tex = (c, rx = 1, ry = 1, aniso = 4) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.anisotropy = aniso; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; return t; };
// soft brush blotches: the hand-painted feel of every surface
export const blotch = (g, w, h, cols, n, r0, r1, a, seed = 1) => { const r = rng(seed); for (let i = 0; i < n; i++) { const x = r() * w, y = r() * h, q = lerp(r0, r1, r()); g.globalAlpha = a * (0.4 + 0.6 * r()); g.fillStyle = cols[Math.floor(r() * cols.length)];
  for (const [dx, dy] of [[0, 0], [w, 0], [-w, 0], [0, h], [0, -h]]) { g.beginPath(); g.ellipse(x + dx, y + dy, q, q * (0.25 + 0.5 * r()), r() * 0.6 - 0.3, 0, 7); g.fill(); } } g.globalAlpha = 1; };

// ---------------------------------------------------------------- sky (painted once per preset on a dome)
const SKY = {};
export const paintCloud = (g, cx, cy, L, T, top, belly, seed, alpha = 1) => { const r = rng(seed + 11), n = 26, P = []; for (let j = 0; j < n; j++) { const u = (j / (n - 1)) * 2 - 1 + (r() - .5) * .12, th = Math.pow(Math.max(0, 1 - u * u), 0.7); P.push([cx + u * L, cy - r() * T * th, (0.16 + 0.34 * r()) * T * (0.45 + th), th]); }
  const soft = (x, y, q, col, a, hard) => { const k = g.createRadialGradient(x, y, 0, x, y, q), c0 = col.replace(/[\d.]+\)$/, '0)'); k.addColorStop(0, col); k.addColorStop(hard, col); k.addColorStop(1, c0); g.globalAlpha = a * alpha; g.fillStyle = k; g.fillRect(x - q, y - q, 2 * q, 2 * q); };
  g.save(); g.translate(0, cy); g.scale(1, 0.72); g.translate(0, -cy); for (const [x, y, q] of P) soft(x, y + q * .55, q * 1.7, belly, 0.35, 0.15); for (const [x, y, q, th] of P) soft(x, y, q * 1.25, top, 0.5 + 0.45 * th, 0.55); for (const [x, y, q, th] of P) soft(x + q * .2, y + q * .75, q * 1.0, belly, 0.28 * th, 0.2); for (const [x, y, q, th] of P) soft(x - q * .25, y - q * .3, q * .62, top, 0.75 * th, 0.5); g.restore(); g.globalAlpha = 1; };
const skyCanvas = (p) => {
  const w = 4096, h = 2048, c = canvas(w, h), g = c.getContext('2d'), r = rng(p.seed || 7);
  const gr = g.createLinearGradient(0, 0, 0, h * 0.56); p.grad.forEach(([s, col]) => gr.addColorStop(s, col)); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  if (p.stars) for (let i = 0; i < 900; i++) { g.globalAlpha = r(); g.fillStyle = '#fff'; const q = 0.5 + r() * 1.4; g.fillRect(r() * w, r() * h * 0.45, q, q); } g.globalAlpha = 1;
  if (p.sunX != null) { const sx = p.sunX * w, sy = p.sunY * h, q = g.createRadialGradient(sx, sy, 0, sx, sy, (p.sunR || 420) * 2); q.addColorStop(0, p.sunC || 'rgba(255,255,255,1)'); q.addColorStop(0.08, p.sunC || 'rgba(255,250,235,.95)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, w, h); }
  // clouds: crisp painted cumulus — belly first, then lit puffs, soft wisps at the ends
  for (let i = 0; i < p.clouds; i++) { const cy = h * lerp(p.cy0 ?? 0.16, p.cy1 ?? 0.475, Math.sqrt(r())), persp = lerp(1.35, 0.28, clamp(cy / (h * 0.5))); const cx = r() * w, sc = persp * (p.cs || 1) * (0.6 + r() * 0.8); for (const dx of [0, w, -w]) paintCloud(g, cx + dx, cy, 150 * sc, 46 * sc, p.top, p.belly, i * 7 + 3, p.ca || 0.9); }
  g.globalAlpha = 1; return c;
};
export const dome = new THREE.Mesh(new THREE.SphereGeometry(2600, 48, 32), new THREE.MeshBasicMaterial({ side: THREE.BackSide, fog: false, depthWrite: false })); dome.renderOrder = -10; scene.add(dome); const dome2 = new THREE.Mesh(dome.geometry, new THREE.MeshBasicMaterial({ side: THREE.BackSide, fog: false, depthWrite: false, transparent: true })); dome2.renderOrder = -9; dome2.scale.setScalar(.985); dome2.visible = false; scene.add(dome2);
export const SKYFN = { real: null, toon: null }; const getSky = (n, p) => SKY[n = p.seed] || (SKY[n] = (() => { const t = new THREE.CanvasTexture(p.toon && SKYFN.toon ? SKYFN.toon(p) : p.real && SKYFN.real ? SKYFN.real(p) : skyCanvas(p)); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; return t; })());

// ---------------------------------------------------------------- light presets
export const LIGHTS = {
  day: { sun: '#ffdca6', si: 4.9, dir: [0.62, 0.62, 0.55], sky: '#8fa8ff', gnd: '#5a3fb0', hi: 1.75, fog: '#9fc0fb', fk: 0.00055, aby: '#1a2fc0', ak: 0.0034, ay: [125, -30], night: 0.0, cast: [1, 1, 1], bloom: 0.45, sat: 1.16,
    skyP: { seed: 3, grad: [[0, '#0f46c8'], [0.45, '#2f7af0'], [0.78, '#7fb9fb'], [0.97, '#d9ecff'], [1, '#e9f2ff']], clouds: 30, cs: 2, top: 'rgba(255,255,255,1)', belly: 'rgba(176,196,240,1)' }, skyRot: 0 },
  gold: { sun: '#ffb765', si: 4.2, dir: [0.75, 0.34, 0.45], sky: '#b79cff', gnd: '#6a2f8f', hi: 1.55, fog: '#f3bfa6', fk: 0.0011, aby: '#4a1f9c', ak: 0.0065, ay: [190, -10], night: 0.35, cast: [1, 0.965, 0.92], bloom: 0.65, sat: 1.1,
    skyP: { seed: 5, grad: [[0, '#4a52c8'], [0.4, '#9a7fe0'], [0.72, '#f5a98e'], [0.95, '#ffe0a3'], [1, '#fff0c4']], clouds: 30, cs: 2, top: 'rgba(255,226,196,1)', belly: 'rgba(196,120,170,1)', sunX: 0.62, sunY: 0.45, sunR: 520 }, skyRot: 0 },
  gloom: { sun: '#b9c6ff', si: 1.9, dir: [0.35, 0.8, 0.5], sky: '#8f9be8', gnd: '#4b3a8c', hi: 2.1, fog: '#6f7cc0', fk: 0.0016, aby: '#1b2477', ak: 0.008, ay: [190, -10], night: 0.75, cast: [0.96, 0.97, 1], bloom: 0.6, sat: 1.12,
    skyP: { seed: 9, grad: [[0, '#1b2560'], [0.5, '#3e4d9c'], [0.85, '#7d86cf'], [1, '#a7a2dc']], clouds: 60, cs: 2.2, top: 'rgba(122,128,196,1)', belly: 'rgba(48,50,120,1)' }, skyRot: 0 },
  night: { sun: '#9fb4ff', si: 1.7, dir: [-0.45, 0.7, 0.6], sky: '#5c74e6', gnd: '#3a1f86', hi: 1.75, fog: '#2c3a9a', fk: 0.0014, aby: '#131a66', ak: 0.006, ay: [150, -10], night: 1.25, cast: [0.93, 0.95, 1.03], bloom: 0.9, sat: 1.12,
    skyP: { seed: 12, grad: [[0, '#0a1038'], [0.45, '#1a2670'], [0.82, '#4247a8'], [1, '#7a58b4']], clouds: 64, cs: 2.4, top: 'rgba(84,92,178,1)', belly: 'rgba(22,24,78,1)', stars: 0 }, skyRot: 0 },
};
const D_ = LIGHTS.day;
LIGHTS.abyss = { ...D_, aby: '#1527a8', ak: 0.011, ay: [262, 40], fk: 0.0006 };
LIGHTS.room = { ...D_, sun: '#ffe2b4', si: 4.6, dir: [0.75, 0.62, -0.62], sky: '#fff0e4', gnd: '#c98a9a', hi: 2.3, ak: 0.009, ay: [260, 40], bloom: 0.5, sat: 1.14, skyRot: 0 };
LIGHTS.ball = { ...D_, sun: '#ffd79a', si: 3.6, dir: [0.5, 0.6, -0.7], sky: '#fff2e0', gnd: '#b07ab8', hi: 2.5, ak: 0.009, ay: [260, 40], bloom: 0.75, sat: 1.12 };
LIGHTS.roomGloom = { ...LIGHTS.gloom, sun: '#cfd4ff', si: 1.6, dir: [0.75, 0.62, -0.62], sky: '#dcd2f6', gnd: '#a0688c', hi: 2.2, bloom: 0.7, fk: 0.0012 };
LIGHTS.ballGloom = { ...LIGHTS.gloom, sun: '#ffd9a8', si: 1.5, dir: [0.4, 0.8, 0.5], sky: '#ffe4c8', gnd: '#8a5a9c', hi: 2.2, bloom: 0.95, fk: 0.0012 };
LIGHTS.roomNight = { ...LIGHTS.night, sun: '#ffd9a8', si: 1.7, dir: [0.35, 0.8, 0.6], sky: '#ffdcb8', gnd: '#6a4a9c', hi: 1.9, bloom: 0.9 };
LIGHTS.ballNight = { ...LIGHTS.night, sun: '#ffdcae', si: 2.0, dir: [0.3, 0.8, 0.6], sky: '#ffe2c2', gnd: '#7a4a9c', hi: 2.1, bloom: 1.0 };
const GOLDSKY = { seed: 25, grad: [[0, '#1a2cb8'], [0.36, '#4a48dc'], [0.60, '#8f5ae0'], [0.76, '#e066c0'], [0.88, '#ff8468'], [0.96, '#ffb056'], [1, '#ffcb70']], clouds: 30, cs: 2.1, cy0: .2, top: 'rgba(255,214,190,1)', belly: 'rgba(206,96,176,1)', sunX: 0.62, sunY: 0.455, sunR: 210 };
LIGHTS.dawn = { ...LIGHTS.gold, sun: '#ffcf8e', si: 4.2, dir: [0.55, 0.62, 0.55], sky: '#b9a2ff', gnd: '#5a3fd0', hi: 1.7, fog: '#ffb99a', fk: 0.0011, aby: '#2a2fc8', ak: 0.012, ay: [-14, -70], night: .3, cast: [1, 0.975, 0.94], bloom: 0.42, sat: 1.3, skyP: GOLDSKY };
LIGHTS.field = { ...D_, si: 4.7, dir: [0.55, 0.7, 0.6], sky: '#9fb8ff', gnd: '#c06a8a', hi: 1.9, ak: 0, fk: 0.0011, fog: '#a9ccff' };
LIGHTS.arena = { ...LIGHTS.field, dir: [-0.50, 0.66, 0.72], si: 4.5 };
LIGHTS.arenaGold = { ...LIGHTS.arena, sun: '#ffc27a', si: 4.4, dir: [-0.42, 0.46, 0.80], sky: '#c0a6ff', gnd: '#a04a8a', hi: 1.9, fog: '#f3bfa6', bloom: .55, sat: 1.16, cast: [1, .975, .94], skyP: LIGHTS.gold.skyP };
LIGHTS.arenaSlow = { ...LIGHTS.night, sun: '#aab8ff', si: 1.9, dir: [-0.40, 0.62, 0.75], sky: '#6f7cf0', gnd: '#4a2aa0', hi: 1.6, ak: 0, bloom: .75, fk: .0006 };
LIGHTS.palace = { ...D_, sun: '#ffe6bc', si: 3.9, dir: [0.40, 0.74, 0.62], sky: '#eaf0ff', gnd: '#a07ac8', hi: 2.1, ak: 0, fk: .0016, fog: '#cfe4ff', bloom: .5, sat: 1.16 };
LIGHTS.house = { ...D_, sun: '#ffe2b4', si: 3.7, dir: [-0.28, 0.40, 0.92], sky: '#eadfff', gnd: '#b06a9a', hi: 1.9, ak: 0, fk: .0007, bloom: .5, sat: 1.16 };
LIGHTS.hall = { ...LIGHTS.house, sun: '#ffe6bc', si: 3.5, dir: [-0.30, 0.50, 0.80], hi: 2.2 };
LIGHTS.linksNight = { ...LIGHTS.night, sun: '#a8b8ff', si: 2.1, dir: [0.35, 0.60, 0.72], sky: '#7a86f0', gnd: '#2a2a90', hi: 1.5, ak: 0, fk: .0016, bloom: .8 };
LIGHTS.linksRain = { ...LIGHTS.gloom, sun: '#ccd2ff', si: 2.3, dir: [0.4, 0.7, 0.6], sky: '#b0b8ff', gnd: '#4a5aa8', hi: 2.0, ak: 0, fk: .0030, fog: '#8f9cd8' };
LIGHTS.houseDusk = { ...LIGHTS.gold, skyP: GOLDSKY, sun: '#ffbf78', si: 3.7, dir: [-0.35, 0.36, 0.92], sky: '#cdb0ff', gnd: '#a04a8a', hi: 1.9, ak: 0, fk: .0009, bloom: .7, sat: 1.18, cast: [1, .98, .95] };
LIGHTS.slow = { ...LIGHTS.night, sun: '#aab8ff', si: 1.9, dir: [-0.40, 0.62, 0.75], sky: '#6f7cf0', gnd: '#4a2aa0', hi: 1.6, ak: 0, bloom: .75, fk: .0006 };
LIGHTS.high = { ...D_, si: 4.6, dir: [0.6, 0.6, 0.5], gnd: '#4a63e0', hi: 1.9, fk: .0007, aby: '#1a3fd0', ak: .01, ay: [-20, -90] };
LIGHTS.space = { ...D_, si: 4.2, dir: [0.5, 0.55, 0.75], sky: '#8f9cff', gnd: '#6a3fd0', hi: 1.8, ak: 0, fk: 0, bloom: .7, skyP: { seed: 31, grad: [[0, '#0b1150'], [0.5, '#23279c'], [0.85, '#6a3fc0'], [1, '#c05ac0']], clouds: 0, stars: 1 } };
LIGHTS.snow = { ...D_, sun: '#ffd0a4', si: 4.3, dir: [0.7, 0.46, 0.62], sky: '#a8b4ff', gnd: '#7a6ae0', hi: 1.75, ak: 0, fk: 0.0017, fog: '#b79cf0', night: .6, bloom: .6, sat: 1.12, skyP: { seed: 37, grad: [[0, '#3a4ab8'], [0.5, '#7a78da'], [0.85, '#d79cd0'], [1, '#ffc0b0']], clouds: 56, cs: 2.2, top: 'rgba(222,206,255,1)', belly: 'rgba(120,110,200,1)' } };
LIGHTS.cabin = { ...D_, sun: '#ffe0ac', si: 4.2, dir: [0.85, 0.42, 0.2], sky: '#fff0e0', gnd: '#c07a9a', hi: 2.4, ak: .01, ay: [-20, -90], bloom: .65 };
LIGHTS.cabinGloom = { ...LIGHTS.gloom, sun: '#ffd9b0', si: 1.6, dir: [0.4, 0.8, 0.5], sky: '#ffe6d0', gnd: '#8a5a9c', hi: 2.2, bloom: .8, ak: .01, ay: [-20, -90], fk: .0012 };
LIGHTS.cabinNight = { ...LIGHTS.night, sun: '#ffd9a8', si: 1.8, dir: [0.35, 0.8, 0.6], sky: '#ffdfbf', gnd: '#6a4a9c', hi: 2.0, bloom: .9, ak: .01, ay: [-20, -90] };
LIGHTS.stormhi = { ...LIGHTS.gloom, sun: '#c4ccff', si: 2.3, hi: 2.2, fk: .0014, ak: .01, ay: [-20, -90] };
LIGHTS.stormnight = { ...LIGHTS.night, sun: '#b9c8ff', si: 2.6, dir: [-0.35, 0.75, 0.65], sky: '#7a8cf4', gnd: '#5a2fb0', hi: 2.0, fk: .0012, ak: .012, ay: [-16, -80] };
LIGHTS.shop = { ...D_, sun: '#ffe3b8', si: 3.9, dir: [0.42, 0.6, 0.72], sky: '#fff2e4', gnd: '#b06a9a', hi: 2.1, ak: 0, bloom: .55 };
LIGHTS.mint = { ...LIGHTS.gloom, sun: '#ffd2a0', si: 2.0, dir: [0.3, 0.7, 0.7], sky: '#b79cf0', gnd: '#c8502c', hi: 1.55, bloom: .5, ak: 0, fk: .0008, fog: '#6a3a9c', sat: 1.16 };
LIGHTS.barnNight = { ...LIGHTS.night, sun: '#c9d2ff', si: 2.4, dir: [0.1, 0.62, 0.7], sky: '#8f9cff', gnd: '#5a3aa0', hi: 2.0, bloom: .8, ak: 0, fk: .0006 };
LIGHTS.street = { ...LIGHTS.day, ak: 0, fk: 0.0016, fog: '#8fb6ff', gnd: '#7a4fb8', hi: 1.9 };
LIGHTS.street3 = { ...LIGHTS.street, dir: [-0.55, 0.62, 0.55], si: (LIGHTS.street.si || 4) * .95 };
export const POST = { ink: 0, inkW: 2.4, inkFade: 70, inkCol: [.055, .040, .062], ao: 0, bloom: 0.5, sat: 1.12, flash: 0, vig: 0.26, cast: [1, 1, 1] };
const C1 = new THREE.Color(), C2 = new THREE.Color();
const cmix = (a, b, t, out) => out.copy(C1.set(a)).lerp(C2.set(b), t);
export const applyLight = (name, focus, size = 40, name2 = null, t = 0) => {
  const A = LIGHTS[name], B = name2 ? LIGHTS[name2] : A, n = (k) => lerp(A[k], B[k], t);
  cmix(A.sun, B.sun, t, sun.color); sun.intensity = n('si'); cmix(A.sky, B.sky, t, hemi.color); cmix(A.gnd, B.gnd, t, hemi.groundColor); hemi.intensity = n('hi');
  const d = mix3(A.dir, B.dir, t), L = Math.hypot(...d), far = Math.max(160, size * 3.5);
  sun.target.position.set(...focus); sun.position.set(focus[0] + d[0] / L * far, focus[1] + d[1] / L * far, focus[2] + d[2] / L * far); sun.target.updateMatrixWorld();
  const sc = sun.shadow.camera; sc.left = sc.bottom = -size; sc.right = sc.top = size; sc.near = 1; sc.far = far * 2.2; sc.updateProjectionMatrix(); sun.shadow.normalBias = size * 0.0016; sun.shadow.bias = -0.0004;
  cmix(A.fog, B.fog, t, G.uFogC.value); G.uFogK.value = n('fk'); cmix(A.aby, B.aby, t, G.uAbyC.value); G.uAbyK.value = n('ak'); G.uAbyY.value.set(lerp(A.ay[0], B.ay[0], t), lerp(A.ay[1], B.ay[1], t)); G.uNight.value = n('night');
  { const tb = name2 ? clamp(t) : 0, swap = (m, k) => { const q = getSky(k, LIGHTS[k].skyP); if (m.map !== q) { const had = !!m.map; m.map = q; if (!had) m.needsUpdate = true; } }; swap(dome.material, name); dome2.visible = tb > 0.001 && A.skyP.seed !== B.skyP.seed; if (dome2.visible) { swap(dome2.material, name2); dome2.material.opacity = tb; } } POST.bloom = n('bloom'); POST.sat = n('sat'); POST.ink = lerp(A.ink ?? 0, B.ink ?? 0, t); POST.inkCol = A.inkCol || [.055, .040, .062]; if (A.ao != null) POST.ao = lerp(A.ao, B.ao ?? A.ao, t); POST.vig = lerp(A.vig ?? .26, B.vig ?? .26, t); POST.cast = mix3(A.cast, B.cast, t);
};

// ---------------------------------------------------------------- camera
// keys: [{f, p, l, fov, e}] — e = ease of the move INTO the key. Between two keys of one hold use 'linear' for a slow push.
// every 'linear' hold also drifts on a small arc round its target (DRIFT degrees per frame, side changes each time) and leans in a little: parallax instead of a frozen frame
export const DRIFT = { rate: .18, max: 6, in: .035 };
const orbitKey = (k, deg, dolly) => { const a = deg * Math.PI / 180, x = k.p[0] - k.l[0], y = k.p[1] - k.l[1], z = k.p[2] - k.l[2], c = Math.cos(a) * dolly, s = Math.sin(a) * dolly; return { ...k, p: [k.l[0] + x * c + z * s, k.l[1] + y * dolly, k.l[2] - x * s + z * c] }; };
export const drifted = (keys, d = DRIFT) => { const K = keys.slice(); let s = 1; for (let i = 1; i < K.length; i++) if (keys[i].e === 'linear' && keys[i].arc !== 0) { const g = Math.min(d.max, (keys[i].f - keys[i - 1].f) * d.rate / 2) * s; if (!(i > 1 && keys[i - 1].e === 'linear')) K[i - 1] = orbitKey(keys[i - 1], -g, 1 + d.in); K[i] = orbitKey(keys[i], g, 1 - d.in * .6); s = -s; } return K; };
let camPrev = null, camCur = null; const VP = () => new THREE.Matrix4().multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse);
export const camAt = (keys, f) => { const c = camAt0(keys, f); if (c.travel) { const q = camAt0(keys, f - 1); c.prev = q; } return c; };
export const camAt0 = (keys, f) => {
  const K = drifted(keys); if (f <= K[0].f) return K[0];
  for (let i = 1; i < K.length; i++) if (f <= K[i].f) { const a = K[i - 1], b = K[i], t = ease[b.e || 'inOut'](clamp((f - a.f) / Math.max(1, b.f - a.f)));
    let p = mix3(a.p, b.p, t); if (b.arc) { const s = Math.sin(Math.PI * t); p = [p[0] + b.arc[0] * s, p[1] + b.arc[1] * s, p[2] + b.arc[2] * s]; }
    return { travel: b.e !== 'linear', dof: lerp(a.dof ?? 1, b.dof ?? 1, t), p, l: mix3(a.l, b.l, t), fov: lerp(a.fov || 45, b.fov || 45, t), roll: lerp(a.roll || 0, b.roll || 0, t) }; }
  return K[K.length - 1];
};
// fitCam(points, {yaw, pitch, fov, f, e, …}) -> camera key that holds every point [x,y,z,r] inside the safe frame: sides 7 %, top 9 %, and the lowest head above the caption line. yaw 0 = from +z.
export const fitCam = (pts, o = {}) => { const fov = o.fov || 50, t = Math.tan(fov * Math.PI / 360), ya = (o.yaw || 0) * Math.PI / 180, pi = (o.pitch ?? 4) * Math.PI / 180, d = [Math.sin(ya) * Math.cos(pi), Math.sin(pi), Math.cos(ya) * Math.cos(pi)], F = d.map(v => -v), R = [Math.cos(ya), 0, -Math.sin(ya)], Up = [R[1] * F[2] - R[2] * F[1], R[2] * F[0] - R[0] * F[2], R[0] * F[1] - R[1] * F[0]].map(v => v), dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], asp = W / H, sx = o.side ?? .86, top = o.top ?? .80, bot = o.bot ?? -.86; let c = [0, 1, 2].map(i => (Math.min(...pts.map(p => p[i])) + Math.max(...pts.map(p => p[i]))) / 2), D = 3; for (let k = 0; k < 60; k++) { let x0 = 9, x1 = -9, y0 = 9, y1 = -9, zc = D; for (const p of pts) { const v = [p[0] - c[0], p[1] - c[1], p[2] - c[2]], z = Math.max(.3, D + dot(v, F)), x = dot(v, R), y = dot(v, Up), r = p[3] ?? .1; x0 = Math.min(x0, (x - r) / (z * t * asp)); x1 = Math.max(x1, (x + r) / (z * t * asp)); y0 = Math.min(y0, (y - r) / (z * t)); y1 = Math.max(y1, (y + r) / (z * t)); } const mx = (x0 + x1) / 2, my = (y0 + y1) / 2 - (top + bot) / 2, g = .6; for (let i = 0; i < 3; i++) c[i] += R[i] * mx * D * t * asp * g + Up[i] * my * D * t * g; const need = Math.max((x1 - x0) / (2 * sx), (y1 - y0) / (top - bot)); D *= 1 + (need - 1) * .6; } D = Math.max(o.min || 2.4, D) * (o.k || 1); return { ...o, p: [c[0] + d[0] * D, Math.max(o.floor ?? .5, c[1] + d[1] * D), c[2] + d[2] * D], l: c, fov }; };
export const SKY_ROT = { y: 0 };
// sunBehind(preset, camera key, dx): put the painted sun or moon behind the shot; dx in degrees moves it to the right of the picture centre
export const sunBehind = (name, c, dx = 0) => { const a = Math.atan2(c.l[0] - c.p[0], c.l[2] - c.p[2]), u = LIGHTS[name].skyP.sunX ?? .5; SKY_ROT.y = a - (u * 2 * Math.PI - Math.PI / 2) * 1 + dx * Math.PI / 180 * -1; dome.rotation.y = dome2.rotation.y = SKY_ROT.y; };
const place = (c) => { camera.near = NR.value = c.near || .2; camera.position.set(...c.p); camera.fov = c.fov || 45; camera.up.set(0, 1, 0); camera.lookAt(...c.l); if (c.roll) camera.rotateZ(c.roll); camera.updateProjectionMatrix(); camera.updateMatrixWorld(); dome.position.copy(camera.position); dome2.position.copy(camera.position); dome.rotation.y = dome2.rotation.y = SKY_ROT.y; };
// shutter for travelling moves. The references keep indoor moves crisp, so the default is light; pass mb: .8 in a camera key's film for races, long flights and crash zooms
export const BLUR = { k: .4 };
export const setCam = (c) => { POST.mb = 0; if (c.prev) { place(c.prev); camPrev = VP(); } place(c); camCur = VP(); POST.focus = c.focus || Math.hypot(c.p[0] - c.l[0], c.p[1] - c.l[1], c.p[2] - c.l[2]); POST.dof = c.dof ?? 1; POST.track = c.track || 0; if (c.prev && c.mb !== 0) POST.mb = c.mb ?? BLUR.k; };

// ---------------------------------------------------------------- post: bloom + grade + dissolve
const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); const qs = new THREE.Scene(); qs.add(quad); const qc = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); quad.frustumCulled = false;
const V = 'varying vec2 u; void main(){ u = uv; gl_Position = vec4(position.xy,0.,1.); }';
const NR = { value: .2 }; const sm = (fs, un) => new THREE.ShaderMaterial({ vertexShader: V, fragmentShader: 'varying vec2 u; uniform float uNr;' + fs, uniforms: Object.assign(un, { uNr: NR }), depthTest: false, depthWrite: false, toneMapped: false });
const bw = RW / 4, bh = RH / 4, bO = { type: THREE.HalfFloatType, depthBuffer: false }; const BT = [0, 1, 2, 3].map(() => new THREE.WebGLRenderTarget(bw, bh, bO));
const bright = sm(`uniform sampler2D t; void main(){ vec3 c = texture2D(t,u).rgb; if(any(isnan(c))||any(isinf(c))) c = vec3(0.); c = min(c, vec3(40.)); float l = max(c.r,max(c.g,c.b)); gl_FragColor = vec4(c*smoothstep(.95,1.7,l),1.); }`, { t: { value: null } });
const blur = sm(`uniform sampler2D t; uniform vec2 d; void main(){ vec3 c = texture2D(t,u).rgb*.2; float w[5]; w[0]=.17;w[1]=.12;w[2]=.07;w[3]=.03;w[4]=.01; for(int i=0;i<5;i++){ vec2 o=d*(float(i)+1.)*1.5; c+=(texture2D(t,u+o).rgb+texture2D(t,u-o).rgb)*w[i]; } gl_FragColor=vec4(c,1.); }`, { t: { value: null }, d: { value: new THREE.Vector2() } });
const fin = sm(`uniform sampler2D a,b,ba,bb; uniform float k,bl,bl2,sat,sat2,vig,flash,ba_,wipe; uniform vec3 tc, rim; 
  vec3 sh(vec3 c){ vec3 x = max(c-.82,0.); return min(c,.82) + .18*(1.-exp(-x/.22)); }
  vec3 enc(vec3 c){ return mix(c*12.92, 1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055, step(.0031308,c)); }
  vec3 gr(vec3 c, float s){ c = enc(sh(c)); float l = dot(c,vec3(.3,.59,.11)); c = mix(vec3(l),c,s); c = mix(c, c*c*(3.-2.*c), .22); return c; }
  vec3 cl(sampler2D t, vec2 p){ vec3 c = texture2D(t,p).rgb; if(any(isnan(c))||any(isinf(c))) c = texture2D(t,p+vec2(.0019,.0011)).rgb; if(any(isnan(c))||any(isinf(c))) c = vec3(.2); return c; }
  float dH(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453); } float dN(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(dH(i),dH(i+vec2(1,0)),f.x), mix(dH(i+vec2(0,1)),dH(i+vec2(1,1)),f.x), f.y); } float dFbm(vec2 p){ float a=.5,v=0.; for(int i=0;i<4;i++){ float n_ = abs(2.*dN(p)-1.); v += a*(1.-(1.-n_)*(1.-n_)); p = p*2.07+vec2(17.3,9.1); a*=.42; } return v; }
void main(){ vec3 c = gr(cl(a,u) + texture2D(ba,u).rgb*bl, sat); if(k>0.){ vec3 d = gr(cl(b,u) + texture2D(bb,u).rgb*bl2, sat2); if(wipe<.5) c = mix(c,d,k);
  else if(wipe>11.5){ // waterline: the lens sinks into the river (12: B lies under water) or comes up again (13: A lies under water). k = how much of the picture is under water; tc.z = frame
    float up = step(12.5, wipe), q_ = mix(k, 1.-k, up), T = tc.z, wv = .0085*sin(u.x*7.+T*.13)+.0050*sin(u.x*17.-T*.19+1.)+.0026*sin(u.x*41.+T*.27); float L = mix(-.05,1.05,q_)+wv, s = u.y-L; vec2 us = u + vec2(.010*sin(u.y*60.+T*.2), .055)*exp(min(s,0.)*20.)*step(s,0.); vec2 uo = u + vec2(0., .030)*smoothstep(.024,.0,s)*step(0.,s); us.y = .998-abs(.998-us.y); uo.y = .998-abs(.998-uo.y); us = clamp(us,.002,.998); uo = clamp(uo,.002,.998); /* mirrored at the edge of the picture, not smeared */
    vec3 wa = up>.5 ? gr(cl(a,us)+texture2D(ba,us).rgb*bl,sat) : gr(cl(b,us)+texture2D(bb,us).rgb*bl2,sat2); vec3 ai = up>.5 ? gr(cl(b,uo)+texture2D(bb,uo).rgb*bl2,sat2) : gr(cl(a,uo)+texture2D(ba,uo).rgb*bl,sat);
    ai = mix(ai, ai*vec3(.62,.78,.76)+vec3(.05,.09,.08), smoothstep(.020,.010,s)); wa *= 1.-.30*smoothstep(-.030,-.004,s); c = s>0. ? ai : wa; float hl = smoothstep(.0045,.0,abs(s-.0005))*.85 + smoothstep(.0030,.0,abs(s-.0175))*.30; c = mix(c, vec3(1.,.97,.88), hl*(.6+.4*sin(u.x*30.+T*.3))); }
  else if(wipe>10.5){ // back: the camera flies backwards out of A; A stays behind as the view through a gate that stands in B. tc = middle and half height of the gate at the end
    float e = k*k*(3.-2.*k), H = exp(mix(log(1.75), log(tc.z), e)), s_ = 2.35*H, s = s_/pow(1.+pow(s_,6.),1./6.); vec2 ce = mix(vec2(.5), tc.xy, e), q = (u-ce)*vec2(.5625,1.)/H; float r = q.y > .25 ? length(vec2(q.x/.58, (q.y-.25)/.75)) : max(abs(q.x)/.58, -q.y); vec2 qa = clamp(vec2(.5)+(u-ce)/s, .002, .998); vec3 ca = gr(cl(a,qa) + texture2D(ba,qa).rgb*bl, sat); ca = mix(ca, d, smoothstep(.72,1.,k));
    float m = 1.-smoothstep(.93,1.,r); vec3 gold = mix(vec3(.42,.20,.08), vec3(1.,.80,.38), smoothstep(1.,1.05,r)*(1.-smoothstep(1.10,1.17,r))); float fr = smoothstep(.96,1.,r)*(1.-smoothstep(1.15,1.18,r))*(1.-smoothstep(.70,.98,k)); c = mix(d, ca, m); c = mix(c, gold, fr); c *= 1.-.35*smoothstep(1.7,1.15,r)*step(1.17,r)*(1.-k); }
  else if(wipe>9.5){ // dive: A rushes past the edges of the picture, B opens in the depth of the point tc; rim = colour of the light on the edge
    float e = k*k*(3.-2.*k), z = exp(1.75*e*k); vec2 d0 = u-tc.xy; float dist = length(d0*vec2(.5625,1.)); vec3 ca = vec3(0.); for(int i=0;i<7;i++){ vec2 qa = tc.xy + d0/(z*(1.+.030*float(i)*e)); ca += cl(a,qa) + texture2D(ba,qa).rgb*bl; } ca = gr(ca/7., sat); float R = mix(-.10, 1.45, pow(k,1.55)), so = .10+.26*k, m = 1.-smoothstep(R-so, R, dist*(1.+.05*(dN(u*9.)-.5))); c = mix(ca, d, m); float g = m*(1.-m)*4.; c += rim*g*.42*(1.-k*k); }
  else if(wipe>8.5){ // wave: the thing at tc stays where it is, the world around it changes from there outwards
    float n_ = dFbm(u*vec2(3.4,6.)+3.), dist = length((u-tc.xy)*vec2(.5625,1.)), R = mix(-.02, 1.16, k); float m = 1.-smoothstep(R-.42, R, dist+.16*(n_-.4)); c = mix(c, d, m); float g = m*(1.-m)*4.; c += rim*g*.16; }
  else if(wipe>7.5){ // smoke: puffs of warm battle dust shoot out of the hit over A, thin out over B
    vec2 q = vec2(u.x*.5625, u.y), ce = vec2(tc.x*.5625, tc.y); float nz = dN(q*13.)*.5+dN(q*29.)*.3+dN(q*61.)*.2, ex = 1.-exp(-5.5*k); c = mix(c, d, smoothstep(.34,.52,k));
    for(int i=0;i<44;i++){ float fi = float(i); float a1 = fi*2.39996, h2 = fract(sin(fi*78.23+1.)*937.1), h3 = fract(sin(fi*3.71+2.)*91.7), h4 = fract(sin(fi*41.3)*517.3); vec2 p_ = ce + vec2(cos(a1), sin(a1)*1.25)*(.06+.62*sqrt((fi+.5)/44.))*ex + vec2(0.,.10*k*h2); float R = (.09+.10*h3)*(.25+1.25*ex); vec2 e_ = (q-p_)/R; float v = length(e_) + (nz-.5)*.75; if(v<1.){ float z = sqrt(max(0.,1.-v*v)); float li = clamp(.42 + .42*dot(e_, vec2(-.55,.75)) + .30*z + .25*(nz-.5),0.,1.); vec3 pc = mix(vec3(.40,.25,.27), mix(vec3(.93,.66,.45), vec3(1.,.84,.64), h4), li); pc += vec3(.35,.18,.05)*exp(-length(q-ce)*4.)*(1.-k); float fd = 1.-smoothstep(.42+.30*h4,.72+.28*h4,k); c = mix(c, pc, smoothstep(0.,.55,1.-v)*fd*.93); } } }
  else if(wipe>6.5){ // portal: A rushes at the point tc, B opens inside it
    float e = k*k*(3.-2.*k), z = mix(1., 6.5, e*e); vec2 asp = vec2(.5625,1.); vec2 qa = tc.xy + (u-tc.xy)/z; float R = tc.z*mix(.20,4.4,e*e*e)*step(.001,k); float dist = length((u-tc.xy)*asp); vec2 pb = mix(tc.xy, vec2(.5), e); float zb = mix(1.3,1.,e); vec2 qb = vec2(.5)+(u-pb)/zb*1.; qb = clamp(qb,0.002,.998);
    c = gr(cl(a,qa) + texture2D(ba,qa).rgb*bl, sat); vec3 bb_ = gr(cl(b,qb) + texture2D(bb,qb).rgb*bl2, sat2); float in_ = 1.-smoothstep(R-.012*z*.3, R, dist); c = mix(c, bb_, max(in_, smoothstep(.86,1.,k))); }
  else if(wipe>5.5){ // bubble: a lens with an ink ring pops open over A
    float e = 1.-pow(1.-k,3.); vec2 asp = vec2(.5625,1.); float dist = length((u-mix(tc.xy,vec2(.5),k*k))*asp), R = mix(.02, 1.25, k*k*k)+tc.z*e*(1.-k*k*k); float w = .010; if(dist<R) c = d; if(abs(dist-R)<w) c = vec3(.10,.07,.10); else if(dist>R&&dist<R+w*2.2) c = mix(vec3(1.), c, smoothstep(R+w,R+w*2.2,dist)*.4+.2); }
  else if(wipe>4.5){ float th = k*1.5708; float X = (u.x*2.-1.), Y = (u.y*2.-1.), D = 2.6; c = mix(vec3(.10,.05,.14), vec3(.34,.13,.16), 1.-abs(u.y-.5)*1.5); float best = 1e9; for(int w=0;w<2;w++){ float an = w==0 ? th : th-1.5708; float cs = cos(an), sn = sin(an); float den = D*cs - X*sn; if(abs(den)<1e-4) continue; float ss = X*D/den, zz = ss*sn, yy = Y*(D+zz)/D; if(abs(ss)>1.||abs(yy)>1.||D+zz<.2||zz>best) continue; best = zz; vec2 q = vec2(ss*.5+.5, yy*.5+.5); vec3 im = w==0 ? gr(cl(a,q)+texture2D(ba,q).rgb*bl,sat) : gr(cl(b,q)+texture2D(bb,q).rgb*bl2,sat2); im *= mix(1.,.60,sn*sn); float edg = min(1.-abs(ss), (1.-abs(yy))*1.7), fw = .075*smoothstep(0.,.25,min(k,1.-k)*2.); if(edg<fw){ float t = edg/fw; im = mix(vec3(.96,.70,.20), vec3(1.,.93,.62), smoothstep(.2,.5,t)*(1.-smoothstep(.5,.8,t))); if(t<.10||t>.88) im = vec3(.16,.125,.14); } c = im; } float pw = .04*smoothstep(0.,.25,min(k,1.-k)*2.); if(abs(X)<pw && best>-.2){ float t = abs(X)/pw; c = mix(vec3(1.,.93,.62), vec3(.82,.50,.14), t); if(t>.78) c = vec3(.16,.125,.14); } }
  else if(wipe>3.5){ float asp = 1080./1920., R = .64, cx = mix(-R*1.1, 1./1.+R*1.1, k) ; vec2 pp = vec2((u.x-.5)*asp+.0, u.y-.5); float ccx = mix(-(.5*asp+R*1.06), .5*asp+R*1.06, k); vec2 o2 = pp-vec2(ccx,0.); float r = length(o2); if(r<R){ float z = sqrt(max(0.,1.-dot(o2,o2)/(R*R))); vec3 n = vec3(o2/R, z); float ro = -k*9.; vec3 m = vec3(n.x*cos(ro)-n.y*sin(ro), n.x*sin(ro)+n.y*cos(ro), n.z); float la = asin(clamp(m.z,-1.,1.)), lo = atan(m.y,m.x); float row = floor(la/.23+.5), rw = row*.23, cnt = max(1.,floor(6.2832*cos(rw)/.25)); float lc = (floor(lo/6.2832*cnt)+.5)/cnt*6.2832; vec2 dd = vec2((lo-lc)*cos(rw), la-rw); float dr = length(dd)/.088; float li = clamp(dot(n, normalize(vec3(-.5,.65,.6))),0.,1.); c = mix(vec3(.62,.60,.86), vec3(1.,.99,.96), smoothstep(.05,.75,li)); if(dr<1.){ float q = dot(normalize(vec3(dd.x*cos(-ro)-dd.y*sin(-ro), dd.x*sin(-ro)+dd.y*cos(-ro),.02)), vec3(-.55,.75,.1)); c *= mix(.72,1.06,.5-.5*q); } if(dr>.86&&dr<1.) c *= .80; if(r>R-.011) c = vec3(.16,.125,.14); } else if(pp.x<ccx) c = d*(1.-.35*smoothstep(R+.05,R,r)); else c *= (1.-.35*smoothstep(R+.05,R,r)); }
  else if(wipe>2.5){ float h = .30, e = k*(1.+h); float ya = u.y+e, yb = u.y-(1.+h-e); if(ya<1.) c = gr(cl(a,vec2(u.x,ya)) + texture2D(ba,vec2(u.x,ya)).rgb*bl, sat); else if(yb>=0.) c = d = gr(cl(b,vec2(u.x,yb)) + texture2D(bb,vec2(u.x,yb)).rgb*bl2, sat2); else { float t = (ya-1.)/h; vec3 w = vec3(.80,.42,.22); float by = t*7., bx = u.x*5. + step(.5,fract(by*.5))*.5; vec2 f2 = vec2(fract(bx), fract(by)); w *= .86+.22*fract(sin(dot(floor(vec2(bx,by)),vec2(12.9,78.2)))*437.5); if(f2.x<.035||f2.x>.965||f2.y<.09||f2.y>.93) w = vec3(.42,.16,.20); if(t<.17){ w = mix(vec3(.96,.72,.26),vec3(1.,.90,.55),smoothstep(.0,.17,t)); } if(t>.83) w = mix(vec3(1.,.93,.80),vec3(.90,.72,.50),smoothstep(.83,1.,t)); if(abs(t-.17)<.016||abs(t-.83)<.016||t<.016||t>.984) w = vec3(.16,.125,.14); c = w; } }
  else if(wipe>1.5){ float e = mix(1.06,-.10,k), m = smoothstep(0.,.30,k), n = 8.; vec3 o = c; float xx = u.x/max(e,.02), pp = xx*n, zz = abs(fract(pp)-.5)*2., yy = .5+(u.y-.5)*(1.+m*.085*zz); bool in_ = u.x<e && yy>0. && yy<1.; c = d*(1.-.45*m*smoothstep(.09,0.,u.x-e)*step(e,u.x)); if(in_){ o = gr(cl(a,vec2(min(xx,1.),yy)) + texture2D(ba,vec2(min(xx,1.),yy)).rgb*bl, sat); float side = step(.5,fract(pp)); o *= mix(1., mix(1.10,.62,side)+.12*zz, m); float lw = .0045/max(e,.05)*n*.5; float ln = min(min(fract(pp),1.-fract(pp)), abs(fract(pp)-.5)); o = mix(o, vec3(.16,.125,.14), m*(1.-smoothstep(lw*.6,lw,ln))); c = o; if(e-u.x<.010) c = vec3(.16,.125,.14); } } else { float q = u.x + (u.y-.5)*.34, e = mix(1.42,-.52,k), w = .20, s = q-e; float fo = .030 + .012*sin(u.y*61.) + .010*sin(u.y*117.+k*9.); if(s>w) c = d; else if(s>0.){ float t = s/w; vec3 st = mix(vec3(.56,.63,.80), vec3(.97,.99,1.), smoothstep(.0,.28,t)); st = mix(st, vec3(.78,.84,.97), smoothstep(.30,.55,t)); st = mix(st, vec3(1.), smoothstep(.0,.04,.10-abs(t-.68+.15*(u.y-.5)))*.8); st = mix(st, vec3(.66,.72,.88), smoothstep(.82,1.,t)); c = st; if(t<.045||t>.955) c = vec3(.16,.125,.14); if(abs(t-.22)<.012) c = mix(c,vec3(.35,.4,.6),.6); } else if(s>-fo){ c = mix(vec3(1.), vec3(.86,.84,.95), smoothstep(-fo*.5,0.,s)); if(s<-fo+.008) c = vec3(.16,.125,.14); } } }
  vec2 q=(u-.5)*vec2(.9,1.); c *= 1.-vig*smoothstep(.28,.78,length(q)); c = mix(c, vec3(1.), flash); gl_FragColor=vec4(clamp(c,0.,1.),1.); }`,
  { a: { value: null }, b: { value: null }, ba: { value: null }, bb: { value: null }, k: { value: 0 }, bl: { value: .5 }, bl2: { value: .5 }, sat: { value: 1.1 }, sat2: { value: 1.1 }, vig: { value: .26 }, flash: { value: 0 }, wipe: { value: 0 }, tc: { value: new THREE.Vector3(.5, .5, .3) }, rim: { value: new THREE.Vector3(1, .72, .34) } });
const pass = (mat, rt) => { quad.material = mat; renderer.setRenderTarget(rt); renderer.render(qs, qc); };
const bloomOf = (src, i) => { bright.uniforms.t.value = src.texture; pass(bright, BT[i * 2]); const A = BT[i * 2], B = BT[i * 2 + 1]; for (const s of [1, 2.4]) { blur.uniforms.t.value = A.texture; blur.uniforms.d.value.set(s / bw, 0); pass(blur, B); blur.uniforms.t.value = B.texture; blur.uniforms.d.value.set(0, s / bh); pass(blur, A); } return A.texture; };
const hO = { type: THREE.HalfFloatType, depthBuffer: false }; const LR = [0, 1].map(() => new THREE.WebGLRenderTarget(RW, RH, hO)), hb = [0, 1].map(() => new THREE.WebGLRenderTarget(RW / 2, RH / 2, hO));
const LIN = 'float lin(float z){ float n=uNr, f=3200.; return 2.*n*f/(f+n-(z*2.-1.)*(f-n)); } vec3 ok(vec3 c){ return (any(isnan(c))||any(isinf(c))) ? vec3(.2) : min(c,vec3(12.)); }';
const gather = sm(`uniform sampler2D t,z; uniform float F,K; ${LIN} void main(){ float d0 = lin(texture2D(z,u).r), r0 = clamp(K*(1./F-1./d0),0.,9.); vec3 c = ok(texture2D(t,u).rgb); float w = 1.; if(r0>.4){ for(int i=0;i<14;i++){ float a = float(i)*2.39996, q = sqrt((float(i)+.7)/14.); vec2 o = vec2(cos(a),sin(a))*q*r0/vec2(1080.,1920.); float d = lin(texture2D(z,u+o).r); float k = smoothstep(F*1.02, F*1.12, d); c += ok(texture2D(t,u+o).rgb)*k; w += k; } } gl_FragColor = vec4(c/w, clamp(r0/2.2,0.,1.)); }`, { t: { value: null }, z: { value: null }, F: { value: 5 }, K: { value: 20 } });
const lensM = sm(`uniform sampler2D t,z,h; uniform float mb; uniform mat4 inv, prev; ${LIN} void main(){ vec4 s = texture2D(h,u); vec3 c = mix(ok(texture2D(t,u).rgb), s.rgb, s.a); gl_FragColor = vec4(c,1.); }`, { t: { value: null }, z: { value: null }, h: { value: null } });
const mblur = sm(`uniform sampler2D t,z; uniform mat4 inv, prev; uniform float mb, nr; uniform vec3 eye; vec3 ok(vec3 c){ return (any(isnan(c))||any(isinf(c))) ? vec3(.2) : min(c,vec3(12.)); } void main(){ float dz = min(texture2D(z,u).r, .99995); vec4 w = inv*vec4(u*2.-1., dz*2.-1., 1.); w /= w.w; vec4 q = prev*w; vec2 v = (u-(q.xy/q.w*.5+.5))*.5*mb; if(nr>0.) v *= smoothstep(nr*1.10, nr*1.45, length(w.xyz-eye)); float L = length(v*vec2(1080.,1920.)); if(L>46.) v *= 46./L; vec3 c = vec3(0.); for(int i=0;i<9;i++){ float k = (float(i)/8.-.5); c += ok(texture2D(t,u+v*k).rgb); } gl_FragColor = vec4(c/9.,1.); }`, { t: { value: null }, z: { value: null }, inv: { value: new THREE.Matrix4() }, prev: { value: new THREE.Matrix4() }, mb: { value: 0 }, nr: { value: 0 }, eye: { value: new THREE.Vector3() } });
const aoT = [0, 1].map(() => new THREE.WebGLRenderTarget(RW / 2, RH / 2, { type: THREE.HalfFloatType, depthBuffer: false })), AOL = [0, 1].map(() => new THREE.WebGLRenderTarget(RW, RH, hO));
const aoM = sm(`uniform sampler2D z; uniform float tn; ${LIN} float L(vec2 p){ return lin(texture2D(z,p).r); } void main(){ vec2 ts = vec2(textureSize(z,0)); vec2 uc = (floor(u*ts)+.5)/ts; float d = L(uc); if(d>90.){ gl_FragColor = vec4(1.,d,0.,1.); return; } float R = .42/(d*tn); R = clamp(R, .004, .16); vec2 px = vec2(1.7778,1.), dx = vec2(max(1.,floor(ts.x*.0018+.5))/ts.x,0.), dy = vec2(0.,max(1.,floor(ts.y*.001+.5))/ts.y); float r0 = fract(sin(dot(floor(u*vec2(540.,960.)),vec2(12.9898,78.233)))*43758.5453)*6.283; float gx = (1./L(uc+dx)-1./L(uc-dx))/(2.*dx.x), gy = (1./L(uc+dy)-1./L(uc-dy))/(2.*dy.y); float o = 0.; for(int i=0;i<8;i++){ float a = r0+float(i)*2.39996, q = sqrt((float(i)+.5)/8.); vec2 of = vec2(cos(a),sin(a))*q*R*px*.5625*vec2(1.,1.7778); vec2 q1 = (floor((u+of)*ts)+.5)/ts; float e = 1./max(1e-4, 1./d + dot(vec2(gx,gy), q1-uc)), s = L(q1); if (e < 0. || e > d*1.8) e = d; float df = e-s; o += smoothstep(.02,.16,df)*(1.-smoothstep(.5,1.3,df)); } gl_FragColor = vec4(clamp(1.-o/8.*1.55,0.,1.),d,0.,1.); }`, { z: { value: null }, tn: { value: .5 } });
const aoT2 = new THREE.WebGLRenderTarget(RW / 2, RH / 2, { type: THREE.HalfFloatType, depthBuffer: false });
const aoS = sm(`uniform sampler2D h; void main(){ vec4 c = texture2D(h,u); float a = c.x, w = 1.; for(int y=-1;y<=1;y++) for(int x=-1;x<=1;x++){ if(x==0&&y==0) continue; vec4 s = texture2D(h,u+vec2(float(x),float(y))*vec2(1.5/540.,1.5/960.)); float q = 1./(1.+abs(s.y-c.y)*14.); a += s.x*q; w += q; } gl_FragColor = vec4(a/w,c.y,0.,1.); }`, { h: { value: null } });
const aoB = sm(`uniform sampler2D t,h; uniform float k; vec3 ok(vec3 c){ return (any(isnan(c))||any(isinf(c))) ? vec3(.2) : min(c,vec3(12.)); } void main(){ vec4 t0 = texture2D(t,u); vec3 c = ok(t0.rgb); vec4 s = texture2D(h,u); float a = mix(1., s.x, k*smoothstep(90.,40.,s.y)*(1.-clamp(-t0.a,0.,1.))); gl_FragColor = vec4(c*mix(vec3(.30,.26,.46),vec3(1.),a), 1.); }`, { t: { value: null }, h: { value: null }, k: { value: .9 } });
const ambient = (rt, i) => { if (!POST.ao) return rt; aoM.uniforms.z.value = rt.depthTexture; aoM.uniforms.tn.value = Math.tan(camera.fov * Math.PI / 360) * 2; pass(aoM, aoT[i]); const m = aoB.uniforms; aoS.uniforms.h.value = aoT[i].texture; pass(aoS, aoT2); m.t.value = rt.texture; m.h.value = aoT2.texture; m.k.value = POST.ao; pass(aoB, AOL[i]); return { texture: AOL[i].texture, depthTexture: rt.depthTexture }; };
// ---------------------------------------------------------------- ink: line art on the 3D world, from the depth buffer alone.
// 1/z is linear on any plane, so its second difference is 0 on flat faces and jumps at creases and silhouettes. A silhouette is drawn on the NEAR side only (no halo behind people).
// Each material writes its line strength into alpha: M({ ink: 0 }) = no lines (grass, leaves, smoke), 1 = full lines. Characters write 0 because they carry their own drawn outline.
const inkT = [0, 1].map(() => new THREE.WebGLRenderTarget(RW, RH, { type: THREE.HalfFloatType, depthBuffer: false })), inkO = [0, 1].map(() => new THREE.WebGLRenderTarget(RW, RH, hO));
const inkM = sm(`uniform sampler2D t,z; uniform float tn, wpx, fd; float iw(vec2 p){ float n=uNr, f=3200.; return (f+n-(texture2D(z,p).r*2.-1.)*(f-n))/(2.*n*f); }
  void main(){ float w = iw(u), d = 1./w, m = texture2D(t,u).a; if(d>600.||m<.02){ gl_FragColor = vec4(0.); return; } float r = wpx*(1.+3.4/max(d,1.2))*mix(1.,.72,smoothstep(8.,45.,d)); vec2 px = r/vec2(1080.,1920.); float k = d/(tn/1920.*r), neg = 0., pos = 0.;
    for(int i=0;i<4;i++){ float a = float(i)*.7853982; vec2 o = vec2(cos(a),sin(a))*px; vec2 q = abs(u-.5)+abs(o); float l = max(q.x,q.y) > .5 ? 0. : (iw(u+o)+iw(u-o)-2.*w)*k; neg = max(neg,-l); pos = max(pos,l); }
    float th = .50+.011*d; float e = smoothstep(th, th*1.9, neg), c = smoothstep(th*1.1, th*2., pos)*(1.-smoothstep(5.,9.,pos))*.75; gl_FragColor = vec4(max(e,c)*m*exp(-pow(d/fd,1.3)),0.,0.,1.); }`, { t: { value: null }, z: { value: null }, tn: { value: .9 }, wpx: { value: 2.4 }, fd: { value: 70 } });
const inkC = sm(`uniform sampler2D t,e; uniform float k; uniform vec3 col; void main(){ vec4 c = texture2D(t,u); vec2 p = .62/vec2(1080.,1920.); float a = texture2D(e,u).r*.36 + (texture2D(e,u+vec2(p.x,p.y)).r+texture2D(e,u+vec2(-p.x,p.y)).r+texture2D(e,u+vec2(p.x,-p.y)).r+texture2D(e,u-p).r)*.16; gl_FragColor = vec4(mix(c.rgb, col*.62+min(c.rgb,vec3(1.))*.13, clamp(a*k,0.,1.)), c.a); }`, { t: { value: null }, e: { value: null }, k: { value: 1 }, col: { value: new THREE.Vector3() } });
const inked_ = (rt, src, i) => { if (!POST.ink) return rt; const m = inkM.uniforms; m.t.value = src.texture; m.z.value = src.depthTexture; m.tn.value = Math.tan(camera.fov * Math.PI / 360) * 2; m.wpx.value = POST.inkW; m.fd.value = POST.inkFade; pass(inkM, inkT[i]); const c = inkC.uniforms; c.t.value = rt.texture; c.e.value = inkT[i].texture; c.k.value = POST.ink; c.col.value.set(...POST.inkCol); pass(inkC, inkO[i]); return { texture: inkO[i].texture, depthTexture: src.depthTexture }; };
const lens = (rt0, i) => { const rt = inked_(ambient(rt0, i), rt0, i); let out = rt; const K = 26 * POST.dof; if (K > 1 && POST.focus < 26) { gather.uniforms.t.value = rt.texture; gather.uniforms.z.value = rt.depthTexture; gather.uniforms.F.value = POST.focus * 1.12 + .25; gather.uniforms.K.value = K; pass(gather, hb[i]); lensM.uniforms.t.value = rt.texture; lensM.uniforms.h.value = hb[i].texture; pass(lensM, LR[i]); out = LR[i]; }
  if (POST.mb > 0 && camPrev) { const v = new THREE.Vector3(0, 0, -POST.focus).applyMatrix4(camera.matrixWorld), a = v.clone().applyMatrix4(camCur), b = v.clone().applyMatrix4(camPrev), px = Math.hypot((a.x - b.x) * W / 2, (a.y - b.y) * H / 2); if (px > 9) { const m = mblur.uniforms; m.t.value = out.texture; m.z.value = rt.depthTexture; m.inv.value.copy(camCur).invert(); m.prev.value.copy(camPrev); m.mb.value = POST.mb; m.nr.value = POST.track || 0; m.eye.value.copy(camera.position); pass(mblur, MB[i]); out = MB[i]; } } return out; }; const MB = [0, 1].map(() => new THREE.WebGLRenderTarget(RW, RH, hO));
// draws = [fnA, fnB?]; each sets the stage for a run; k = dissolve amount toward B
export const TRC = { c: [.5, .5], r: .3, rim: [1, .72, .34] }; // transition centre (0-1, y up) and radius, set by film.js
export const compose = (fnA, fnB, k, wipe = 0) => {
  const u = fin.uniforms; POST.flash = 0; if (globalThis.LINT) { globalThis.LINT_SIDE = 0; fnA(); globalThis.LINT_MID = globalThis.LINT.length; if (fnB && k > 0) { globalThis.LINT_SIDE = 1; fnB(); } return; } fnA(); renderer.setRenderTarget(RT[0]); renderer.render(scene, camera); const ra = lens(RT[0], 0); u.a.value = ra.texture; u.ba.value = bloomOf(ra, 0); u.bl.value = POST.bloom; u.sat.value = POST.sat; let fl = POST.flash;
  if (fnB && k > 0) { fnB(); renderer.setRenderTarget(RT[1]); renderer.render(scene, camera); const rb = lens(RT[1], 1); u.b.value = rb.texture; u.bb.value = bloomOf(rb, 1); u.bl2.value = POST.bloom; u.sat2.value = POST.sat; }
  u.k.value = fnB ? k : 0; u.wipe.value = wipe; u.tc.value.set(TRC.c[0], TRC.c[1], TRC.r); u.rim.value.set(...TRC.rim); u.vig.value = POST.vig; u.flash.value = fl; pass(fin, null);
};
