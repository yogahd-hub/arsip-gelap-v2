// ##################################################################################################
// #  SCENE   "Jembatan Pelangi yang Putus di Hutan Bintang" — 13 shot, waktu dari SPEC              #
// ##################################################################################################
const stage = makeStage({ sky: '#ffc27d', sun: 1.8, hemi: 1.35, ground: '#b9a0e0', shadow: [-34, 34, 34, -34], glow: .7, sunFrom: [-18, 16, 12] });
const { scene, camera } = stage;
stage.sun.shadow.mapSize.set(2048, 2048); stage.sun.color.set('#ffd9a0');
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const SKY_A = new THREE.Color('#ffc27d'), SKY_B = new THREE.Color('#b783e8'), SKY_C = new THREE.Color('#5b4cb8');
const emis = (color, k = 0) => new THREE.MeshStandardMaterial({ color, emissive: new THREE.Color(color), emissiveIntensity: k, roughness: .35, vertexColors: true });

// ---------------------------------------------------------------- two cliffs and the chasm (gap between x -4 and 4, runs along z)
for (const s of [-1, 1]) {
  add(scene, block(70, 1, 120, { r: .3, shade: 0 }), '#6fcf8a', s * 39, -.5, 0).castShadow = false;
  add(scene, block(70, 32, 120, { r: .6, shade: .35 }), '#a7795a', s * 39, -17, 0).castShadow = false;
  for (let z = -40; z < 40; z += 3.2) add(scene, block(1.4, 2 + (Math.abs(z * 7) % 3), 3, { r: .3 }), '#93684c', s * 4.3, -1.6 - (Math.abs(z * 3) % 2), z).castShadow = false;   // ragged edge
}
add(scene, block(9, 1, 120, { r: .2, shade: 0 }), '#3b2f6b', 0, -30, 0).castShadow = false;
const fogs = [-6, -10, -15].map((y, i) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(8.6, 120), new THREE.MeshBasicMaterial({ color: i ? '#e9dcff' : '#ffffff', transparent: true, opacity: .32 - i * .05, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.position.y = y; scene.add(m); return m; });
{ const r = rng(5); for (let i = 0; i < 160; i++) { const x = (r() < .5 ? -1 : 1) * (5 + r() * 40), z = (r() - .5) * 90; if (x < -4 && Math.abs(z) < 2.4) continue; add(scene, block(.5, .2, .5, { r: .08 }), ['#5dbf7a', '#86dca0', '#ffffff', '#c9a8ff', '#ffe27a'][Math.floor(r() * 5)], x, .05, z).castShadow = false; } }
for (let x = -40; x < -4.6; x += 1.5) add(scene, block(1.4, .16, 2.6, { r: .22, shade: .1 }), Math.floor(x) % 2 ? '#d9a46b' : '#c98f5a', x, .03, (x * 13 % 5) * .04).castShadow = false;   // dirt path

// ---------------------------------------------------------------- star forest: blocky trees with pale-blue leaves that sparkle
const sparkTex = paint(128, 128, (g) => { const s = g.createRadialGradient(64, 64, 0, 64, 64, 64); s.addColorStop(0, 'rgba(255,255,255,1)'); s.addColorStop(.3, 'rgba(255,250,230,.5)'); s.addColorStop(1, 'rgba(255,240,200,0)'); g.fillStyle = s; g.fillRect(0, 0, 128, 128); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(64, 2); g.lineTo(70, 58); g.lineTo(126, 64); g.lineTo(70, 70); g.lineTo(64, 126); g.lineTo(58, 70); g.lineTo(2, 64); g.lineTo(58, 58); g.fill(); });
const spark = (c = [2, 2, 1.8]) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: sparkTex, color: new THREE.Color(...c), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); scene.add(s); return s; };
const twinkles = [];
function starTree(x, z, s = 1, leaf = '#a6ecff') {
  const g = group(scene, x, 0, z); g.scale.setScalar(s);
  add(g, block(1.1, 4.2, 1.1, { r: .15 }), '#7a5236', 0, 2.1, 0);
  add(g, block(4.6, 3.2, 4.6, { r: .5 }), leaf, 0, 5.6, 0); add(g, block(3.3, 2.4, 3.3, { r: .45 }), '#d2f6ff', .3, 8.0, -.2); add(g, block(2.4, 1.8, 2.4, { r: .4 }), '#7fd8ff', -.9, 5.2, 1.7);
  for (let i = 0; i < 4; i++) { const sp = spark([2.2, 2.2, 1.6]); sp.userData = { x: x + (i - 1.5) * 1.3 * s, y: (5 + (i % 2) * 2.6) * s, z: z + 2.4 * s, ph: x * 3 + i * 1.9, s }; twinkles.push(sp); }
  return g;
}
for (const [x, z, s, c] of [[-20, -9, 1.2], [-26, 6, 1.3, '#c8f2ff'], [-33, -4, 1.1], [-17, 10, 1.0, '#9fe6d8'], [-30, -16, 1.4], [-40, 9, 1.4, '#c8f2ff'], [-22, 18, 1.2], [-9, -16, 1.1, '#9fe6d8'], [-36, 22, 1.3],
  [12, -12, 1.2], [10, 11, 1.1, '#c8f2ff'], [26, -9, 1.3], [24, 12, 1.2, '#9fe6d8'], [32, -18, 1.4], [30, 22, 1.3], [40, 2, 1.5, '#c8f2ff'], [15, 24, 1.2]]) starTree(x, z, s, c);
function twinkle(t, k = 1) { twinkles.forEach((s) => { const d = s.userData, b = Math.max(0, Math.sin(t * 2.6 + d.ph)); s.position.set(d.x, d.y, d.z); s.scale.setScalar(k * (.4 + 1.1 * b * b) * d.s); }); }
// the big tree with roots, where the magic blocks hide
const BIG = [-13, -7];
{ const g = group(scene, BIG[0], 0, BIG[1]); g.scale.setScalar(1.7);
  add(g, block(2.2, 6, 2.2, { r: .3 }), '#6e4a30', 0, 3, 0); add(g, block(6.4, 4.2, 6.4, { r: .6 }), '#9fe6ff', 0, 7.6, 0); add(g, block(4.6, 3, 4.6, { r: .5 }), '#d2f6ff', .4, 10.6, -.3); add(g, block(3.4, 2.4, 3.4, { r: .4 }), '#7fd8ff', -1.6, 7.0, 2.2);
  for (const [a, l] of [[20, 2.8], [70, 2.4], [130, 2.6], [200, 2.2], [260, 2.7], [320, 2.5]]) { const r = group(g, 0, 0, 0); r.rotation.y = a * D; add(r, block(.7, .55, l, { r: .2 }), '#6e4a30', 0, .25, 1.1 + l / 2, -8, 0, 0); } }
// fireflies
const FF = [...Array(60)].map((_, i) => { const r = rng(200 + i); return { x: -34 + r() * 64, z: -20 + r() * 34, y0: r() * 8, v: .5 + r() * .7, ph: r() * 6 }; });
const ffM = new THREE.InstancedMesh(block(.22, .22, .22, { r: .05 }), glowing('#fff27a', 2.2), FF.length); ffM.frustumCulled = false; scene.add(ffM);
function fireflies(t) { const M = new THREE.Matrix4(); FF.forEach((f, i) => { const y = (f.y0 + t * f.v) % 10 + .5; M.makeRotationY(t + f.ph).setPosition(f.x + .6 * Math.sin(t + f.ph), y, f.z + .6 * Math.cos(t * .8 + f.ph)); ffM.setMatrixAt(i, M); }); ffM.instanceMatrix.needsUpdate = true; }
// sky stars (show at dusk)
const SK = [...Array(90)].map((_, i) => { const r = rng(400 + i); return { x: -80 + r() * 160, y: 35 + r() * 60, z: -90 + r() * 40, s: .5 + r() * 1.1, ph: r() * 6 }; });
const skM = new THREE.InstancedMesh(block(1, 1, 1, { r: .15 }), glowing('#fff6c8', 2.4), SK.length); skM.frustumCulled = false; scene.add(skM);
function skyStars(t, k) { const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(); SK.forEach((s, i) => { Q.setFromEuler(E.set(0, 0, .785)); M.compose(V3(s.x, s.y, s.z), Q, V3(1, 1, 1).multiplyScalar(Math.max(1e-4, k * s.s * (.7 + .3 * Math.sin(t * 3 + s.ph))))); skM.setMatrixAt(i, M); }); skM.instanceMatrix.needsUpdate = true; }

// ---------------------------------------------------------------- the rainbow bridge: 7 planks over the gap, 2-3-4 are missing at first
const PL = 8 / 7, PCOL = ['#ff8a3d', '#4fd47a', '#ff4b4b', '#ffd23f', '#4fa8ff', '#7b6cff', '#d06cff'];
const planks = PCOL.map((c, i) => { const m = new THREE.Mesh(block(1, 1, 1, { r: .12 }), emis(c, .25)); m.castShadow = m.receiveShadow = true; m.position.set(-4 + PL * (i + .5), -.2, 0); m.scale.set(PL - .04, .4, 3.2); scene.add(m); return m; });
for (const s of [-1, 1]) for (const x of [-4.4, 4.4]) { add(scene, block(.7, 2.4, .7, { r: .2 }), '#f3e9ff', x, 1.0, s * 1.9); add(scene, ball(.38), glowing('#fff3a8', 1.8), x, 2.5, s * 1.9); }
const rails = PCOL.map((c, i) => [-1, 1].map((s) => { const p = add(scene, block(.22, 1.2, .22, { r: .08 }), c, -4 + PL * (i + .5), .6, s * 1.5); return p; }));
const HOLE = [2, 3, 4];
// falling fragments for 1C
const FR = [...Array(18)].map((_, i) => { const r = rng(600 + i); const k = HOLE[i % 3]; return { x: -4 + PL * (k + .5) + (r() - .5) * .8, z: (r() - .5) * 2.6, c: PCOL[k], s: .35 + r() * .5, vy: r() * 2, sp: (r() - .5) * 6, d: r() * .4 }; });
const frags = FR.map((f) => { const m = add(scene, block(1, 1, 1, { r: .15 }), emis(f.c, .6), 0, -99, 0); return m; });
const fragSparks = FR.map(() => spark([1.8, 1.7, 1.4]));
function fallFrags(a) { FR.forEach((f, i) => { const tt = Math.max(0, a - f.d), y = -.3 + f.vy * tt - 4.5 * tt * tt, k = 1 - smooth(.7, 1.6, tt); const m = frags[i]; m.visible = a > 0; m.position.set(f.x, y, f.z); m.rotation.set(f.sp * tt, f.sp * .6 * tt, f.sp * .3 * tt); m.scale.setScalar(Math.max(1e-4, f.s * k)); const s = fragSparks[i]; s.visible = a > 0; s.position.set(f.x, y, f.z + .3); s.scale.setScalar(Math.max(0, (1 - k) * 1.6 * (k > .02 ? 1 : 0))); }); }

// ---------------------------------------------------------------- the magic blocks (red, yellow, blue) — same meshes become the missing planks
const MAG = HOLE.map((k) => { const m = new THREE.Mesh(block(1, 1, 1, { r: .2 }), emis(PCOL[k], 1.2)); m.castShadow = true; scene.add(m); const h = spark([1.6, 1.4, 1.2]); return { m, h, c: PCOL[k], k }; });
const HOME = [[BIG[0] + 1.6, BIG[1] + 3.4], [BIG[0] - .4, BIG[1] + 3.9], [BIG[0] + 3.0, BIG[1] + 2.2]];
const CARRY = V3(1.3, 1.0, 1.4), PLANK = V3(PL - .04, .4, 3.2);
function magAt(i, x, y, z, sc, glow, rot = 0) { const g = MAG[i]; g.m.visible = true; g.m.position.set(x, y, z); g.m.scale.copy(sc); g.m.rotation.set(0, rot, 0); g.m.material.emissiveIntensity = glow; g.h.visible = glow > .8; g.h.position.set(x, y + .2, z + .6); g.h.scale.setScalar(1.2 + glow * .9); }
const trails = MAG.map((g) => { const m = new THREE.Mesh(block(1, 1, 1, { r: .05 }), glowing(g.c, 1.8)); scene.add(m); return m; });
// star bursts for snaps
const BURST = [...Array(20)].map((_, i) => { const r = rng(700 + i); return { a: r() * TAU, b: r() * Math.PI - .2, v: 2.5 + r() * 4, s: .35 + r() * .3 }; });
const burstM = new THREE.InstancedMesh(badge('star'), glowing('#fff1a0', 2.2), BURST.length * 3); burstM.frustumCulled = false; scene.add(burstM);
function bursts(list) { const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(); let n = 0; list.forEach(([x, y, z, a, col]) => BURST.forEach((b) => { const on = a > 0 && a < .9, e = easeOut(a / .9); Q.setFromEuler(E.set(0, 0, a * 6 + b.a)); M.compose(V3(x + Math.cos(b.a) * Math.cos(b.b) * b.v * e, y + Math.sin(b.b) * b.v * e * .8, z + Math.sin(b.a) * Math.cos(b.b) * b.v * e), Q, V3(1, 1, 1).multiplyScalar(on ? b.s * (1 - e * .7) : 1e-4)); burstM.setMatrixAt(n++, M); })); for (; n < burstM.count; n++) burstM.setMatrixAt(n, M.makeScale(1e-4, 1e-4, 1e-4)); burstM.instanceMatrix.needsUpdate = true; }

// ---------------------------------------------------------------- the star tower across the gap
const TW = [19, 0];
{ const g = group(scene, TW[0], 0, TW[1]);
  add(g, block(8, 2, 8, { r: .3 }), '#e9defc', 0, 1, 0); add(g, block(6, 16, 6, { r: .4 }), '#b9a7ff', 0, 9, 0);
  for (let y = 4; y < 17; y += 3.2) add(g, block(6.3, .6, 6.3, { r: .2 }), '#ffffff', 0, y, 0);
  add(g, block(7.4, 1.2, 7.4, { r: .3 }), '#ffffff', 0, 17.4, 0); for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) add(g, block(1.4, 1.4, 1.4, { r: .25 }), '#ffd86b', a * 3.1, 18.6, b * 3.1);
  add(g, block(4.4, 5.2, .5, { r: .3 }), '#7a5cd6', -3.05, 3.4, 0, 0, 90, 0); add(g, block(3.4, 4.4, .3, { r: .2 }), glowing('#ffe7a0', 1.7), -3.25, 3.2, 0, 0, 90, 0);
  for (const [y, z] of [[8, 0], [11.2, -1.4], [11.2, 1.4], [14.4, 0]]) add(g, block(.3, 1.4, 1.0, { r: .15 }), glowing('#fff0b0', 1.5), -3.1, y, z);
  const st = add(g, badge('star'), glowing('#ffd84a', 2.4), 0, 22.4, 0); st.scale.setScalar(4.2); g.userData.star = st; }
const towerStarGlow = spark([2.4, 2.0, 1.0]); towerStarGlow.position.set(TW[0] - 1, 22.4, 0); towerStarGlow.scale.setScalar(10);

// ---------------------------------------------------------------- Raka and Lila
const raka = makeKid({ shirt: '#ff8c1a', pants: '#4a4f63', shoes: '#7a5236', sole: '#ffffff', hair: ['short', '#3b2a20'], pack: '#3cb44b', hat: ['cap', '#ffd23f'], badge: ['bolt', '#ffffff'] });
scene.add(raka.root);
add(raka.head, lathe('brim', [[HEAD.r + .02, .38], [HEAD.r + .42, .30], [HEAD.r + .46, .36], [HEAD.r + .06, .48]], 40), '#ffd23f');
add(raka.head, block(.38, .26, .12, { r: .05 }), '#ffffff', 0, .68, .82, -20, 0, 0);
const lila = makeKid({ shirt: '#8fd3ff', hoodie: true, pants: '#6b5bd6', shoes: '#ffffff', sole: '#b98cff', hair: ['short', '#8e4dff'], face: { blush: true, brow: '#5a2fb0' }, string: '#ffffff' });
scene.add(lila.root);
for (const s of [-1, 1]) { const b = group(lila.head, s * .82, -.05, -.2); b.rotation.z = s * 10 * D; for (let i = 0; i < 4; i++) add(b, ball(.24 - i * .02), plastic('#8e4dff', { rough: .62 }), 0, -i * .36, 0).scale.set(1, 1.15, 1); add(b, ball(.12), '#ff7fb6', 0, -1.45, 0); }
for (const s of [-1, 1]) add(lila.head, once('bigrim', () => shaded(new THREE.TorusGeometry(.3, .05, 10, 32), .1)), '#2a2a33', s * .32, .1, .78, 0, s * 16);
add(lila.head, block(.2, .05, .05, { r: .02 }), '#2a2a33', 0, .14, .84);
const hands = {};
function handPos(K, S = 'R') { K.root.updateMatrixWorld(true); return V3(0, -.95, .05).applyMatrix4(K['elbow' + S].matrixWorld); }

// leaves, dust, confetti, ripples
const LV = [...Array(14)].map((_, i) => { const r = rng(800 + i); return { x: (r() - .5) * 3, z: (r() - .5) * 2.4, vy: 2 + r() * 2.5, vx: 1 + r() * 2, sp: (r() - .5) * 10, c: ['#e09a3e', '#c9772d', '#f2c14e'][i % 3] }; });
const lvM = LV.map((l) => add(scene, block(.34, .06, .26, { r: .03 }), l.c, 0, -99, 0));
function leafKick(a, x0, z0) { LV.forEach((l, i) => { const on = a > 0 && a < 1.6, y = .2 + l.vy * a - 3 * a * a; lvM[i].visible = on; lvM[i].position.set(x0 + l.x + l.vx * a, Math.max(.08, y), z0 + l.z); lvM[i].rotation.set(l.sp * a, l.sp * a * .7, l.sp * .4 * a); }); }
const dust = makePuffs(scene, [[-12, .4, -2.0, 0, .8, 12]]);
const CF = [...Array(70)].map((_, i) => { const r = rng(900 + i); return { x: (r() - .5) * 12, z: (r() - .5) * 8, y0: 10 + r() * 10, v: 2 + r() * 2, sp: (r() - .5) * 8, c: ['#ff5f8f', '#ffb43d', '#ffe066', '#6fdc6a', '#4fc3ff', '#9b7bff'][i % 6] }; });
const cfM = new THREE.InstancedMesh(block(.3, .3, .06, { r: .03 }), new THREE.MeshStandardMaterial({ roughness: .5 }), CF.length); cfM.frustumCulled = false; scene.add(cfM); CF.forEach((c, i) => cfM.setColorAt(i, new THREE.Color(c.c)));
function confetti(on, a, cx, cz) { const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(); CF.forEach((c, i) => { const y = c.y0 - c.v * a; Q.setFromEuler(E.set(c.sp * a, c.sp * a * .5, c.sp * a * .3)); M.compose(V3(cx + c.x + .4 * Math.sin(a * 3 + i), y, cz + c.z), Q, V3(1, 1, 1).multiplyScalar(on && y > 0 ? 1 : 1e-4)); cfM.setMatrixAt(i, M); }); cfM.instanceMatrix.needsUpdate = true; }
const RIP = [...Array(10)].map(() => { const m = new THREE.Mesh(once('ring', () => new THREE.RingGeometry(.8, 1, 40)), new THREE.MeshBasicMaterial({ color: new THREE.Color(2, 1.9, 1.5), transparent: true, depthWrite: false, side: THREE.DoubleSide })); m.rotation.x = -Math.PI / 2; scene.add(m); return m; });

// ---------------------------------------------------------------- words (SVG)
const NS = 'http://www.w3.org/2000/svg';
function svgText(txt, size, fill = '#fff', stroke = '#1b1a20') { const el = document.createElementNS(NS, 'text'); el.textContent = txt; el.style.fontSize = size + 'px'; el.style.fill = fill; el.style.stroke = stroke; el.style.strokeWidth = size * .19 + 'px'; svg.append(el); return el; }
const put = (el, x, y, s = 1, on = true, rot = 0) => { el.style.display = on ? '' : 'none'; el.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${rot.toFixed(2)}) scale(${s.toFixed(3)})`); };
const CHUNKS = []; { let cur = null; SPEC.words.forEach((w) => { const brk = !cur || cur.w.length >= 2 || (cur.w[0].w.length + w.w.length) > 15 || /[!?.,]$/.test(cur.w[cur.w.length - 1].w) || w.s - cur.e > .25; if (brk) { cur = { w: [], s: w.s, e: w.e }; CHUNKS.push(cur); } cur.w.push(w); cur.e = w.e; });
  CHUNKS.forEach((c, i) => { c.t1 = i < CHUNKS.length - 1 ? Math.min(CHUNKS[i + 1].s - .04, c.e + .6) : c.e + .8; const tx = c.w.map((x) => x.w).join(' ').toUpperCase(); c.el = svgText(tx, Math.min(92, Math.floor(1500 / Math.max(1, tx.length)))); }); }
function subs(t) { for (const c of CHUNKS) { const a = t - c.s, on = a >= -.03 && t < c.t1; const s = a < .08 ? lerp(1.25, .96, clamp(a / .08)) : 1 + .04 * wobble(a - .08, 26, 8); put(c.el, 540, 1600, s, on); } }
const qm = svgText('?', 140, '#8fe0ff'), bang = svgText('!', 150, '#ffe066'), dug = svgText('DUG!', 130, '#ffb43d');
const cover = { lines: SPEC.cover.title.map((l, i) => svgText(l, i === 0 ? 96 : 92, i === 0 ? '#ffe066' : '#fff')), ring: document.createElementNS(NS, 'ellipse') };
cover.ring.setAttribute('fill', 'none'); cover.ring.setAttribute('stroke', '#ff2a2a'); cover.ring.setAttribute('stroke-width', '16'); svg.append(cover.ring);
const lines = [...Array(8)].map(() => { const l = document.createElementNS(NS, 'line'); l.setAttribute('stroke', '#ffffff'); l.setAttribute('stroke-width', '12'); l.setAttribute('stroke-linecap', 'round'); svg.append(l); return l; });
const dim = document.createElementNS(NS, 'rect'); dim.setAttribute('width', 1080); dim.setAttribute('height', 1920); dim.setAttribute('fill', '#1a1040'); svg.prepend(dim);
const COL6 = ['#ff5f8f', '#ffb43d', '#ffe066', '#6fdc6a', '#4fc3ff', '#9b7bff'];
const END = [['KERJA SAMA', 760], ['= HEBAT!', 900]].flatMap(([w, y], li) => w.split('').map((ch, i) => ({ el: svgText(ch, 120, COL6[(i + li * 3) % 6]), x: 540 + (i - (w.length - 1) / 2) * 92, y, i: i + li * 10 })));

// ---------------------------------------------------------------- poses
const walk = (t, s, face = 'smile') => { const p = POSES.run(t * 9 + s); return { ...p, legL: p.legL.map((v, i) => i === 0 ? v * .7 : v * .7), legR: p.legR.map((v) => v * .7), armL: [p.armL[0] * .6, 10, 40], armR: [p.armR[0] * .6, 10, 40], lean: 6, face, head: [0, 0, 0] }; };
const STRAIN = (u) => ({ legL: [40, 12, 70], legR: [40, 12, 70], armL: [60 + 10 * Math.sin(u * 30), 14, 20], armR: [60 - 10 * Math.sin(u * 30), 14, 20], lean: 20, face: 'wince', head: [-10, 0, 3 * Math.sin(u * 40)], sq: .97 });

// ---------------------------------------------------------------- shots
let CAM = null;
function hideAll() {
  for (const o of [raka.root, lila.root, ...MAG.map((g) => g.m), ...MAG.map((g) => g.h), ...trails, ...frags, ...fragSparks, ...lvM, ...RIP]) o.visible = false;
  HOLE.forEach((k) => planks[k].visible = false); planks.forEach((p, i) => { p.material.emissiveIntensity = .25; p.scale.set(PL - .04, .4, 3.2); }); rails.forEach((r, i) => r.forEach((p) => p.visible = !HOLE.includes(i)));
  for (const e of [qm, bang, dug, ...cover.lines, ...END.map((x) => x.el)]) put(e, 0, 0, 1, false); cover.ring.style.display = 'none'; lines.forEach((l) => l.style.display = 'none');
  dim.setAttribute('opacity', 0); bursts([]); confetti(false, 0, 0, 0); dust(-9); camera.fov = 56;
}
const fixed = () => { HOLE.forEach((k) => planks[k].visible = true); rails.forEach((r) => r.forEach((p) => p.visible = true)); };
const SHOT = {
  cover(u) { CAM = [-4.5, 9.5, 7.5, 0, -.6, 0]; camera.fov = 50; const ys = [300, 410, 510]; cover.lines.forEach((e, i) => put(e, 540, ys[i], 1, true));
    const [sx, sy] = onScreen(camera, 0, -.2, 0); cover.ring.style.display = ''; Object.entries({ cx: sx, cy: sy, rx: 230, ry: 150 }).forEach(([k, v]) => cover.ring.setAttribute(k, v)); },
  '1A'(u, d) { const k = smooth(0, 1, u / d); CAM = [lerp(-14, -9, k), lerp(38, 6.5, k), lerp(30, 12, k), lerp(-6, -.5, k), lerp(18, -.5, k), lerp(-10, 0, k)]; camera.fov = 60; },
  '1B'(u, d) { raka.root.visible = lila.root.visible = true; const stop = d * .7, k = clamp(u / stop), x = lerp(-16, -5.9, easeOut(k * 1.02)) ;
    const moving = u < stop, after = u - stop;
    const pr = moving ? walk(u, 0, 'grin') : mix({ ...POSES.land(), face: 'shock', lean: -14 }, { ...POSES.stand(u), face: 'shock', armL: [30, 30, 40], armR: [30, 30, 40] }, smooth(.15, .4, after));
    const pl = moving ? walk(u, 2, 'happy') : mix({ ...POSES.land(), face: 'shock', lean: -14 }, { ...POSES.stand(u, 1), face: 'shock', armL: [60, 20, 60], armR: [60, 20, 60] }, smooth(.15, .4, after));
    pose(raka, { ...pr, x, z: -1.1, yaw: 90 }); pose(lila, { ...pl, x: x - .5, z: 1.3, yaw: 90 });
    raka.trunk.children.forEach(() => {}); leafKick(after, x + 1.2, 0);
    if (!moving) { const w = wobble(after, 16, 4); raka.trunk.rotation.x += w * .25; }
    CAM = [x + 1.6, 4.4, 19, x + 2.2, 3.0, 0]; camera.fov = 50; },
  '1C'(u, d) { fallFrags(u); const k = smooth(.05, .55, u); CAM = [-1.5, 6.5, 12, lerp(-1.2, .1, k), lerp(.3, -9, k), lerp(0, .2, k)]; camera.fov = 52; },
  '1D'(u, d) { raka.root.visible = lila.root.visible = true; const sc = Math.sin(u * 14);
    pose(raka, { ...POSES.stand(u), x: -5.9, z: -1.1, yaw: 115, armR: [160, -8, 120 + 12 * sc], armL: [6, 8, 10], head: [4, 0, 8], face: 'awkward' });
    pose(lila, { ...POSES.point(u), x: -6.4, z: 1.3, yaw: 70, face: 'grin' });
    const f = smooth(d * .45, d * .65, u); CAM = [lerp(.8, .2, f), 5.0, lerp(-.6, 2.6, f), lerp(-5.9, -5.4, f), lerp(4.8, 4.2, f), lerp(-1.1, 1.4, f)]; camera.fov = 52;
    const [rx, ry] = onScreen(camera, -5.9, 6.9, -1.1), [lx, ly] = onScreen(camera, -6.4, 6.9, 1.3); const pa = back(clamp(u / .25)), pb = back(clamp((u - .3) / .25));
    put(qm, rx, ry, pa, true, 8 * Math.sin(u * 4)); put(bang, lx, ly, pb, u > .3, -6 * Math.sin(u * 5)); },
  '2A'(u, d) { const k = smooth(0, 1, u / d); MAG.forEach((g, i) => { const p = .9 + .6 * Math.max(0, Math.sin(u * 4 + i * 2.1)); magAt(i, HOME[i][0], .5, HOME[i][1], CARRY, 1.2 * p, i * .3); });
    CAM = [lerp(-8.5, -10.6, k), lerp(.9, 1.6, k), lerp(9, 2.6, k), lerp(-10.5, -11.4, k), lerp(.4, .7, k), lerp(-3, -4.6, k)]; camera.fov = 50; },
  '2B'(u, d) { raka.root.visible = true; const B = [-12, -2.2], lift = u < .25 ? 0 : u < .85 ? .55 * smooth(.25, .6, u) + .06 * Math.sin(u * 40) : Math.max(0, .55 - 9 * (u - .85) ** 2 * 6);
    MAG.forEach((g, i) => { if (i) magAt(i, HOME[i][0], .5, HOME[i][1], CARRY, 1.0, i * .3); }); magAt(0, B[0], .5 + lift, B[1], CARRY, 1.1);
    pose(raka, { ...STRAIN(u), x: B[0], z: B[1] - 1.5, yaw: 0, face: u > .95 ? 'shock' : 'wince' });
    const hit = u - (.85 + Math.sqrt(.55 / 54)); dust(hit); const sh = .12 * wobble(hit, 30, 6);
    CAM = [B[0] + .6, .7 + sh, B[1] + 5.4, B[0] + .2, 3.4 + sh, B[1] - 1.5]; camera.fov = 60;
    const [dx, dy] = onScreen(camera, B[0] + 1.6, 1.6, B[1]); put(dug, dx, dy, back(clamp(hit / .2)), hit > 0, -8); },
  '2C'(u, d) { raka.root.visible = lila.root.visible = true; const B = [-12, -2.2]; MAG.forEach((g, i) => { if (i) magAt(i, HOME[i][0], .5, HOME[i][1], CARRY, 1.0, i * .3); }); magAt(0, B[0], .5, B[1], CARRY, 1.1);
    const arrive = d * .55, k = clamp(u / arrive), lx = lerp(-20, B[0] + 1.35, easeOut(k));
    pose(raka, { ...STRAIN(u * .3), x: B[0] - 1.45, z: B[1], yaw: 90, face: u > arrive ? 'grin' : 'wince' });
    pose(lila, u < arrive ? { ...POSES.run(u * 15), x: lx, z: B[1] + .2, yaw: 90, face: 'go' } : { ...STRAIN(u), x: B[0] + 1.45, z: B[1], yaw: -90, face: 'go' });
    const pan = smooth(0, arrive, u); CAM = [-13.2, 3.8, 12.5, lerp(-19, B[0], pan), 2.4, B[1]]; camera.fov = 52;
    if (u > arrive) { const [cx, cy] = onScreen(camera, B[0], 2.2, B[1]), a = u - arrive; lines.forEach((l, i) => { const ang = i / 8 * TAU + .3, r0 = 300 + 20 * Math.sin(a * 20 + i), r1 = r0 + 110; l.style.display = ''; l.setAttribute('x1', cx + Math.cos(ang) * r0); l.setAttribute('y1', cy + Math.sin(ang) * r0 * 1.2); l.setAttribute('x2', cx + Math.cos(ang) * r1); l.setAttribute('y2', cy + Math.sin(ang) * r1 * 1.2); l.setAttribute('opacity', clamp(a * 5)); }); } },
  '3A'(u, d) { raka.root.visible = lila.root.visible = true; const x = lerp(-12, -6.6, smooth(0, d, u)), st = u * 9;
    const carry = (s) => { const p = POSES.run(st + s); return { ...p, legL: p.legL.map((v) => v * .6), legR: p.legR.map((v) => v * .6), armL: [80, -14, 20], armR: [80, -14, 20], lean: 4, twist: 0, roll: 0, face: 'happy', head: [0, -25, 0] }; };
    pose(raka, { ...carry(0), x, z: -1.25, yaw: 90 }); pose(lila, { ...carry(0), x, z: 1.25, yaw: 90, head: [0, 25, 0] });
    magAt(0, x + 1.3, 2.7 + .08 * Math.sin(st * 2), 0, CARRY, 1.3);
    [1, 2].forEach((i) => magAt(i, x - 1.4 * i, 3.6 + .3 * Math.sin(u * 3 + i), (i === 1 ? -1 : 1) * .9, CARRY, 1.3, u + i));
    MAG.forEach((g, i) => { const tr = trails[i]; tr.visible = true; tr.position.set(g.m.position.x - 1.9, g.m.position.y, g.m.position.z); tr.scale.set(2.6, .06, .06); });
    CAM = [x + 1.2, 4.2, 19.5, x + .6, 2.9, 0]; camera.fov = 50; },
  '3B'(u, d) { raka.root.visible = lila.root.visible = true; const T = [.08, .36, .64].map((f) => f * d), fly = .32; let punch = 0;
    pose(raka, { ...POSES.cheer(u), x: -6.4, z: -1.6, yaw: 95 }); pose(lila, { ...POSES.cheer(u, 1.2), x: -6.6, z: 1.6, yaw: 85 });
    const B = [];
    HOLE.forEach((k, i) => { const a = u - T[i], px = planks[k].position.x;
      if (a < 0) magAt(i, -5.2 + i * .1, 2.6 + i * 1.1, (i - 1) * 1.2, CARRY, 1.2, u);
      else if (a < fly) { const e = easeOut(a / fly); magAt(i, lerp(-5.2, px, e), lerp(2.6 + i * 1.1, -.2, e) + 1.6 * Math.sin(Math.PI * e), lerp((i - 1) * 1.2, 0, e), CARRY.clone().lerp(PLANK, e * e), 1.4, (1 - e) * 2); }
      else { MAG[i].m.visible = false; planks[k].visible = true; planks[k].material.emissiveIntensity = .25 + 1.6 * Math.exp(-4 * (a - fly)); planks[k].scale.set(PLANK.x, PLANK.y * (1 + .35 * wobble(a - fly, 24, 6)), PLANK.z); rails[k].forEach((p) => p.visible = true); B.push([px, .3, 0, a - fly]); punch = Math.max(punch, Math.exp(-5 * (a - fly)) * (a - fly < 1 ? 1 : 0)); } });
    bursts(B); CAM = [-1.2, 4.8, 9.6, -.2, .1, 0]; camera.fov = 50 - 14 * punch; },
  '3C'(u, d) { fixed(); const k = smooth(0, 1, u / d), el = lerp(-38, 32, k) * D, az = lerp(70, 115, k) * D, R = 12;
    planks.forEach((p, i) => { p.material.emissiveIntensity = .3 + 1.7 * Math.exp(-(((u * 6 - i * .7) % 6 - 1) ** 2) * 1.6); });
    CAM = [R * Math.cos(el) * Math.cos(az), R * Math.sin(el), R * Math.cos(el) * Math.sin(az), 0, 0, 0]; camera.fov = 56; },
  '4A'(u, d) { fixed(); raka.root.visible = lila.root.visible = true; const x = lerp(-5.6, 3.4, smooth(0, d, u) * .9 + u / d * .1);
    pose(raka, { ...POSES.run(u * 13), x, z: -.75, yaw: 90, face: 'happy' }); pose(lila, { ...POSES.run(u * 13 + 2), x: x - .7, z: .8, yaw: 90, face: 'happy' });
    planks.forEach((p, i) => { p.material.emissiveIntensity = .4 + 1.2 * Math.exp(-((p.position.x - x) ** 2) * .8); });
    RIP.forEach((r, i) => { const t0 = Math.floor(u / .22) * .22 - i * .22, a = u - t0; if (t0 < 0) { r.visible = false; return; } const px = lerp(-5.6, 3.4, smooth(0, d, t0) * .9 + t0 / d * .1) - (i % 2) * .7; r.visible = px > -4 && px < 4; r.position.set(px, .03, i % 2 ? .8 : -.75); r.scale.setScalar(.4 + a * 2.6); r.material.opacity = Math.max(0, .9 - a * .5); });
    CAM = [x - 8.5, 8.2, .2, x + 9, 3.6, 0]; camera.fov = 56; },
  '4B'(u, d) { fixed(); raka.root.visible = lila.root.visible = true; const hf = smooth(.15, .45, u), j = Math.max(0, Math.sin(clamp((u - .5) / .55) * Math.PI)) * 1.6 + Math.max(0, Math.sin(clamp((u - 1.15) / .5) * Math.PI)) * 1.1;
    const up = u > .45;
    pose(raka, { ...(up ? POSES.cheer(u) : POSES.stand(u)), x: 6.2, z: -1.2, yaw: 25, y: j, air: j > .05, armR: up ? POSES.cheer(u).armR : [lerp(10, 165, hf), lerp(5, -10, hf), 8], face: 'happy' });
    pose(lila, { ...(up ? POSES.cheer(u, 1) : POSES.stand(u, 1)), x: 6.2, z: 1.2, yaw: -25, y: j * .95, air: j > .05, armL: up ? POSES.cheer(u, 1).armL : [lerp(10, 165, hf), lerp(5, -10, hf), 8], face: 'happy' });
    confetti(true, u, 6.2, 0); CAM = [15.6, 2.2 + j * .35, 1.4, 6.2, 4.4 + j * .5, 0]; camera.fov = 54; },
  '4C'(u, d) { fixed(); raka.root.visible = lila.root.visible = true; pose(raka, { ...POSES.cheer(u), x: 6.2, z: -1.2, yaw: -60 }); pose(lila, { ...POSES.cheer(u, 1), x: 6.2, z: 1.2, yaw: -100 });
    const k = smooth(0, 1, u / Math.min(d, 3.4)); CAM = [lerp(-2, -14, k), lerp(6, 34, k), lerp(14, 52, k), lerp(4, 6, k), lerp(3, 12, k), 0]; camera.fov = 58;
    dim.setAttribute('opacity', (.25 * smooth(.6, d, u)).toFixed(3));
    END.forEach((e) => { const a = u - .5 - e.i * .04; put(e.el, e.x, e.y - 14 * Math.sin(u * 5 + e.i) * clamp(a), back(clamp(a / .35)), a > 0, (e.i % 2 ? 6 : -6)); }); },
};

function renderAt(t) {
  hideAll(); fireflies(t); fogs.forEach((f, i) => { f.position.z = 6 * Math.sin(t * .2 + i * 2); });
  const sh = SPEC.shots.find((s) => t >= s.t0 && t < s.t1) || SPEC.shots[SPEC.shots.length - 1];
  const u = t - sh.t0, d = sh.t1 - sh.t0;
  const dusk = clamp(t / SPEC.total) * .7 + (sh.id === '4C' ? .3 * smooth(0, 2.5, u) : 0);
  scene.background = dusk < .5 ? SKY_A.clone().lerp(SKY_B, dusk * 2) : SKY_B.clone().lerp(SKY_C, (dusk - .5) * 2);
  stage.sun.intensity = 1.8 - .5 * dusk; stage.hemi.intensity = 1.35 - .25 * dusk; twinkle(t, .6 + dusk); skyStars(t, smooth(.45, 1, dusk));
  towerStarGlow.scale.setScalar(9 + 2 * Math.sin(t * 3));
  for (let pass = 0; pass < 2; pass++) { SHOT[sh.id](u, d); camera.position.set(CAM[0], CAM[1], CAM[2]); camera.lookAt(CAM[3], CAM[4], CAM[5]); camera.updateProjectionMatrix(); camera.updateMatrixWorld(); }
  stage.render();
  subs(sh.id === 'cover' ? -9 : t);
}
window.__renderAt = renderAt;
window.addEventListener('hf-seek', (e) => renderAt(e.detail.time));
renderAt(window.__hfThreeTime || 0);
