// ##################################################################################################
// #  SCENE   "Misteri Es Krim Pelangi yang Hilang" — 14 shot, waktu shot & kata dari SPEC            #
// ##################################################################################################
const stage = makeStage({ sky: '#a8dcff', sun: 1.95, hemi: 1.35, ground: '#9fd38a', shadow: [-34, 34, 34, -34], glow: .5, sunFrom: [-10, 24, 16] });
const { scene, camera } = stage;
stage.sun.shadow.mapSize.set(2048, 2048);
const SKY0 = new THREE.Color('#a8dcff'), SKY1 = new THREE.Color('#ffb27a'), SUN0 = new THREE.Color('#fff2dc'), SUN1 = new THREE.Color('#ffb067');
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);

// ---------------------------------------------------------------- the park
add(scene, block(220, 1, 220, { r: .02, shade: 0 }), '#7fd05c', 0, -.5, 0).castShadow = false;
{ // grass tufts / flower dots for texture
  const r = rng(4); for (let i = 0; i < 140; i++) { const x = (r() - .5) * 80, z = (r() - .5) * 80; if (Math.abs(x) < 3 && z > 2) continue; add(scene, block(.5, .18, .5, { r: .08 }), ['#6cc24f', '#92dc6b', '#ffffff', '#ff9ec7', '#ffe066'][Math.floor(r() * 5)], x, .05, z).castShadow = false; }
}
add(scene, block(16, .16, 13, { r: .4, shade: 0 }), '#f1e4c8', 0, .02, 1).castShadow = false;                     // plaza
for (let z = 7; z < 60; z += 1.6) for (const x of [-1.1, 1.1]) add(scene, block(2.05, .14, 1.45, { r: .25, shade: .1 }), (Math.floor(z) + (x > 0 ? 1 : 0)) % 2 ? '#e6d6b6' : '#d9c7a3', x + (z % 3.2 > 1.6 ? .2 : -.2), .04, z).castShadow = false;
function boxTree(x, z, s = 1, c = '#5cbf45', c2 = '#4aa83a') {
  const g = group(scene, x, 0, z); g.scale.setScalar(s);
  add(g, block(1, 3.6, 1, { r: .15 }), '#8a5a35', 0, 1.8, 0);
  add(g, block(4.4, 3.2, 4.4, { r: .45 }), c, 0, 4.9, 0); add(g, block(3.2, 2.2, 3.2, { r: .4 }), c2, .2, 7.2, -.1); add(g, block(2.4, 1.6, 2.4, { r: .35 }), c, -.6, 4.6, 1.6);
  return g;
}
function boxBush(parent, x, z, s = 1, c = '#4fb043') { const g = group(parent, x, 0, z); g.scale.setScalar(s); for (const [a, b, w] of [[-.8, .7, 1.5], [.7, .75, 1.6], [0, 1.4, 1.5], [0, .6, 1.4]]) add(g, block(w, w * .9, w, { r: .3 }), c, a, b, (a * 7 % 3) * .1); return g; }
for (const [x, z, s, c] of [[-16, -4, 1.1], [17, 5, 1.2], [-5, -19, 1.3], [7, -22, 1.2], [-19, 13, 1.1], [19, 17, 1.0], [-2, -28, 1.4], [-26, -12, 1.3], [24, -10, 1.3], [-8, 26, 1], [9, 30, 1.1], [-14, 34, 1.2], [15, 40, 1.3], [-30, 30, 1.4], [28, 34, 1.3], [-22, 48, 1.4], [22, 56, 1.5]]) boxTree(x, z, s, c);
for (const [x, z] of [[-6, 9], [6, 11], [-5, 18], [5, 22], [-6, 30], [6, 36], [13, -8], [-13, 2]]) boxBush(scene, x, z, .9, '#55b84a');
const bigTree = boxTree(-9, 4.2, 1.9, '#4fbb4a', '#3fa33d');

// fountain
const FT = [-12, -11];
{ const g = group(scene, ...[FT[0], 0, FT[1]]);
  add(g, tube(3.6, 1.1, { seg: 32 }), '#e4ddd0', 0, .55, 0); add(g, tube(3.1, .2, { seg: 32 }), glowing('#5ec8ff', 1.05), 0, 1.02, 0).castShadow = false;
  add(g, tube(.55, 2.8, { seg: 16 }), '#e4ddd0', 0, 2, 0); add(g, tube(1.5, .4, { seg: 24, top: 1.7 }), '#e4ddd0', 0, 3.4, 0); add(g, tube(1.3, .12, { seg: 24 }), glowing('#5ec8ff', 1.1), 0, 3.62, 0).castShadow = false; }
const FD = []; { const r = rng(12); for (let i = 0; i < 46; i++) FD.push({ a: r() * TAU, v: 1.4 + r() * 1.6, up: 5 + r() * 3, T: .9 + r() * .4, o: r() * 2 }); }
const fdm = new THREE.InstancedMesh(block(.28, .28, .28, { r: .06 }), plastic('#7fd6ff', { rough: .2 }), FD.length); fdm.frustumCulled = false; scene.add(fdm);
function fountain(t) { const M = new THREE.Matrix4(); FD.forEach((d, i) => { const a = ((t + d.o) % d.T) / d.T * d.T; const x = FT[0] + Math.cos(d.a) * d.v * a, z = FT[1] + Math.sin(d.a) * d.v * a, y = 3.8 + d.up * a - 9.8 * a * a; M.makeRotationY(d.a + t).setPosition(x, Math.max(y, 1.1), z); fdm.setMatrixAt(i, M); }); fdm.instanceMatrix.needsUpdate = true; }

// swings
const SW = [13, -13], swings = [];
{ const g = group(scene, SW[0], 0, SW[1]);
  for (const s of [-1, 1]) { add(g, tube(.16, 7.4), '#ff6b5a', s * 4.2, 3.4, 1.1, -17, 0, 0); add(g, tube(.16, 7.4), '#ff6b5a', s * 4.2, 3.4, -1.1, 17, 0, 0); }
  add(g, tube(.18, 8.8), '#ffc23d', 0, 6.9, 0, 0, 0, 90);
  for (const x of [-1.8, 1.8]) { const p = group(g, x, 6.9, 0); swings.push(p); for (const s of [-1, 1]) add(p, tube(.04, 4.6), '#9aa3b2', s * .7, -2.3, 0); add(p, block(1.8, .2, .8, { r: .06 }), x < 0 ? '#2f7be0' : '#22c08b', 0, -4.6, 0); } }

// birds
const birds = [0, 1, 2].map((i) => { const g = group(scene); add(g, block(.9, .6, .6, { r: .2 }), ['#ff7a5a', '#ffd23f', '#5ab7ff'][i]); add(g, block(.3, .2, .3, { r: .08 }), '#ffa53d', .55, .05, 0); const w = [-1, 1].map((s) => { const p = group(g, 0, .15, s * .25); add(p, block(.6, .08, .8, { r: .04 }), ['#ff7a5a', '#ffd23f', '#5ab7ff'][i], 0, 0, s * .4); return p; }); return { g, w }; });

// ---------------------------------------------------------------- ice cream cart (front +z)
const cart = group(scene, 0, 0, 0);
{ add(cart, block(5.2, 2.5, 2.8, { r: .25 }), '#ff8fbf', 0, 2.25, 0); add(cart, block(5.3, .5, 2.9, { r: .2 }), '#ffffff', 0, 1.1, 0);
  add(cart, block(5.6, .3, 3.1, { r: .12 }), '#ffffff', 0, 3.6, 0);
  add(cart, block(4.4, .35, 2.1, { r: .1 }), '#cfeaf7', 0, 3.85, 0); // the empty tray
  for (const s of [-1, 1]) { add(cart, tube(.85, .35, { seg: 20 }), '#4a4d57', s * 2.1, .85, 1.5, 90, 0, 0); add(cart, tube(.38, .38, { seg: 16 }), '#ffd23f', s * 2.1, .85, 1.62, 90, 0, 0); }
  add(cart, tube(.09, 4.4), '#ffffff', 0, 5.8, 0);
  const um = paint(512, 64, (g) => { for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? '#ffffff' : '#ff5fa2'; g.fillRect(i * 64, 0, 64, 64); } });
  const cone = new THREE.Mesh(new THREE.ConeGeometry(4, 1.6, 8, 1, true), new THREE.MeshStandardMaterial({ map: um, side: THREE.DoubleSide, roughness: .6 })); cone.position.y = 8.3; cone.castShadow = true; cart.add(cone);
  add(cart, ball(.25), '#ff5fa2', 0, 9.2, 0);
  // tiny painted ice creams on the side panel (decor)
  for (const s of [-1.5, 0, 1.5]) { add(cart, tube(.28, .8, { top: .02, seg: 8 }), '#e7a95a', s, 2.0, 1.45, 180, 0, 0).scale.set(1, 1, .3); add(cart, ball(.34), ['#ff9ed2', '#8fe0ff', '#ffe27a'][Math.round(s / 1.5) + 1], s, 2.6, 1.42).scale.set(1, .9, .35); }
}
const signMap = paint(512, 150, (g) => { g.fillStyle = '#fff1a8'; g.fillRect(0, 0, 512, 150); g.strokeStyle = '#ff5fa2'; g.lineWidth = 14; g.strokeRect(7, 7, 498, 136); chalk(g, 'ES KRIM', 256, 38, 74, '#e2367a', 5); });
const sign = group(cart, 0, 7.1, 1.55);
{ add(sign, block(3.6, 1.15, .16, { r: .06 }), '#ffffff', 0, -.6, 0); const m = new THREE.Mesh(new THREE.PlaneGeometry(3.4, 1.0), new THREE.MeshStandardMaterial({ map: signMap, roughness: .7 })); m.position.set(0, -.6, .09); sign.add(m); for (const s of [-1, 1]) add(sign, tube(.03, .5), '#9aa3b2', s * 1.4, -.1, 0); }

// ---------------------------------------------------------------- the trail, the bush and the hiding place
const TRAIL = [[2.6, 1.9], [3.6, 1.4], [4.5, .8], [5.3, .5], [6.1, -.2], [6.9, -.5], [7.6, -1.1], [8.3, -1.6]];
const drops = TRAIL.map(([x, z], i) => { const g = group(scene, x, 0, z); const c = ['#ff8fc8', '#7fd3ff', '#ffe066'][i % 3]; add(g, block(.5, .08, .4, { r: .03 }), c, .1, .04, .05).castShadow = false; add(g, block(.32, .3, .32, { r: .1 }), plastic(c, { rough: .18 }), 0, .17, 0, 0, i * 23, 0); return g; });
const sparkTex = paint(128, 128, (g) => { const s = g.createRadialGradient(64, 64, 0, 64, 64, 64); s.addColorStop(0, 'rgba(255,255,255,1)'); s.addColorStop(.25, 'rgba(255,250,220,.6)'); s.addColorStop(1, 'rgba(255,240,200,0)'); g.fillStyle = s; g.fillRect(0, 0, 128, 128); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(64, 0); g.lineTo(70, 58); g.lineTo(128, 64); g.lineTo(70, 70); g.lineTo(64, 128); g.lineTo(58, 70); g.lineTo(0, 64); g.lineTo(58, 58); g.fill(); });
const sparkles = TRAIL.map(() => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: sparkTex, color: new THREE.Color(2.2, 2.1, 1.8), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); scene.add(s); return s; });

const BUSH = [10, -2];                       // the hiding bush, spans z, faces -x
const bushA = group(scene, BUSH[0], 0, BUSH[1]), bushB = group(scene, BUSH[0], 0, BUSH[1]);
{ const r = rng(3); for (const [g, s] of [[bushA, -1], [bushB, 1]]) for (let i = 0; i < 9; i++) { const w = 1.2 + r() * .9; add(g, block(w, w * .9, w, { r: .3 }), ['#3fa83a', '#4fbb44', '#5cc94f'][i % 3], (r() - .5) * 1.6, .55 + (i % 3) * .85 + r() * .2, s * (.45 + (i % 4) * .55)); } }
const gap = add(scene, block(.3, 1.5, 1.7, { r: .1 }), '#1d3a1c', BUSH[0] - 1.5, 1.95, BUSH[1]);
const eyes = group(scene, BUSH[0] - 1.75, 2.0, BUSH[1]); eyes.rotation.y = -90 * D;
for (const s of [-1, 1]) { const e = group(eyes, s * .38, 0, 0); add(e, ball(.3), plastic('#ffffff', { rough: .3 }), 0, 0, 0).scale.set(1, 1.25, .5); add(e, ball(.14), INK, 0, -.04, .13).scale.set(1, 1.2, .5); add(e, ball(.05), glowing('#ffffff', 1.4), .05, .06, .2); e.userData.s = s; }
const LEAF = [...Array(26)].map((_, i) => { const r = rng(40 + i); return { a: r() * TAU, v: 3 + r() * 5, up: 4 + r() * 5, s: .25 + r() * .3, side: i % 2 ? 1 : -1, sp: (r() - .5) * 12 }; });
const leafM = new THREE.InstancedMesh(block(1, 1, 1, { r: .2 }), plastic('#5cc94f'), LEAF.length); leafM.frustumCulled = false; leafM.castShadow = true; scene.add(leafM);
function leaves(a) { const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(); LEAF.forEach((l, i) => { const on = a > 0 && a < 2.2; const x = BUSH[0] - .5 - Math.abs(Math.cos(l.a)) * l.v * .4 * a, z = BUSH[1] + l.side * l.v * a, y = 2 + l.up * a - 9 * a * a; Q.setFromEuler(E.set(l.sp * a, l.sp * a * .7, 0)); M.compose(V3(x, Math.max(.2, y), z), Q, V3(1, 1, 1).multiplyScalar(on ? l.s : 1e-4)); leafM.setMatrixAt(i, M); }); leafM.instanceMatrix.needsUpdate = true; }

// ---------------------------------------------------------------- props: cones, bowl, magnifier, bench
function makeCone(s = 1, glow = false) {
  const g = group(scene); g.scale.setScalar(s);
  const wm = paint(128, 128, (c) => { c.fillStyle = '#e8a756'; c.fillRect(0, 0, 128, 128); c.strokeStyle = '#c9803a'; c.lineWidth = 6; for (let i = -128; i < 256; i += 26) { c.beginPath(); c.moveTo(i, 0); c.lineTo(i + 128, 128); c.stroke(); c.beginPath(); c.moveTo(i + 128, 0); c.lineTo(i, 128); c.stroke(); } });
  const cn = new THREE.Mesh(new THREE.ConeGeometry(.42, 1.3, 10), new THREE.MeshStandardMaterial({ map: wm, roughness: .7 })); cn.rotation.x = Math.PI; cn.position.y = .65; cn.castShadow = true; g.add(cn);
  [['#ff8fc8', 1.45], ['#7fd3ff', 1.95], ['#ffe066', 2.42]].forEach(([c, y], i) => add(g, block(.92 - i * .1, .6, .92 - i * .1, { r: .28 }), plastic(c, { rough: .3 }), 0, y, 0, 0, i * 20, 0));
  add(g, ball(.15), '#ff3b52', 0, 2.85, 0);
  if (glow) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: sparkTex, color: new THREE.Color(1.5, 1.1, .35), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); sp.position.y = 1.8; sp.scale.setScalar(4.5); g.add(sp); g.userData.glow = sp; }
  return g;
}
const bowl = group(scene, 12.5, 0, -.1);
add(bowl, lathe('bowl', [[0, 0], [.6, 0], [.95, .15], [1.15, .7], [1.05, .72], [.85, .25], [0, .2]], 28), '#ffffff');
for (const [x, z, c] of [[-.3, .1, '#ff8fc8'], [.25, -.2, '#7fd3ff'], [.1, .35, '#ffe066']]) add(bowl, block(.35, .2, .35, { r: .1 }), plastic(c, { rough: .2 }), x, .3, z);
const goldCone = makeCone(1.0, true);
const heldCones = [0, 1, 2, 3].map(() => makeCone(.55));

const mag = group(null);
add(mag, tube(.11, 1.5), '#8a4f2a', 0, -.75, 0); add(mag, once('magrim', () => shaded(new THREE.TorusGeometry(.62, .1, 10, 36), .1)), '#ffc93d', 0, .62, 0);
const lens = new THREE.Mesh(new THREE.CircleGeometry(.6, 32), new THREE.MeshStandardMaterial({ color: '#cfefff', transparent: true, opacity: .45, roughness: .05, metalness: .3, side: THREE.DoubleSide })); lens.position.y = .62; mag.add(lens);
const glint = new THREE.Sprite(new THREE.SpriteMaterial({ map: sparkTex, color: new THREE.Color(2.6, 2.6, 2.4), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); glint.position.set(-.25, .85, .05); mag.add(glint);

const BENCH = [-9, 9];
const bench = group(scene, BENCH[0], 0, BENCH[1]);
{ add(bench, block(8, .32, 1.9, { r: .1 }), '#d98a4e', 0, 1.36, 0); add(bench, block(8, 1.1, .26, { r: .08 }), '#d98a4e', 0, 2.5, -.95, -10); for (const s of [-1, 1]) { add(bench, block(.3, 1.3, 1.7, { r: .06 }), '#5b5f6b', s * 3.5, .65, 0); add(bench, block(.3, 1.6, .3, { r: .06 }), '#5b5f6b', s * 3.5, 2.1, -.85); } }

// ---------------------------------------------------------------- people
const bobi = makeKid({ shirt: '#2f6bff', pants: '#3a3f55', shoes: '#ffffff', sole: '#ff4b3e', hair: ['short', '#5a3520'], hat: ['cap', '#ff3b30'], sleeveBand: '#ffffff', badge: ['star', '#ffd23f'] });
scene.add(bobi.root);
const prop = group(bobi.head, 0, .92, 0); add(prop, tube(.05, .32), '#9aa3b2', 0, .14, 0); const blades = group(prop, 0, .3, 0); add(blades, ball(.12), '#ffd23f'); add(blades, block(1.6, .05, .32, { r: .03 }), '#ffd23f', .78, 0, 0, 10, 0, 0); add(blades, block(1.6, .05, .32, { r: .03 }), '#2fa8ff', -.78, 0, 0, -10, 0, 0);
const cici = makeKid({ shirt: '#ff7fb6', hoodie: true, pants: '#7a5cff', shoes: '#ffffff', sole: '#ff7fb6', hair: ['short', '#ffd23f'], pack: '#ffd23f', face: { blush: true, brow: '#c98a1a' }, string: '#ffffff' });
scene.add(cici.root);
for (const s of [-1, 1]) { const p = group(cici.head, s * .95, .15, -.15); p.rotation.z = s * 28 * D; add(p, ball(.16), '#ff4f8b', 0, 0, 0); add(p, block(.46, 1.15, .46, { r: .21, prof: [[0, -.1], [.6, .1], [1, 0]] }), plastic('#ffd23f', { rough: .62 }), 0, -.62, 0); }
const noob = makeKid({ shirt: '#ff9f1c', pants: '#2a9d8f', shoes: '#ffffff', hair: ['spiky', '#3b2a20'], face: { blush: true } });
noob.root.scale.setScalar(.72); scene.add(noob.root);
for (const [x, y, c] of [[-.32, -.36, '#ff8fc8'], [.3, -.4, '#7fd3ff'], [.05, -.48, '#ffe066'], [.42, -.18, '#ff8fc8']]) add(noob.head, block(.22, .14, .1, { r: .05 }), plastic(c, { rough: .2 }), x, y, .74);
// thumbs (only in 4B)
const thumbs = [];
for (const K of [bobi, cici]) for (const S of ['L', 'R']) { const th = add(K['elbow' + S], block(.3, .5, .3, { r: .12 }), K.spec.skin || '#f5c79f', 0, -1.1, .1); th.visible = false; thumbs.push(th); }

// the dog: blocks, faces -x at yaw 0 here we build it facing +z and turn the whole group
const dog = { root: group(scene) };
{ const R = dog.root, fur = '#e9b47a', dark = '#a86a3a';
  dog.body = group(R, 0, 1.25, 0); add(dog.body, block(1.5, 1.2, 2.3, { r: .35 }), fur); add(dog.body, block(1.0, .6, 1.4, { r: .25 }), '#fbe3c4', 0, -.35, .2);
  dog.head = group(dog.body, 0, .75, 1.15); add(dog.head, block(1.45, 1.25, 1.25, { r: .4 }), fur, 0, .2, .1);
  add(dog.head, block(.85, .5, .55, { r: .2 }), '#fbe3c4', 0, -.05, .82); add(dog.head, ball(.17), INK, 0, .17, 1.1).scale.set(1.2, .85, .8);
  dog.jaw = group(dog.head, 0, -.25, .55); add(dog.jaw, block(.7, .22, .5, { r: .1 }), '#fbe3c4', 0, -.1, .2);
  dog.tongue = add(dog.jaw, block(.3, .08, .45, { r: .04 }), '#ff6b8a', 0, -.06, .5);
  for (const s of [-1, 1]) { const e = group(dog.head, s * .35, .42, .74); add(e, ball(.19), '#ffffff').scale.set(1, 1.2, .5); add(e, ball(.11), INK, 0, -.02, .08).scale.set(1, 1.2, .5); add(e, ball(.04), glowing('#ffffff', 1.4), .04, .05, .12); }
  for (const [x, c] of [[-.34, '#ff8fc8'], [.0, '#7fd3ff'], [.3, '#ffe066'], [-.15, '#7fd3ff'], [.22, '#ff8fc8']]) add(dog.head, block(.2, .14, .1, { r: .05 }), plastic(c, { rough: .2 }), x, -.18 - Math.abs(x) * .3, 1.1);
  dog.ears = [-1, 1].map((s) => { const p = group(dog.head, s * .72, .7, .1); add(p, block(.32, .8, .55, { r: .14 }), dark, s * .08, -.35, 0); return p; });
  dog.tail = group(dog.body, 0, .35, -1.1); add(dog.tail, block(.25, .25, .9, { r: .1 }), fur, 0, .2, -.35, -35, 0, 0);
  dog.legs = [[-.45, .7], [.45, .7], [-.45, -.75], [.45, -.75]].map(([x, z]) => { const p = group(dog.body, x, -.4, z); add(p, block(.42, .9, .42, { r: .14 }), fur, 0, -.42, 0); add(p, block(.46, .2, .5, { r: .08 }), '#fbe3c4', 0, -.82, .04); return p; });
}
function poseDog(t, { x, z, yaw, sit = 0, bark = 0, wag = 1, y = 0 }) {
  dog.root.position.set(x, y, z); dog.root.rotation.y = yaw * D;
  dog.body.rotation.x = -sit * 32 * D; dog.body.position.y = 1.25 - sit * .1;
  dog.legs.forEach((l, i) => { l.rotation.x = (i < 2 ? sit * 32 : sit * -55) * D; });
  dog.tail.rotation.y = wag * 38 * Math.sin(t * 22) * D;
  dog.head.rotation.x = (sit * 28 - 8 * bark) * D + .06 * Math.sin(t * 5);
  dog.jaw.rotation.x = (8 + 26 * bark) * D; dog.tongue.position.z = .5 + .08 * Math.sin(t * 14);
  dog.ears.forEach((e, i) => { e.rotation.z = (i ? -1 : 1) * (8 + 10 * Math.sin(t * 9 + i)) * D; });
}

// floating stars and hearts (4B)
const FL = [...Array(22)].map((_, i) => { const r = rng(90 + i); return { x: (r() - .5) * 9, y: 1 + r() * 8, z: (r() - .5) * 3, v: .8 + r() * 1.2, ph: r() * 6, kind: i % 2 }; });
const flM = [0, 1].map((k) => { const m = new THREE.InstancedMesh(badge(k ? 'heart' : 'star'), plastic(k ? '#ff8fc8' : '#ffe066', { rough: .3 }), FL.length); m.frustumCulled = false; scene.add(m); return m; });
function floaters(on, t, cx, cz) { const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(); const c = [0, 0]; FL.forEach((f) => { const y = f.y + ((t * f.v + f.ph) % 9) - 1; Q.setFromEuler(E.set(0, Math.sin(t * 2 + f.ph) * .6, Math.sin(t * 3 + f.ph) * .3)); M.compose(V3(cx + f.x + .3 * Math.sin(t * 2 + f.ph), y, cz + f.z), Q, V3(1, 1, 1).multiplyScalar(on ? .9 : 1e-4)); flM[f.kind].setMatrixAt(c[f.kind]++, M); }); flM.forEach((m) => { m.count = c[m === flM[1] ? 1 : 0]; m.instanceMatrix.needsUpdate = true; }); }

const puffs = makePuffs(scene, [[-.4, .4, 4.9, 0, .7, 10], [.6, .4, 4.9, .05, .6, 8]]);   // brake dust, t is shot-local + offset

// ---------------------------------------------------------------- words (SVG)
const NS = 'http://www.w3.org/2000/svg';
function svgText(txt, size, fill = '#fff', stroke = '#1b1a20') { const el = document.createElementNS(NS, 'text'); el.textContent = txt; el.style.fontSize = size + 'px'; el.style.fill = fill; el.style.stroke = stroke; el.style.strokeWidth = size * .19 + 'px'; svg.append(el); return el; }
const put = (el, x, y, s = 1, on = true, rot = 0) => { el.style.display = on ? '' : 'none'; el.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${rot.toFixed(2)}) scale(${s.toFixed(3)})`); };
// subtitles: chunks of 1-2 words
const CHUNKS = []; { let cur = null; SPEC.words.forEach((w, i) => { const brk = !cur || cur.w.length >= 2 || (cur.w[0].w.length + w.w.length) > 15 || /[!?.,]$/.test(cur.w[cur.w.length - 1].w) || w.s - cur.e > .25; if (brk) { cur = { w: [], s: w.s, e: w.e }; CHUNKS.push(cur); } cur.w.push(w); cur.e = w.e; });
  CHUNKS.forEach((c, i) => { c.t1 = i < CHUNKS.length - 1 ? Math.min(CHUNKS[i + 1].s - .04, c.e + .6) : c.e + .8; const tx = c.w.map((x) => x.w).join(' ').replace(/\.\.\./g, '…').toUpperCase(); c.el = svgText(tx, Math.min(92, Math.floor(1500 / Math.max(1, tx.length)))); }); }
function subs(t) { for (const c of CHUNKS) { const a = t - c.s, on = a >= -.03 && t < c.t1 + (c === CHUNKS[CHUNKS.length - 1] ? 0 : 0); const s = a < .08 ? lerp(1.25, .96, clamp(a / .08)) : 1 + .04 * wobble(a - .08, 26, 8); put(c.el, 540, 1600, s, on); } }
const qm = [svgText('?', 150, '#ffe066'), svgText('?', 130, '#8fe0ff')];
const bang = svgText('!', 170, '#ff4b6e');
const guk = svgText('GUK!', 120, '#ffe066');
const cover = { lines: SPEC.cover.title.map((l, i) => svgText(l, i === 1 ? 104 : 92, i === 1 ? '#ffe066' : '#fff')), ring: document.createElementNS(NS, 'ellipse') };
cover.ring.setAttribute('fill', 'none'); cover.ring.setAttribute('stroke', '#ff2a2a'); cover.ring.setAttribute('stroke-width', '16'); svg.append(cover.ring);
const dim = document.createElementNS(NS, 'rect'); dim.setAttribute('width', 1080); dim.setAttribute('height', 1920); dim.setAttribute('fill', '#1a1030'); svg.prepend(dim);
const END = 'BERSAMBUNG!'.split('').map((ch, i) => svgText(ch, 112, ['#ff5f8f', '#ffb43d', '#ffe066', '#6fdc6a', '#4fc3ff', '#9b7bff'][i % 6]));

// ---------------------------------------------------------------- poses
const run = (t, s, face = 'grin') => ({ ...POSES.run(t * 13 + s), face, head: [-4, 0, 0] });
const tiptoe = (t, s) => { const p = Math.sin(t * 5 + s), q = Math.cos(t * 5 + s); return { legL: [22 * p, 2, 30 + 20 * Math.max(0, q)], legR: [-22 * p, 2, 30 + 20 * Math.max(0, -q)], armL: [70, 18, 110], armR: [70, 18, 110], lean: 14, twist: 6 * p, roll: 3 * p, sq: 1 + .03 * Math.abs(p) }; };
const holdCone = (t, s) => ({ ...POSES.sit(t, s), armR: [62, 6, 62], armL: [30, 6, 30], face: 'happy' });
function handPos(K) { K.root.updateMatrixWorld(true); return V3(0, -1.0, .05).applyMatrix4(K.elbowR.matrixWorld); }
function placeCone(c, K, on = true) { c.visible = on; if (!on) return; const p = handPos(K); c.position.set(p.x, p.y - .55 * c.scale.y, p.z); c.rotation.set(0, 0, 0); }

// ---------------------------------------------------------------- shots
function hideAll() {
  for (const o of [bobi.root, cici.root, noob.root, dog.root, goldCone, bowl, eyes, gap, ...heldCones, ...drops, ...sparkles]) o.visible = false;
  for (const e of [...qm, bang, guk, ...cover.lines, ...END]) put(e, 0, 0, 1, false); cover.ring.style.display = 'none';
  thumbs.forEach((th) => th.visible = false); if (mag.parent) mag.parent.remove(mag);
  bushA.position.z = BUSH[1]; bushB.position.z = BUSH[1]; bushA.rotation.set(0, 0, 0); bushB.rotation.set(0, 0, 0); bushA.scale.setScalar(1); bushB.scale.setScalar(1);
  sign.rotation.z = 0; dim.setAttribute('opacity', 0); floaters(false, 0, 0, 0); leaves(-1); puffs(-9);
  camera.fov = 58;
}
let CAM = null;   // [px,py,pz,lx,ly,lz]
const showDrops = (t, glow = 1) => drops.forEach((d, i) => { d.visible = true; const s = sparkles[i]; s.visible = glow > 0; s.position.set(d.position.x + .15, .55, d.position.z + .1); s.scale.setScalar(glow * (.25 + .3 * Math.max(0, Math.sin(t * 5 + i * 1.7)))); });

const SHOT = {
  cover(u) { CAM = [0, 7.5, 17, 0, 3.4, 0]; showDrops(u, .6);
    const ys = [250, 380, 500]; cover.lines.forEach((e, i) => put(e, 540, ys[i] + 40, 1, true));
    const [sx, sy] = onScreen(camera, 0, 4.1, .6); cover.ring.style.display = ''; Object.entries({ cx: sx, cy: sy, rx: 330, ry: 190 }).forEach(([k, v]) => cover.ring.setAttribute(k, v)); },
  '1A'(u, d) { const k = smooth(0, 1, u / d);
    CAM = [lerp(-3, 0, k), lerp(26, 8.5, k), lerp(46, 19, k), lerp(-2, 0, k), lerp(34, 3.6, k), lerp(-6, 0, k)];
    birds.forEach((b, i) => { b.g.position.set(-22 + (u + i * .4) * 13, 15 + i * 2.2 - k * 6, 18 - i * 6); b.g.rotation.y = 0; b.w.forEach((w, j) => w.rotation.x = (j ? 1 : -1) * 40 * Math.sin(u * 18 + i) * D); }); },
  '1B'(u, d) { const z0 = 26 - u * 6.5; bobi.root.visible = cici.root.visible = true;
    pose(bobi, { ...run(u, 0), x: -1.4, z: z0, yaw: 180 }); pose(cici, { ...run(u, 1.7, 'happy'), x: 1.5, z: z0 + .8, yaw: 180 });
    blades.rotation.y = u * 40; CAM = [.2, 1.3, z0 - 8.2, 0, 4.3, z0 + 1]; camera.fov = 66; },
  '1C'(u, d) { bobi.root.visible = true; const k = easeOut(u / .4), x = lerp(.4, .1, k), z = lerp(9, 5.0, k);
    const p = u < .45 ? { ...POSES.land(), lean: -18, face: 'shock', head: [0, 0, 0] } : mix({ ...POSES.land(), lean: -18, face: 'shock' }, { ...POSES.panic(u), armL: [150, 30, 40], armR: [150, 30, 40], face: 'shock', head: [-8, 0, 0] }, smooth(.45, .75, u));
    pose(bobi, { ...p, x, z, yaw: 140 }); blades.rotation.y = 6 + u * 10 * Math.max(0, 1 - u);
    puffs(u + .0); sign.rotation.z = (14 * smooth(.3, .45, u) + 18 * wobble(u - .35, 10, 2.2)) * D; sign.position.x = 0;
    const z2 = smooth(.38, .62, u); CAM = [lerp(17, 11, z2), lerp(12.5, 9.2, z2), lerp(2.6, 2.6, z2), .2, lerp(3.4, 4.1, z2), lerp(2.6, 2.7, z2)];
    camera.fov = lerp(64, 48, z2);
    const [bx, by] = onScreen(camera, x, 7.0, z); put(bang, bx, by - 20 * back(clamp((u - .45) / .2)), back(clamp((u - .45) / .2)), u > .45, -8); },
  '2A'(u, d) { showDrops(u, 1.3); const k = smooth(0, 1, u / d);
    const P = [lerp(1.6, 5.4, k), lerp(.75, 1.4, k), lerp(3.4, 1.6, k)];
    CAM = [...P, lerp(3.6, 9.8, k), lerp(.1, 1.9, k), lerp(1.5, -1.8, k)]; camera.fov = 48; },
  '2B'(u, d) { showDrops(u, 1); bobi.root.visible = cici.root.visible = true; blades.rotation.y = u * 1.5;
    pose(bobi, { ...POSES.stand(u), x: 4.2, z: 3.4, yaw: 160, face: 'worry' });
    const nod = Math.sin(u * 7);
    pose(cici, { ...POSES.stand(u, 1), x: 5.6, z: -.8, yaw: -10, lean: 18 + 3 * nod, head: [6 + 8 * nod, 0, 0], legL: [14, 6, 22], legR: [14, 6, 22], armR: [62 + 8 * nod, 4, 30], armL: [20, 10, 40], face: 'focus' });
    cici.elbowR.add(mag); mag.position.set(0, -1.25, .2); mag.rotation.set(-70 * D, 0, 0); glint.scale.setScalar(.6 + .9 * Math.max(0, Math.sin(u * 4))); mag.scale.setScalar(1.25);
    CAM = [6.9 + .2 * Math.sin(u), 6.6, 8.8, 5.5, 3.0, -.8]; camera.fov = 50; },
  '2C'(u, d) { eyes.visible = true; bushA.position.z = BUSH[1] - .45; bushB.position.z = BUSH[1] + .45; const k = smooth(0, 1, u / d), sh = .05 * Math.sin(u * 23) + .04 * Math.sin(u * 37 + 1);
    const jig = 1 + .03 * Math.sin(u * 30); bushA.scale.setScalar(jig); bushB.scale.setScalar(2 - jig); bushA.rotation.x = .05 * Math.sin(u * 26); bushB.rotation.x = -.05 * Math.sin(u * 24 + 1);
    eyes.children.forEach((e) => { const b = (u % 1.6) > 1.45 ? .15 : 1; e.scale.set(1, b, 1); e.position.x = e.userData.s * .38 + .08 * Math.sin(u * 3); });
    CAM = [lerp(2.2, 5.0, k) + sh, 2.25 + sh, BUSH[1] + .3 * sh, BUSH[0], 2.05, BUSH[1]]; camera.fov = 50; },
  '2D'(u, d) { showDrops(u, .7); bobi.root.visible = cici.root.visible = true; const x0 = 4.4 + u * 1.1;
    pose(bobi, { ...tiptoe(u, 0), x: x0, z: 3.0, yaw: 90, head: [0, -55, 0], face: 'sideeye' }); pose(cici, { ...tiptoe(u, 1.4), x: x0 - 2.4, z: 3.5, yaw: 90, head: [0, -55, 0], face: 'sideeye' });
    CAM = [x0 - .4, 4.2, 13.5, x0 - .2, 3.4, 2]; camera.fov = 56;
    [[bobi, x0, 3.0], [cici, x0 - 2.4, 3.5]].forEach(([K, x, z], i) => { const [sx, sy] = onScreen(camera, x, 7.1, z); put(qm[i], sx, sy + 12 * Math.sin(u * 4 + i), 1 + .06 * Math.sin(u * 6 + i), true, 8 * Math.sin(u * 3 + i)); }); },
  '3A'(u, d) { bobi.root.visible = noob.root.visible = dog.root.visible = bowl.visible = true; const w = smooth(.32 * d, .32 * d + .28, u), op = smooth(.22 * d, .22 * d + .3, u);
    pose(bobi, { ...POSES.stand(u), x: 8.1, z: -1.6, yaw: 75, armL: [lerp(20, 95, op), lerp(10, 40, op), 10], armR: [lerp(20, 95, op), lerp(10, 40, op), 10], lean: 10 * op, face: 'focus' });
    bushA.position.z = BUSH[1] - 3 * op; bushB.position.z = BUSH[1] + 3 * op; bushA.rotation.y = -.25 * op; bushB.rotation.y = .25 * op; leaves(u - .22 * d);
    poseDog(u, { x: 13.6, z: -1.8, yaw: -90, sit: .9 }); pose(noob, { ...POSES.sit(u), x: 15.2, z: -4.4, yaw: -70, y: -1.05, legL: [85, 8, 5], legR: [85, 8, 5], face: 'awkward' });
    const A = [8.0, 4.6, -1.4], B = [13.2, 1.8, -1.8]; CAM = [8.4, 4.4, 5.6, lerp(A[0], B[0], w), lerp(A[1], B[1], w), lerp(A[2], B[2], w)]; camera.fov = 54; },
  '3B'(u, d) { noob.root.visible = dog.root.visible = bowl.visible = true; bushA.position.z = BUSH[1] - 6.5; bushB.position.z = BUSH[1] + 6.5; bushA.rotation.y = -.25; bushB.rotation.y = .25;
    poseDog(u, { x: 13.6, z: -1.8, yaw: -90, sit: .9, wag: 1.3 }); pose(noob, { ...POSES.sit(u), x: 15.2, z: -4.4, yaw: -70, y: -1.05, legL: [85, 8, 5], legR: [85, 8, 5], armR: [150 + 10 * Math.sin(u * 9), 20, 20], face: 'awkward' });
    const a = lerp(180, 80, smooth(0, 1, u / d)) * D, R = 7.2; CAM = [13.6 + R * Math.cos(a), 3.4, -1.8 + R * Math.sin(a), 13.9, 1.9, -2.2]; camera.fov = 52; },
  '3C'(u, d) { dog.root.visible = goldCone.visible = bowl.visible = true; bushA.position.z = BUSH[1] - 6.5; bushB.position.z = BUSH[1] + 6.5;
    const bk = Math.max(0, Math.sin(clamp(u / .35) * Math.PI)), push = smooth(.4, 1.1, u);
    poseDog(u, { x: 13.6, z: -1.8, yaw: -90, sit: .9, bark: bk });
    goldCone.position.set(lerp(11.9, 11.0, push), 0, -.55); goldCone.rotation.set(0, 0, 0); goldCone.userData.glow.scale.setScalar(2.6 + .3 * Math.sin(u * 6));
    const f = smooth(.5, 1.2, u); CAM = [5.4, 3.4, .2, lerp(12.4, 11.2, f), lerp(2.6, 2.1, f), lerp(-1.8, -1.3, f)]; camera.fov = 46;
    const [gx, gy] = onScreen(camera, 12.6, 4.6, -1.8); put(guk, gx, gy, back(clamp(u / .18)), u > .02 && u < .9, -10); },
  '4A'(u, d) { bobi.root.visible = cici.root.visible = dog.root.visible = noob.root.visible = true; blades.rotation.y = u * 6;
    const hop = (ph) => Math.max(0, Math.sin(u * 4 + ph)) ** 6 * .9;
    pose(bobi, { ...holdCone(u, 0), x: -11.3, z: 9.2, y: hop(0) }); pose(cici, { ...holdCone(u, 2), x: -7.3, z: 9.2, y: hop(2) }); pose(noob, { ...holdCone(u, 4), x: -5.4, z: 9.4, y: hop(4) * .7 });
    poseDog(u, { x: -9.3, z: 9.0, yaw: 0, sit: .9, y: 1.45 + hop(1) * .6, wag: 1 }); placeCone(heldCones[0], bobi); placeCone(heldCones[1], cici); placeCone(heldCones[2], noob);
    heldCones[3].visible = true; heldCones[3].position.set(-9.3, 1.55, 10.5);
    const k = smooth(0, 1, u / d); CAM = [-8.6, lerp(4.6, 6.4, k), lerp(17.5, 25, k), -8.6, 3.1, 9]; camera.fov = 52; },
  '4B'(u, d) { bobi.root.visible = cici.root.visible = true; thumbs.forEach((th, i) => th.visible = i % 2 === 1); blades.rotation.y = u * 8;
    const b = Math.sin(u * 9);
    pose(bobi, { ...POSES.stand(u), x: -10.1, z: 11.5, yaw: 8, armR: [82, 6, 100], armL: [10, 8, 10], lean: -4 + 3 * b, roll: 3 * b, head: [-6, 0, 4 * b], face: 'happy' });
    pose(cici, { ...POSES.stand(u, 1), x: -7.9, z: 11.5, yaw: -8, armR: [82, 6, 100], armL: [10, 8, 10], lean: -4 - 3 * b, roll: -3 * b, head: [-6, 0, -4 * b], face: 'happy' });
    floaters(true, u, -9, 12.2);
    const a = lerp(-24, 18, smooth(0, 1, u / d)) * D, R = 8.6; CAM = [-9 + R * Math.sin(a), 4.9, 11.5 + R * Math.cos(a), -9, 4.6, 11.5]; camera.fov = 50; },
  '4C'(u, d) { bobi.root.visible = cici.root.visible = dog.root.visible = noob.root.visible = true; blades.rotation.y = u * 6;
    pose(bobi, { ...holdCone(u, 0), x: -11.3, z: 9.2 }); pose(cici, { ...holdCone(u, 2), x: -7.3, z: 9.2 }); pose(noob, { ...holdCone(u, 4), x: -5.4, z: 9.4 }); poseDog(u, { x: -9.3, z: 9.0, yaw: 0, sit: .9, y: 1.45 });
    placeCone(heldCones[0], bobi); placeCone(heldCones[1], cici); placeCone(heldCones[2], noob);
    const k = smooth(0, 1, u / Math.min(d, 3.2)); CAM = [lerp(-8.6, -4, k), lerp(6.4, 44, k), lerp(25, 58, k), lerp(-8.6, -4, k), lerp(3.1, 0, k), lerp(9, 2, k)]; camera.fov = 52;
    dim.setAttribute('opacity', (.55 * smooth(.6, d, u)).toFixed(3));
    END.forEach((e, i) => { const a = u - .5 - i * .06; put(e, 540 + (i - 5) * 94, 900 - 18 * Math.sin(u * 5 + i) * clamp(a), back(clamp(a / .35)), a > 0, (i % 2 ? 6 : -6)); }); },
};
const GOLD = (k) => { scene.background = SKY0.clone().lerp(SKY1, k); stage.sun.color.copy(SUN0).lerp(SUN1, k); stage.hemi.intensity = 1.35 - .25 * k; };

function renderAt(t) {
  hideAll(); fountain(t); swings.forEach((s, i) => s.rotation.x = .35 * Math.sin(t * 2.2 + i * 1.6)); birds.forEach((b) => b.g.position.set(0, -50, 0));
  const sh = SPEC.shots.find((s) => t >= s.t0 && t < s.t1) || SPEC.shots[SPEC.shots.length - 1];
  const u = t - sh.t0, d = sh.t1 - sh.t0;
  GOLD(sh.id === '4C' ? smooth(0, 2.5, u) : 0);
  // cover and later shots need the camera first for screen-pinned words: set a provisional camera, run, then set again
  for (let pass = 0; pass < 2; pass++) { SHOT[sh.id](u, d); camera.position.set(CAM[0], CAM[1], CAM[2]); camera.lookAt(CAM[3], CAM[4], CAM[5]); camera.updateProjectionMatrix(); camera.updateMatrixWorld(); }
  stage.render();
  subs(sh.id === 'cover' ? -9 : t);
}
window.__renderAt = renderAt;
window.addEventListener('hf-seek', (e) => renderAt(e.detail.time));
renderAt(window.__hfThreeTime || 0);
