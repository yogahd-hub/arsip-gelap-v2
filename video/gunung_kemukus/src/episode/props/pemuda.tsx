import React from 'react';
import type {AssetProps} from '../../engine/types';

// Dua pemuda (orang ketiga). "aku": jaket hitam, kaos abu, jins biru, sepatu kets putih, rambut pendek.
// "teman": peci hitam, baju koko hijau pucat, celana kain gelap, sandal. Proporsi orang dewasa (kepala ±1/7), anatomi lengkap.
// pose: aku_jalan | teman_jalan (samping menghadap kanan, 700x1400) | aku_belakang | teman_belakang (dari belakang naik menjauh, 520x1400)
//       | aku_toleh (berdiri, menoleh ke belakang kaget, napas & gemetar, 700x1400). Semua BERGERAK.
const INK = '#0a0806', KULIT = '#b07a52', KULIT_D = '#8a5a3a';
const PAL = {
  aku: {atas: '#1c1e24', atasD: '#121418', bawah: '#3a5a8a', bawahD: '#2a4268', sepatu: '#ecebe6', rambut: '#141210', peci: false},
  teman: {atas: '#c8dcc0', atasD: '#a0b498', bawah: '#2a2a30', bawahD: '#1c1c22', sepatu: '#3a2a1e', rambut: '#141210', peci: true},
};
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const rad = (d: number) => (d * Math.PI) / 180;
type Pt = [number, number];
const go = (p: Pt, len: number, ang: number): Pt => [p[0] + Math.sin(rad(ang)) * len, p[1] + Math.cos(rad(ang)) * len];
const Limb = ({pts, w, c}: {pts: Pt[]; w: number; c: string}) => { const d = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0]} ${p[1]}`).join(' '); return <g><path d={d} stroke={INK} strokeWidth={w + 8} strokeLinecap="round" strokeLinejoin="round" fill="none" /><path d={d} stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g>; };

const Pemuda: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const p = pose ?? 'aku_jalan'; const who = p.startsWith('teman') ? 'teman' : 'aku'; const C = PAL[who]; const m = p.split('_')[1];
  if (m === 'belakang') {
    const ph = f / 6 + (who === 'teman' ? 1.4 : 0); const s = 1 - ease(T) * 0.25; const lift = (i: number) => Math.max(0, Math.sin(ph + i * Math.PI)) * 60;
    return (
      <svg width={520} height={1400} viewBox="0 0 520 1400">
        <g transform={`translate(260 1380) scale(${s}) translate(-260 -1380) translate(${Math.sin(ph) * 6} ${-Math.abs(Math.cos(ph)) * 10})`}>
          <ellipse cx="260" cy="1372" rx="140" ry="16" fill="#000" opacity="0.35" />
          {[0, 1].map((i) => { const x = 215 + i * 90; const y = 1330 - lift(i); return <g key={i}><Limb pts={[[x, 800], [x + (i ? 6 : -6), 1060 - lift(i) * 0.7], [x, y]]} w={78} c={i ? C.bawahD : C.bawah} /><path d={`M${x - 42} ${y + 8} H${x + 42} V${y + 38} Q${x} ${y + 50} ${x - 42} ${y + 38} Z`} fill={C.sepatu} stroke={INK} strokeWidth="5" /></g>; })}
          {[0, 1].map((i) => <Limb key={'a' + i} pts={[[150 + i * 220, 430], [134 + i * 252, 640 + Math.sin(ph + i * Math.PI) * 24], [140 + i * 240, 820 + Math.sin(ph + i * Math.PI) * 34]]} w={54} c={C.atas} />)}
          <path d="M146 400 Q126 600 156 850 H364 Q394 600 374 400 Q260 368 146 400 Z" fill={C.atas} stroke={INK} strokeWidth="6" />
          {who === 'aku' && <path d="M180 420 Q260 470 340 420" stroke="#2e3038" strokeWidth="14" fill="none" />}
          <rect x="150" y="830" width="220" height="40" fill={C.bawah} stroke={INK} strokeWidth="5" />
          <rect x="238" y="350" width="44" height="50" fill={KULIT} stroke={INK} strokeWidth="5" />
          <ellipse cx="260" cy="290" rx="66" ry="78" fill={KULIT} stroke={INK} strokeWidth="6" />
          <path d="M194 300 Q190 210 260 208 Q330 210 326 300 Q300 330 260 330 Q220 330 194 300 Z" fill={C.rambut} />
          {C.peci && <rect x="196" y="196" width="128" height="70" rx="10" fill="#0e0e10" stroke="#3a3a3e" strokeWidth="4" />}
          {[-1, 1].map((sd) => <ellipse key={sd} cx={260 + sd * 66} cy="300" rx="14" ry="22" fill={KULIT_D} stroke={INK} strokeWidth="4" />)}
        </g>
      </svg>
    );
  }
  const jalan = m === 'jalan'; const ph = f / 5.5 + (who === 'teman' ? 1.4 : 0); const amp = jalan ? 24 : 0; const bob = 8 * Math.abs(Math.cos(ph)) * (amp ? 1 : 0);
  const shake = m === 'toleh' ? Math.sin(f * 2.2) * 3 : 0; const lean = m === 'toleh' ? -6 : 0; const br = Math.sin(f / 10) * 5;
  const H: Pt = [300 + shake, 780 + bob]; const S = go(H, 410, 180 + lean); const S2: Pt = [S[0], S[1] - br * 0.5];
  const leg = (a: number, bend: number) => { const k = go(H, 330, a); const an = go(k, 320, a - bend); return [H, k, an] as Pt[]; };
  const L1 = jalan ? leg(amp * Math.sin(ph), 22 * Math.max(0, Math.sin(ph + 1.2)) + 4) : leg(-10, 4);
  const L2 = jalan ? leg(-amp * Math.sin(ph), 22 * Math.max(0, Math.sin(ph + 1.2 + Math.PI)) + 4) : leg(10, 4);
  const arm = (c: number, d: number) => { const e = go(S2, 220, c); const w = go(e, 200, c + d); return [S2, e, w] as Pt[]; };
  const A1 = jalan ? arm(-20 * Math.sin(ph), 18) : arm(30, 60); const A2 = jalan ? arm(20 * Math.sin(ph), 18) : arm(40, 70);
  const look = m === 'toleh' && T > 0.25 ? -1 : 1; const headC = go(S2, 150, 180 + lean);
  const Sepatu = ({a}: {a: Pt}) => <g transform={`translate(${a[0]} ${a[1]})`}><path d="M-28 -18 Q-34 18 -22 26 H86 Q100 22 96 6 Q80 -14 40 -22 Z" fill={C.sepatu} stroke={INK} strokeWidth="5" /><path d="M-24 22 H92" stroke={who === 'aku' ? '#9a9a96' : '#1a120a'} strokeWidth="8" /></g>;
  return (
    <svg width={700} height={1400} viewBox="0 0 700 1400">
      <g transform="translate(40 0)">
        <ellipse cx={H[0] + 30} cy="1372" rx="160" ry="18" fill="#000" opacity="0.35" />
        <Limb pts={A2} w={52} c={C.atasD} /><circle cx={A2[2][0]} cy={A2[2][1]} r="24" fill={KULIT_D} stroke={INK} strokeWidth="5" />
        <Limb pts={L2} w={72} c={C.bawahD} /><Sepatu a={L2[2]} />
        <g transform={`translate(${(S2[0] + H[0]) / 2} ${(S2[1] + H[1]) / 2}) rotate(${lean})`}>
          <path d="M-74 -214 Q-84 -60 -70 200 H72 Q84 -60 74 -214 Q0 -238 -74 -214 Z" fill={C.atas} stroke={INK} strokeWidth="6" />
          {who === 'aku' ? <><path d="M20 -214 V200" stroke="#3a3c44" strokeWidth="6" /><path d="M-10 -214 L30 -150 L70 -214" fill="#6a6c70" /></> : <>{[0, 1, 2].map((i) => <circle key={i} cx="26" cy={-170 + i * 60} r="6" fill="#8a9a80" />)}</>}
          <rect x="-74" y="186" width="148" height="34" fill={C.bawah} stroke={INK} strokeWidth="5" />
        </g>
        <Limb pts={L1} w={74} c={C.bawah} /><Sepatu a={L1[2]} />
        <g transform={`translate(${headC[0]} ${headC[1]}) rotate(${lean * 0.5}) scale(${look} 1)`}>
          <rect x="-22" y="48" width="44" height="46" fill={KULIT} stroke={INK} strokeWidth="5" />
          <ellipse cx="0" cy="0" rx="66" ry="78" fill={KULIT} stroke={INK} strokeWidth="6" />
          {C.peci ? <rect x="-66" y="-92" width="130" height="62" rx="10" fill="#0e0e10" stroke="#3a3a3e" strokeWidth="4" /> : <path d="M-68 6 Q-70 -84 4 -84 Q66 -80 70 -20 Q40 -50 -10 -40 Q-30 -10 -40 20 Z" fill={C.rambut} />}
          <ellipse cx="-14" cy="6" rx="14" ry="20" fill={KULIT_D} stroke={INK} strokeWidth="4" />
          <circle cx="34" cy="-4" r={m === 'toleh' ? 9 : 7} fill={INK} /><path d="M30 -24 l20 -4" stroke={INK} strokeWidth="5" />
          <path d="M60 8 q12 10 2 20" stroke={INK} strokeWidth="5" fill="none" />
          {m === 'toleh' ? <ellipse cx="38" cy="46" rx="10" ry="12" fill="#2a120a" /> : <path d="M30 44 q14 4 22 -4" stroke={INK} strokeWidth="5" fill="none" />}
        </g>
        <Limb pts={A1} w={54} c={C.atas} /><circle cx={A1[2][0]} cy={A1[2][1]} r="26" fill={KULIT} stroke={INK} strokeWidth="5" />
      </g>
    </svg>
  );
};
export default Pemuda;
