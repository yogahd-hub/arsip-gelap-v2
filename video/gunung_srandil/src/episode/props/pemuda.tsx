import React from 'react';
import type {AssetProps} from '../../engine/types';

// Dua pemuda Srandil (orang ketiga). "aku": topi pet hijau lumut, kemeja flanel merah tua kotak-kotak di atas kaos hitam, jins biru, sepatu kets putih.
// "teman": hoodie abu terang bertudung, celana cargo cokelat, sandal gunung hitam, kalung tas kecil. Proporsi dewasa, kerangka sendi, semua pose BERGERAK.
// pose: aku_jalan | teman_jalan (samping kanan, 700x1400) | aku_belakang | teman_belakang (dari belakang menjauh, 520x1400)
//       | teman_jongkok (berjongkok menaruh bunga, tangan menjulur, 700x1400) | aku_toleh (menoleh pelan ke kanan belakang, napas tertahan, 700x1400)
const INK = '#0a0806', KULIT = '#b88058', KULIT_D = '#8e5e3c';
const PAL = {
  aku: {atas: '#7a2a26', atasD: '#561c1a', motif: '#2a0e0c', bawah: '#3a5a8a', bawahD: '#2a4268', sepatu: '#ecebe6', sol: '#9a9a96'},
  teman: {atas: '#a8acb0', atasD: '#7e8288', motif: '#5a5e64', bawah: '#6a5238', bawahD: '#4e3c28', sepatu: '#1e1e20', sol: '#3a3a3a'},
};
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const rad = (d: number) => (d * Math.PI) / 180;
type Pt = [number, number];
const go = (p: Pt, len: number, ang: number): Pt => [p[0] + Math.sin(rad(ang)) * len, p[1] + Math.cos(rad(ang)) * len];
const Limb = ({pts, w, c}: {pts: Pt[]; w: number; c: string}) => { const d = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0]} ${p[1]}`).join(' '); return <g><path d={d} stroke={INK} strokeWidth={w + 8} strokeLinecap="round" strokeLinejoin="round" fill="none" /><path d={d} stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g>; };

const Pemuda: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const p = pose ?? 'aku_jalan'; const who = p.startsWith('teman') ? 'teman' : 'aku'; const C = PAL[who]; const m = p.split('_')[1];
  const Kepala = ({look, mulut}: {look: number; mulut: 'tutup' | 'buka'}) => <g transform={`scale(${look} 1)`}>
    <rect x="-22" y="48" width="44" height="46" fill={KULIT} stroke={INK} strokeWidth="5" />
    <ellipse cx="0" cy="0" rx="64" ry="76" fill={KULIT} stroke={INK} strokeWidth="6" />
    {who === 'aku' ? <><path d="M-68 -10 Q-66 -86 4 -88 Q60 -86 66 -30 L-68 -24 Z" fill="#2e4a2a" stroke={INK} strokeWidth="5" /><path d="M40 -34 Q100 -34 112 -18 L54 -18 Z" fill="#24381f" stroke={INK} strokeWidth="5" /></>
      : <><path d="M-84 60 Q-96 -60 -20 -100 Q60 -110 84 -40 Q90 0 70 20 Q40 -50 -20 -50 Q-50 -20 -56 60 Z" fill={C.atas} stroke={INK} strokeWidth="6" /><path d="M-40 -60 Q0 -76 40 -56" stroke={C.atasD} strokeWidth="6" fill="none" /></>}
    <ellipse cx="-14" cy="8" rx="13" ry="19" fill={KULIT_D} stroke={INK} strokeWidth="4" />
    <circle cx="34" cy="0" r={mulut === 'buka' ? 9 : 7} fill={INK} /><path d="M28 -20 l22 -2" stroke={INK} strokeWidth="5" />
    <path d="M60 8 q12 10 2 20" stroke={INK} strokeWidth="5" fill="none" />
    {mulut === 'buka' ? <ellipse cx="38" cy="46" rx="9" ry="11" fill="#2a120a" /> : <path d="M30 44 q14 4 22 -4" stroke={INK} strokeWidth="5" fill="none" />}
  </g>;
  const Badan = ({lean}: {lean: number}) => <g transform={`rotate(${lean})`}>
    <path d="M-76 -214 Q-86 -60 -72 200 H74 Q86 -60 76 -214 Q0 -238 -76 -214 Z" fill={C.atas} stroke={INK} strokeWidth="6" />
    {who === 'aku' ? <>{[-40, 0, 40].map((x) => <path key={x} d={`M${x} -220 V196`} stroke={C.motif} strokeWidth="6" opacity="0.6" />)}{[-140, -60, 20, 100].map((y) => <path key={y} d={`M-76 ${y} H76`} stroke={C.motif} strokeWidth="6" opacity="0.6" />)}<path d="M10 -214 L30 -150 L54 -214" fill="#141414" /></>
      : <><path d="M-50 40 H50 V120 H-50 Z" fill={C.atasD} stroke={INK} strokeWidth="4" /><path d="M-20 -200 L-26 -100 M20 -200 L26 -100" stroke="#e8e8e8" strokeWidth="5" /></>}
    <rect x="-74" y="186" width="148" height="34" fill={C.bawah} stroke={INK} strokeWidth="5" />
  </g>;
  const Sepatu = ({a, r = 0}: {a: Pt; r?: number}) => <g transform={`translate(${a[0]} ${a[1]}) rotate(${r})`}><path d="M-28 -18 Q-34 18 -22 26 H86 Q100 22 96 6 Q80 -14 40 -22 Z" fill={C.sepatu} stroke={INK} strokeWidth="5" /><path d="M-24 22 H92" stroke={C.sol} strokeWidth="8" /></g>;

  if (m === 'belakang') {
    const ph = f / 6 + (who === 'teman' ? 1.4 : 0); const s = 1 - ease(T) * 0.22; const lift = (i: number) => Math.max(0, Math.sin(ph + i * Math.PI)) * 60;
    return (
      <svg width={520} height={1400} viewBox="0 0 520 1400">
        <g transform={`translate(260 1380) scale(${s}) translate(-260 -1380) translate(${Math.sin(ph) * 6} ${-Math.abs(Math.cos(ph)) * 10})`}>
          <ellipse cx="260" cy="1372" rx="140" ry="16" fill="#000" opacity="0.35" />
          {[0, 1].map((i) => { const x = 215 + i * 90; const y = 1330 - lift(i); return <g key={i}><Limb pts={[[x, 800], [x + (i ? 6 : -6), 1060 - lift(i) * 0.7], [x, y]]} w={78} c={i ? C.bawahD : C.bawah} /><path d={`M${x - 42} ${y + 8} H${x + 42} V${y + 38} Q${x} ${y + 50} ${x - 42} ${y + 38} Z`} fill={C.sepatu} stroke={INK} strokeWidth="5" /></g>; })}
          {[0, 1].map((i) => <Limb key={'a' + i} pts={[[150 + i * 220, 430], [134 + i * 252, 640 + Math.sin(ph + i * Math.PI) * 24], [140 + i * 240, 820 + Math.sin(ph + i * Math.PI) * 34]]} w={56} c={C.atas} />)}
          <path d="M144 400 Q124 600 154 850 H366 Q396 600 376 400 Q260 368 144 400 Z" fill={C.atas} stroke={INK} strokeWidth="6" />
          {who === 'aku' ? <>{[200, 260, 320].map((x) => <path key={x} d={`M${x} 390 V850`} stroke={C.motif} strokeWidth="6" opacity="0.6" />)}{[480, 600, 720].map((y) => <path key={y} d={`M150 ${y} H370`} stroke={C.motif} strokeWidth="6" opacity="0.6" />)}</> : <path d="M180 400 Q260 520 340 400 L330 360 Q260 420 190 360 Z" fill={C.atasD} stroke={INK} strokeWidth="5" />}
          <rect x="150" y="830" width="220" height="40" fill={C.bawah} stroke={INK} strokeWidth="5" />
          <rect x="238" y="350" width="44" height="50" fill={KULIT} stroke={INK} strokeWidth="5" />
          {who === 'aku' ? <><ellipse cx="260" cy="290" rx="64" ry="76" fill={KULIT} stroke={INK} strokeWidth="6" /><path d="M196 300 Q192 216 260 212 Q328 216 324 300 Q300 324 260 324 Q220 324 196 300 Z" fill="#141210" /><path d="M192 270 Q190 196 260 194 Q330 196 328 270 Z" fill="#2e4a2a" stroke={INK} strokeWidth="5" /></>
            : <path d="M180 380 Q170 230 260 200 Q350 230 340 380 Q260 400 180 380 Z" fill={C.atas} stroke={INK} strokeWidth="6" />}
        </g>
      </svg>
    );
  }

  if (m === 'jongkok') {
    // tampak belakang: berjongkok menghadap petilasan, punggung membungkuk, lengan kanan menjulur menaruh bunga (maju pelan), napas.
    const reach = ease(T * 1.4); const br = Math.sin(f / 10) * 5;
    return (
      <svg width={700} height={1400} viewBox="0 0 700 1400">
        <ellipse cx="350" cy="1370" rx="220" ry="20" fill="#000" opacity="0.4" />
        {[-1, 1].map((sd) => <g key={sd}><path d={`M${350 + sd * 120} 1180 Q${350 + sd * 170} 1290 ${350 + sd * 120} 1340 L${350 + sd * 40} 1340 Q${350 + sd * 30} 1260 ${350 + sd * 40} 1180 Z`} fill={C.bawah} stroke={INK} strokeWidth="6" /><path d={`M${350 + sd * 130} 1330 h${-sd * 100} v34 h${sd * 110} Z`} fill={C.sepatu} stroke={INK} strokeWidth="5" /></g>)}
        <path d={`M200 1200 Q170 900 240 ${760 + br} Q350 ${700 + br} 460 ${760 + br} Q530 900 500 1200 Q350 1240 200 1200 Z`} fill={C.atas} stroke={INK} strokeWidth="7" />
        <path d={`M260 ${780 + br} Q350 ${740 + br} 440 ${780 + br}`} stroke={C.atasD} strokeWidth="10" fill="none" />
        <path d="M350 800 V1180" stroke={C.atasD} strokeWidth="6" />
        <Limb pts={[[250, 830 + br], [200, 1000], [190, 1150]]} w={58} c={C.atasD} />
        <Limb pts={[[450, 830 + br], [540 + reach * 30, 960 - reach * 40], [600 + reach * 40, 1060 - reach * 80]]} w={58} c={C.atas} />
        <circle cx={600 + reach * 40} cy={1060 - reach * 80} r="26" fill={KULIT} stroke={INK} strokeWidth="5" />
        {[0, 1, 2].map((i) => <circle key={i} cx={620 + reach * 40 + i * 20} cy={1090 - reach * 80 + (i % 2) * 12} r="15" fill={['#c8283a', '#f0e8d8', '#e8c84a'][i]} stroke={INK} strokeWidth="3" />)}
        <path d={`M270 ${800 + br} Q250 ${600 + br} 350 ${580 + br} Q450 ${600 + br} 430 ${800 + br} Q350 ${830 + br} 270 ${800 + br} Z`} fill={C.atas} stroke={INK} strokeWidth="7" />
        <path d={`M300 ${640 + br} Q350 ${610 + br} 400 ${640 + br}`} stroke={C.atasD} strokeWidth="8" fill="none" />
      </svg>
    );
  }

  const jalan = m === 'jalan'; const ph = f / 5.5 + (who === 'teman' ? 1.4 : 0); const amp = jalan ? 24 : 0; const bob = 8 * Math.abs(Math.cos(ph)) * (amp ? 1 : 0);
  const toleh = m === 'toleh'; const lean = toleh ? -4 : 0; const br = Math.sin(f / (toleh ? 6 : 10)) * 5;
  const H: Pt = [300, 780 + bob]; const S = go(H, 410, 180 + lean); const S2: Pt = [S[0], S[1] - br * 0.5];
  const leg = (a: number, bend: number) => { const k = go(H, 330, a); const an = go(k, 320, a - bend); return [H, k, an] as Pt[]; };
  const L1 = jalan ? leg(amp * Math.sin(ph), 22 * Math.max(0, Math.sin(ph + 1.2)) + 4) : leg(-8, 4);
  const L2 = jalan ? leg(-amp * Math.sin(ph), 22 * Math.max(0, Math.sin(ph + 1.2 + Math.PI)) + 4) : leg(10, 4);
  const arm = (c: number, d: number) => { const e = go(S2, 220, c); const w = go(e, 200, c + d); return [S2, e, w] as Pt[]; };
  const hp = toleh ? ease(T * 2) : 0;
  const A1 = jalan ? arm(-20 * Math.sin(ph), 18) : arm(20 + hp * 60, 40 + hp * 40); const A2 = jalan ? arm(20 * Math.sin(ph), 18) : arm(10, 10);
  const look = toleh && T > 0.35 ? -1 : 1; const headC = go(S2, 150, 180 + lean);
  return (
    <svg width={700} height={1400} viewBox="0 0 700 1400">
      <g transform="translate(40 0)">
        <ellipse cx={H[0] + 30} cy="1372" rx="160" ry="18" fill="#000" opacity="0.35" />
        <Limb pts={A2} w={52} c={C.atasD} /><circle cx={A2[2][0]} cy={A2[2][1]} r="24" fill={KULIT_D} stroke={INK} strokeWidth="5" />
        <Limb pts={L2} w={72} c={C.bawahD} /><Sepatu a={L2[2]} />
        <g transform={`translate(${(S2[0] + H[0]) / 2} ${(S2[1] + H[1]) / 2})`}><Badan lean={lean} /></g>
        <Limb pts={L1} w={74} c={C.bawah} /><Sepatu a={L1[2]} />
        <g transform={`translate(${headC[0]} ${headC[1]}) rotate(${toleh ? -6 * (T > 0.35 ? 1 : ease(T * 3)) : 0})`}><Kepala look={look} mulut={toleh ? 'buka' : 'tutup'} /></g>
        <Limb pts={A1} w={54} c={C.atas} /><circle cx={A1[2][0]} cy={A1[2][1]} r="26" fill={KULIT} stroke={INK} strokeWidth="5" />
        {toleh && <g transform={`translate(${A1[2][0]} ${A1[2][1]})`}><rect x="-22" y="-60" width="44" height="80" rx="8" fill="#141418" stroke="#8a8a90" strokeWidth="4" /><circle cx="0" cy="-48" r="6" fill="#fff8e0" /><path d={`M0 -48 L${-200} ${-260} L${-60} ${-300} Z`} fill="#fff8e0" opacity={0.15 + 0.05 * Math.sin(f / 3)} /></g>}
      </g>
    </svg>
  );
};
export default Pemuda;
