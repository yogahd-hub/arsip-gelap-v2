import React from 'react';
import type {AssetProps} from '../../engine/types';

// Dua pemuda Goa Belanda (orang ketiga, desain baru). "aku": jaket korduroi cokelat karamel, kacamata bingkai hitam, celana chino krem, sepatu kanvas hijau tua.
// "teman": hoodie hitam bertudung terpasang, berjenggot tipis, celana jins abu, sepatu kets merah bata.
// pose: aku_belakang|teman_belakang (berjalan menjauh, 520x1400) · aku_diam|teman_diam (berdiri dari belakang, napas; aku memegang HP bersenter) ·
//       teman_tarik (samping, tangan kiri menjulur menarik lengan, 700x1400) · aku_toleh (samping, menoleh pelan ke kiri, gelap) ·
//       aku_duduk|teman_duduk (duduk di tanah, lutut ditekuk, napas terengah, 700x1400). Semua BERGERAK.
const INK = '#0a0806', KULIT = '#ae7a54', KULIT_D = '#86583a';
const PAL = {
  aku: {atas: '#8a5a2e', atasD: '#6a421e', bawah: '#c8b48a', bawahD: '#a8946c', sepatu: '#2e4a32', topi: ''},
  teman: {atas: '#1a1a1e', atasD: '#0e0e12', bawah: '#6a6e74', bawahD: '#4e5258', sepatu: '#a8402e', topi: '#1a1a1e'},
};
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const rad = (d: number) => (d * Math.PI) / 180;
type Pt = [number, number];
const go = (p: Pt, len: number, ang: number): Pt => [p[0] + Math.sin(rad(ang)) * len, p[1] + Math.cos(rad(ang)) * len];
const Limb = ({pts, w, c}: {pts: Pt[]; w: number; c: string}) => { const d = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0]} ${p[1]}`).join(' '); return <g><path d={d} stroke={INK} strokeWidth={w + 8} strokeLinecap="round" strokeLinejoin="round" fill="none" /><path d={d} stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g>; };

const Pemuda: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const p = pose ?? 'aku_belakang'; const who = p.startsWith('teman') ? 'teman' : 'aku'; const C = PAL[who]; const m = p.split('_')[1];
  const Kepala = ({look, kaget}: {look: number; kaget: boolean}) => <g transform={`scale(${look} 1)`}>
    <rect x="-22" y="48" width="44" height="46" fill={KULIT} stroke={INK} strokeWidth="5" />
    <ellipse cx="0" cy="0" rx="64" ry="76" fill={KULIT} stroke={INK} strokeWidth="6" />
    {C.topi ? <path d="M-68 0 Q-70 -96 0 -98 Q70 -96 68 0 Q60 -30 0 -30 Q-60 -30 -68 0 Z" fill={C.topi} stroke={INK} strokeWidth="5" /> : <path d="M-66 10 Q-70 -80 4 -84 Q64 -80 68 -24 Q40 -54 -8 -44 Q-30 -14 -42 22 Z" fill="#1a1410" />}
    <ellipse cx="-14" cy="8" rx="13" ry="19" fill={KULIT_D} stroke={INK} strokeWidth="4" />
    {!C.topi && <g><circle cx="34" cy="0" r="22" fill="#e8f0f4" fillOpacity="0.25" stroke="#111" strokeWidth="6" /><path d="M12 -2 H-40" stroke="#111" strokeWidth="6" /></g>}
    {C.topi && <path d="M-40 30 Q0 90 60 50 Q50 80 10 86 Q-30 80 -40 30 Z" fill="#2a1e16" />}
    <circle cx="34" cy="0" r={kaget ? 9 : 7} fill={INK} /><path d="M26 -22 l22 -2" stroke={INK} strokeWidth="5" />
    <path d="M60 8 q12 10 2 20" stroke={INK} strokeWidth="5" fill="none" />
    {kaget ? <ellipse cx="38" cy="46" rx="9" ry="11" fill="#2a120a" /> : <path d="M30 44 q14 4 22 -4" stroke={INK} strokeWidth="5" fill="none" />}
  </g>;
  const Badan = ({lean}: {lean: number}) => <g transform={`rotate(${lean})`}>
    <path d="M-78 -214 Q-88 -60 -74 190 H76 Q88 -60 78 -214 Q0 -238 -78 -214 Z" fill={C.atas} stroke={INK} strokeWidth="6" />
    <rect x="-80" y="170" width="160" height="30" rx="8" fill={C.atasD} stroke={INK} strokeWidth="4" />
    {who === 'aku' ? <>{[-50, -25, 0, 25, 50].map((x) => <path key={x} d={`M${x} -210 V180`} stroke={C.atasD} strokeWidth="4" opacity="0.7" />)}<path d="M-40 -214 L0 -150 L40 -214" fill="#e8e0cc" stroke={INK} strokeWidth="4" /></> : <><path d="M-70 -200 Q0 -170 70 -200" stroke={C.atasD} strokeWidth="18" fill="none" /><rect x="-60" y="40" width="40" height="60" fill={C.atasD} /></>}
    <rect x="-74" y="196" width="148" height="34" fill={C.bawah} stroke={INK} strokeWidth="5" />
  </g>;
  const Sepatu = ({a}: {a: Pt}) => <g transform={`translate(${a[0]} ${a[1]})`}><path d="M-30 -24 Q-36 18 -24 26 H84 Q100 22 96 4 Q82 -16 40 -24 Z" fill={C.sepatu} stroke={INK} strokeWidth="5" /><path d="M-26 22 H92" stroke="#1a120a" strokeWidth="9" /></g>;

  if (m === 'belakang' || m === 'diam') {
    const jalan = m === 'belakang'; const ph = f / 6 + (who === 'teman' ? 1.4 : 0); const s = jalan ? 1 - ease(T) * 0.2 : 1; const lift = (i: number) => jalan ? Math.max(0, Math.sin(ph + i * Math.PI)) * 60 : 0; const br = Math.sin(f / 8) * 4;
    return (
      <svg width={520} height={1400} viewBox="0 0 520 1400">
        <g transform={`translate(260 1380) scale(${s}) translate(-260 -1380) translate(${jalan ? Math.sin(ph) * 6 : 0} ${jalan ? -Math.abs(Math.cos(ph)) * 10 : br})`}>
          <ellipse cx="260" cy="1372" rx="140" ry="16" fill="#000" opacity="0.35" />
          {[0, 1].map((i) => { const x = 215 + i * 90; const y = 1330 - lift(i); return <g key={i}><Limb pts={[[x, 800], [x + (i ? 6 : -6), 1060 - lift(i) * 0.7], [x, y]]} w={78} c={i ? C.bawahD : C.bawah} /><path d={`M${x - 42} ${y + 8} H${x + 42} V${y + 38} Q${x} ${y + 50} ${x - 42} ${y + 38} Z`} fill={C.sepatu} stroke={INK} strokeWidth="5" /></g>; })}
          <Limb pts={[[150, 430], [134, 640 + (jalan ? Math.sin(ph) * 24 : 0)], [140, 820 + (jalan ? Math.sin(ph) * 34 : 0)]]} w={56} c={C.atas} />
          {who === 'aku' ? <Limb pts={[[370, 430], [420, 600], [400, 420]]} w={56} c={C.atas} /> : <Limb pts={[[370, 430], [386, 640 + (jalan ? -Math.sin(ph) * 24 : 0)], [380, 820]]} w={56} c={C.atas} />}
          {who === 'aku' && <g><rect x="380" y="370" width="40" height="70" rx="8" fill="#101216" stroke="#7a8090" strokeWidth="4" /><circle cx="400" cy="380" r="9" fill="#fff8e0" /></g>}
          <path d="M144 400 Q124 600 154 840 H366 Q396 600 376 400 Q260 368 144 400 Z" fill={C.atas} stroke={INK} strokeWidth="6" />
          <rect x="146" y="820" width="228" height="34" rx="8" fill={C.atasD} stroke={INK} strokeWidth="4" />
          {who === 'aku' ? <path d="M160 420 L360 760" stroke="#2a1a10" strokeWidth="12" /> : <path d="M180 400 Q260 460 340 400 L330 370 Q260 420 190 370 Z" fill={C.atasD} stroke={INK} strokeWidth="5" />}
          <rect x="150" y="850" width="220" height="30" fill={C.bawah} stroke={INK} strokeWidth="5" />
          <rect x="238" y="350" width="44" height="50" fill={KULIT} stroke={INK} strokeWidth="5" />
          <ellipse cx="260" cy="290" rx="64" ry="76" fill={KULIT} stroke={INK} strokeWidth="6" />
          {C.topi ? <path d="M192 300 Q188 196 260 192 Q332 196 328 300 Q260 280 192 300 Z" fill={C.topi} stroke={INK} strokeWidth="5" /> : <path d="M196 300 Q192 216 260 212 Q328 216 324 300 Q300 324 260 324 Q220 324 196 300 Z" fill="#1a1410" />}
        </g>
      </svg>
    );
  }

  if (m === 'duduk') {
    const br = Math.sin(f / 6) * 5;
    const H: Pt = [280, 1240]; const S: Pt = [300, 840 + br]; const K: Pt = [470, 1060]; const A: Pt = [520, 1330]; const K2: Pt = [450, 1090]; const A2: Pt = [560, 1340];
    const E: Pt = [400, 1020 + br * 0.5]; const W: Pt = [470, 1060];
    return (
      <svg width={700} height={1400} viewBox="0 0 700 1400">
        <ellipse cx="380" cy="1360" rx="260" ry="22" fill="#000" opacity="0.35" />
        <Limb pts={[H, K2, A2]} w={70} c={C.bawahD} /><Sepatu a={A2} />
        <g transform={`translate(${(S[0] + H[0]) / 2} ${(S[1] + H[1]) / 2}) rotate(-8) scale(1 0.95)`}><Badan lean={0} /></g>
        <Limb pts={[H, K, A]} w={74} c={C.bawah} /><Sepatu a={A} />
        <g transform={`translate(${S[0] + 30} ${S[1] - 160}) rotate(${10 + br})`}><Kepala look={1} kaget={false} /></g>
        <Limb pts={[S, E, W]} w={54} c={C.atas} /><circle cx={W[0]} cy={W[1]} r="24" fill={KULIT} stroke={INK} strokeWidth="5" />
      </svg>
    );
  }

  const tarik = m === 'tarik' || m === 'sorot'; const sorot = m === 'sorot'; const toleh = m === 'toleh'; const br = Math.sin(f / (toleh ? 5 : 9)) * 5; const lean = toleh ? -4 : -6;
  const H: Pt = [300, 780]; const S = go(H, 410, 180 + lean); const S2: Pt = [S[0], S[1] - br * 0.5];
  const leg = (a: number, bend: number) => { const k = go(H, 330, a); const an = go(k, 320, a - bend); return [H, k, an] as Pt[]; };
  const L1 = leg(-8, 4); const L2 = leg(12, 4);
  const arm = (c: number, d: number) => { const e = go(S2, 220, c); const w = go(e, 200, c + d); return [S2, e, w] as Pt[]; };
  const pull = tarik ? ease(T * 3) : 0;
  const A1 = sorot ? arm(100 + Math.sin(f * 1.5) * 2, -10) : tarik ? arm(-70 - pull * 20 + Math.sin(f / 3) * 3, -10) : arm(20, 30); const A2 = arm(-10, 10);
  const look = toleh ? (T > 0.3 ? -1 : 1) : sorot ? 1 : -1; const headC = go(S2, 150, 180 + lean);
  return (
    <svg width={700} height={1400} viewBox="0 0 700 1400">
      <g transform="translate(60 0)">
        <ellipse cx={H[0] + 30} cy="1372" rx="160" ry="18" fill="#000" opacity="0.35" />
        <Limb pts={A2} w={52} c={C.atasD} /><circle cx={A2[2][0]} cy={A2[2][1]} r="24" fill={KULIT_D} stroke={INK} strokeWidth="5" />
        <Limb pts={L2} w={72} c={C.bawahD} /><Sepatu a={L2[2]} />
        <g transform={`translate(${(S2[0] + H[0]) / 2} ${(S2[1] + H[1]) / 2})`}><Badan lean={lean} /></g>
        <Limb pts={L1} w={74} c={C.bawah} /><Sepatu a={L1[2]} />
        <g transform={`translate(${headC[0]} ${headC[1]}) rotate(${toleh ? -5 : 0})`}><Kepala look={look} kaget={toleh || tarik} /></g>
        <Limb pts={A1} w={54} c={C.atas} /><circle cx={A1[2][0]} cy={A1[2][1]} r="26" fill={KULIT} stroke={INK} strokeWidth="5" />
        {sorot && <g transform={`translate(${A1[2][0]} ${A1[2][1]})`}><rect x="-10" y="-22" width="70" height="40" rx="8" fill="#141414" stroke="#6a6a6a" strokeWidth="4" /><path d={`M60 -4 L460 ${-180 + Math.sin(f / 7) * 20} L460 ${160 + Math.sin(f / 7) * 20} Z`} fill="#ffe2a0" opacity={0.35 + 0.06 * Math.sin(f * 1.3)} /></g>}
      </g>
    </svg>
  );
};
export default Pemuda;
