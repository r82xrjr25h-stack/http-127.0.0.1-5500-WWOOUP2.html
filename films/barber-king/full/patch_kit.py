import re
p='film/src/engine.js'; s=open(p).read()
s=s.replace("else if (p.disc) U.disc.value.set(3.2, 2.7, 1.9);","else if (p.discV) U.disc.value.set(...p.discV); else if (p.disc) U.disc.value.set(3.2, 2.7, 1.9);",1)
s=s.replace("if (p.moon) U.disc","if (p.discV) U.disc.value.set(...p.discV); else if (p.moon) U.disc",1)
s=s.replace("const key = [p.az, p.el, p.cov].join();","const key = p.bake || [p.az, p.el, p.cov].join();",1)
s=s.replace("const U = { A:","const U = { rc: { value: new THREE.Vector2(1, 0) }, A:",1)
s=s.replace("uniform vec2 co;uniform float lk;uniform sampler2D D;${SIDE}${DOME}","uniform vec2 co,rc;uniform float lk;uniform sampler2D D;${SIDE}${DOME}",1)
s=s.replace("vec4 k=texture2D(D,dome(v));","vec4 k=texture2D(D,dome(vec3(rc.x*v.x-rc.y*v.z,v.y,rc.y*v.x+rc.x*v.z)));",1)
s=s.replace("return { renderer, scene, camera,","return { stars, dome, renderer, scene, camera,",1)
s=s.replace("sun.intensity = setL(","U.star.value = p.star; sun.intensity = setL(",1)
s=s.replace("// ---- the grade.","""// a preset between two others: every colour and number slides; o overrides fields. The clouds keep the picture baked for `bake`.
export const mixLight = (a, b, k, o = {}) => { const A = LIGHTS[a], B = LIGHTS[b], hx = (c) => { const n = parseInt(c.slice(1), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }, m = (x, y) => Array.isArray(x) ? x.map((v, i) => m(v, y[i])) : typeof x === 'string' ? '#' + hx(x).map((v, i) => Math.round(lerp(v, hx(y)[i], k)).toString(16).padStart(2, '0')).join('') : lerp(x, y, k), d = { mix: [1.02, .98, 1], haze: .4, cov: 0, lamp: [0, 0, 0] }, r = {}; for (const f of ['A', 'B', 'wide', 'mix', 'halo', 'ca', 'cb', 'key', 'fill', 'gnd', 'fog', 'fogD', 'haze', 'veil', 'star', 'lamp']) r[f] = m(A[f] ?? d[f], B[f] ?? d[f]); const low = (P) => P.low || [...P.cb.slice(0, 2), 0], bank = (P) => P.bank || P.ca.slice(0, 2); r.low = m(low(A), low(B)); r.bank = m(bank(A), bank(B)); r.az = lerp(A.az, B.az, k); r.el = lerp(A.el, B.el, k); r.disc = '#fff'; return LIGHTS.mix = { ...r, ...o }; };

// ---- the grade.""",1)
open(p,'w').write(s)
p='film/src/cast.js'; s=open(p).read()
s=s.replace("uniform vec4 uQ[8];uniform vec3 uHair,uBrow;","uniform vec4 uQ[8];uniform float uPale;uniform vec3 uHair,uBrow;",1)
s=s.replace("sk=mix(sk,vec3(.985,.945,.895),smoothstep(.55,1.,f));","sk=mix(sk,vec3(.985,.945,.895),smoothstep(.55,1.,f));{float pl=smoothstep(-.10,.10,normalize(vO).y-(1.12-2.3*uPale));sk=mix(sk,mix(vec3(.40,.46,.66),vec3(.66,.74,.90),smoothstep(-.25,.62,f)),pl*.92*step(.001,uPale));}",1)
s=s.replace("this.skull = mesh(headGeo(q), paint({ FACE: 1 }, { uQ: { value: this.Q },","this.uPale = { value: 0 }; this.skull = mesh(headGeo(q), paint({ FACE: 1 }, { uQ: { value: this.Q }, uPale: this.uPale,",1)
# instancing for painted things (foam mountain)
s=s.replace("const FACEGL = `","const INST = `\n#ifdef USE_INSTANCING\n{mat4 IM=instanceMatrix;p=(IM*vec4(p,1.)).xyz;n=mat3(IM)*n;m=mat3(IM)*m;}\n#endif`;\nconst FACEGL = `",1)
s=s.replace("void main(){${VMAIN}\n#ifdef FACE\nvO","void main(){${VMAIN}${INST}\n#ifdef FACE\nvO",1)
s=s.replace("`${VERT}\\nvoid main(){${VMAIN}\\ngl_Position","`${VERT}\\nvoid main(){${VMAIN}${INST}\\ngl_Position",1)
s+="\nexport const KIT = { Part, grid, lathe, sweep, ball, at, aim, cap, prop, mesh, propM, paint, depth, spike, HR, GOLD, FOAM, foamBalls, col, hash, V, cyl };\n"
open(p,'w').write(s)
p='film/src/set_street.js'; s=open(p).read()
s=s.replace("onLight('golden');\n","onLight('golden'); const onMix = (a, b, k, p) => { const cs = () => [...['mt', 'hill', 'tree'].flatMap(q => FU[q].map(v => v.value)), U.dust.value, farM.emissive, wm.emissive]; onLight(a); const c0 = cs().map(c => c.clone()), n0 = [farM.emissiveIntensity, kLamp, glowM.emissiveIntensity, wm.emissiveIntensity, leafM.emissiveIntensity]; onLight(b); cs().forEach((c, i) => { const q = c.clone(); c.copy(c0[i]); c.lerp ? c.lerp(q, k) : 0; }); const L = (x, y) => x + (y - x) * k; farM.emissiveIntensity = L(n0[0], farM.emissiveIntensity); kLamp = L(n0[1], kLamp); glowM.emissiveIntensity = L(n0[2], glowM.emissiveIntensity); wm.emissiveIntensity = L(n0[3], wm.emissiveIntensity); leafM.emissiveIntensity = L(n0[4], leafM.emissiveIntensity); const az = p.az * PI / 180, el = p.el * PI / 180; FS.s.value.set(sin(az) * cos(el), sin(el), -cos(az) * cos(el)); FS.w.value.set(p.wide[0] * PI / 180, p.wide[1] * PI / 180); };\n",1)
s=s.replace("return { group: G, tick, onLight,","return { group: G, tick, onLight, onMix,",1)
open(p,'w').write(s)
