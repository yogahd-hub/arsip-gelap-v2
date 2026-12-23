import React from 'react';
import type {AssetProps} from '../../engine/types';

// Penumpang "aku" (orang ketiga): topi hitam, jaket windbreaker merah marun bergaris putih di lengan, jins gelap, sepatu kets putih, ransel abu besar.
// pose: berdiri (dari belakang, sendirian di peron, napas, kepala celingak, 520x1400) · jalan (samping kanan, 700x1400) ·
//       duduk (di bangku tampak samping, kaki menjuntai, HP menyala di tangan, 700x1400) · toleh (duduk lalu kepala menoleh ke kanan pelan, membeku) ·
//       naik (dari belakang, melangkah naik ke pintu gerbong, mengecil masuk, 520x1400). Semua BERGERAK.
const INK = '#0a0806', KULIT = '#b07850', KULIT_D = '#86563a', JAKET = '#6a1e26', JAKET_D = '#4a1218', JINS = '#26324a', JINS_D = '#1a2236', SEPATU = '#ecebe6', RANSEL = '#6a6e74';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const rad = (d: number) => (d * Math.PI) / 180;
type Pt = [number, number];
const go = (p: Pt, len: number, ang: number): Pt => [p[0] + Math.sin(rad(ang)) * len, p[1] + Math.cos(rad(ang)) * len];
const Limb = ({pts, w, c}: {pts: Pt[]; w: number; c: string}) => { const d = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0]} ${p[1]}`).join(' '); return <g><path d={d} stroke={INK} strokeWidth={w + 8} strokeLinecap="round" strokeLinejoin="round" fill="none" /><path d={d} stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g>; };

const Penumpang: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const m = pose ?? 'jalan';
  const Kepala = ({look, kaget}: {look: number; kaget: boolean}) => <g transform={`scale(${look} 1)`}>
    <rect x="-22" y="48" width="44" height="46" fill={KULIT} stroke={INK} strokeWidth="5" />
    <ellipse cx="0" cy="0" rx="64" ry="76" fill={KULIT} stroke={INK} strokeWidth="6" />
    <path d="M-68 -6 Q-66 -88 6 -90 Q62 -86 68 -28 L-68 -22 Z" fill="#141416" stroke={INK} strokeWidth="5" /><path d="M42 -34 Q104 -34 116 -18 L56 -18 Z" fill="#0e0e10" stroke={INK} strokeWidth="5" />
    <ellipse cx="-14" cy="8" rx="13" ry="19" fill={KULIT_D} stroke={INK} strokeWidth="4" />
    <circle cx="34" cy="0" r={kaget ? 9 : 7} fill={INK} /><path d="M26 -20 l22 -2" stroke={INK} strokeWidth="5" />
    <path d="M60 8 q12 10 2 20" stroke={INK} strokeWidth="5" fill="none" />
    {kaget ? <ellipse cx="38" cy="46" rx="9" ry="11" fill="#2a120a" /> : <path d="M30 44 q14 4 22 -4" stroke={INK} strokeWidth="5" fill="none" />}
  </g>;
  const Badan = () => <g>
    <path d="M-150 -200 Q-170 -40 -140 120 L-70 140 L-70 -210 Z" fill={RANSEL} stroke={INK} strokeWidth="6" /><path d="M-150 -60 H-80" stroke="#4a4e54" strokeWidth="8" />
    <path d="M-78 -214 Q-88 -60 -74 196 H76 Q88 -60 78 -214 Q0 -238 -78 -214 Z" fill={JAKET} stroke={INK} strokeWidth="6" />
    <path d="M24 -214 V196" stroke={JAKET_D} strokeWidth="6" /><path d="M-70 -190 L-60 0" stroke="#2a2a2a" strokeWidth="10" />
    <rect x="-74" y="196" width="148" height="34" fill={JINS} stroke={INK} strokeWidth="5" />
  </g>;
  const Sepatu = ({a}: {a: Pt}) => <g transform={`translate(${a[0]} ${a[1]})`}><path d="M-28 -18 Q-34 18 -22 26 H86 Q100 22 96 6 Q80 -14 40 -22 Z" fill={SEPATU} stroke={INK} strokeWidth="5" /><path d="M-24 22 H92" stroke="#9a9a96" strokeWidth="8" /></g>;

  if (m === 'berdiri' || m === 'naik') {
    const naik = m === 'naik'; const s = naik ? 1 - ease(T * 1.2) * 0.35 : 1; const y = naik ? -ease(T * 1.2) * 220 : 0; const ph = f / 5; const lift = (i: number) => naik ? Math.max(0, Math.sin(ph + i * Math.PI)) * 70 : 0;
    const head = naik ? 0 : Math.sin(f / 30) * 8; const br = Math.sin(f / 9) * 4;
    return (
      <svg width={520} height={1400} viewBox="0 0 520 1400">
        <g transform={`translate(260 1380) scale(${s}) translate(-260 -1380) translate(0 ${y + br})`}>
          <ellipse cx="260" cy="1372" rx="140" ry="16" fill="#000" opacity="0.35" />
          {[0, 1].map((i) => { const x = 215 + i * 90; const yy = 1330 - lift(i); return <g key={i}><Limb pts={[[x, 800], [x + (i ? 6 : -6), 1060 - lift(i) * 0.7], [x, yy]]} w={78} c={i ? JINS_D : JINS} /><path d={`M${x - 42} ${yy + 8} H${x + 42} V${yy + 38} Q${x} ${yy + 50} ${x - 42} ${yy + 38} Z`} fill={SEPATU} stroke={INK} strokeWidth="5" /></g>; })}
          {[0, 1].map((i) => <Limb key={'a' + i} pts={[[150 + i * 220, 430], [134 + i * 252, 640], [140 + i * 240, 820]]} w={56} c={JAKET} />)}
          {[0, 1].map((i) => <path key={'g' + i} d={`M${134 + i * 252} 600 h${i ? 26 : -26}`} stroke="#e8e8e8" strokeWidth="8" />)}
          <path d="M144 400 Q124 600 154 850 H366 Q396 600 376 400 Q260 368 144 400 Z" fill={JAKET} stroke={INK} strokeWidth="6" />
          <path d="M170 420 Q150 620 180 800 H340 Q370 620 350 420 Q260 396 170 420 Z" fill={RANSEL} stroke={INK} strokeWidth="6" /><rect x="200" y="560" width="120" height="90" rx="14" fill="#5a5e64" stroke={INK} strokeWidth="4" />
          <rect x="150" y="840" width="220" height="40" fill={JINS} stroke={INK} strokeWidth="5" />
          <g transform={`rotate(${head} 260 360)`}><rect x="238" y="350" width="44" height="50" fill={KULIT} stroke={INK} strokeWidth="5" /><ellipse cx="260" cy="290" rx="64" ry="76" fill={KULIT} stroke={INK} strokeWidth="6" /><path d="M192 300 Q188 196 260 192 Q332 196 328 300 Z" fill="#141416" stroke={INK} strokeWidth="5" /></g>
        </g>
      </svg>
    );
  }

  if (m === 'duduk' || m === 'toleh') {
    const toleh = m === 'toleh'; const br = Math.sin(f / (toleh ? 5 : 10)) * 4; const turn = toleh ? ease((T - 0.2) / 0.4) : 0; const sh = toleh && T > 0.6 ? Math.sin(f * 2) * 2 : 0;
    const H: Pt = [300, 980]; const S: Pt = [300 + sh, 580 + br]; const K: Pt = [520, 990]; const A: Pt = [520, 1310]; const K2: Pt = [500, 1000]; const A2: Pt = [470, 1310];
    const E: Pt = [380, 820]; const W: Pt = [500, 800];
    return (
      <svg width={700} height={1400} viewBox="0 0 700 1400">
        <ellipse cx="400" cy="1350" rx="240" ry="20" fill="#000" opacity="0.35" />
        <Limb pts={[H, K2, A2]} w={70} c={JINS_D} /><Sepatu a={A2} />
        <g transform={`translate(${(S[0] + H[0]) / 2} ${(S[1] + H[1]) / 2}) scale(1 0.98)`}><Badan /></g>
        <Limb pts={[H, K, A]} w={74} c={JINS} /><Sepatu a={A} />
        <g transform={`translate(${S[0] + 20} ${S[1] - 160}) rotate(${toleh ? -4 : 12})`}><Kepala look={turn > 0.5 ? -1 : 1} kaget={toleh && turn > 0.5} /></g>
        <Limb pts={[S, E, W]} w={54} c={JAKET} /><circle cx={W[0]} cy={W[1]} r="24" fill={KULIT} stroke={INK} strokeWidth="5" />
        <g transform={`translate(${W[0] + 20} ${W[1] - 30}) rotate(20)`}><rect x="-20" y="-40" width="40" height="72" rx="8" fill="#101216" stroke="#7a8090" strokeWidth="4" /><rect x="-15" y="-32" width="30" height="54" rx="4" fill="#d8e4f0" opacity={0.7 + 0.2 * Math.sin(f / 8)} /></g>
        {!toleh && <ellipse cx={W[0] + 10} cy={W[1] - 120} rx="90" ry="70" fill="#d8e4f0" opacity="0.08" />}
      </svg>
    );
  }

  const ph = f / 5.5; const amp = 22; const bob = 7 * Math.abs(Math.cos(ph)); const br = Math.sin(f / 10) * 4;
  const H: Pt = [300, 780 + bob]; const S = go(H, 410, 183); const S2: Pt = [S[0], S[1] - br * 0.5];
  const leg = (a: number, bend: number) => { const k = go(H, 330, a); const an = go(k, 320, a - bend); return [H, k, an] as Pt[]; };
  const L1 = leg(amp * Math.sin(ph), 22 * Math.max(0, Math.sin(ph + 1.2)) + 4); const L2 = leg(-amp * Math.sin(ph), 22 * Math.max(0, Math.sin(ph + 1.2 + Math.PI)) + 4);
  const arm = (c: number, d: number) => { const e = go(S2, 220, c); const w = go(e, 200, c + d); return [S2, e, w] as Pt[]; };
  const A1 = arm(-20 * Math.sin(ph), 18); const A2 = arm(20 * Math.sin(ph), 18); const headC = go(S2, 150, 183);
  return (
    <svg width={700} height={1400} viewBox="0 0 700 1400">
      <g transform="translate(60 0)">
        <ellipse cx={H[0] + 30} cy="1372" rx="160" ry="18" fill="#000" opacity="0.35" />
        <Limb pts={A2} w={52} c={JAKET_D} /><circle cx={A2[2][0]} cy={A2[2][1]} r="24" fill={KULIT_D} stroke={INK} strokeWidth="5" />
        <Limb pts={L2} w={72} c={JINS_D} /><Sepatu a={L2[2]} />
        <g transform={`translate(${(S2[0] + H[0]) / 2} ${(S2[1] + H[1]) / 2}) rotate(3)`}><Badan /></g>
        <Limb pts={L1} w={74} c={JINS} /><Sepatu a={L1[2]} />
        <g transform={`translate(${headC[0]} ${headC[1]})`}><Kepala look={Math.sin(f / 30) > 0.6 ? -1 : 1} kaget={false} /></g>
        <Limb pts={A1} w={54} c={JAKET} /><circle cx={A1[2][0]} cy={A1[2][1]} r="26" fill={KULIT} stroke={INK} strokeWidth="5" />
      </g>
    </svg>
  );
};
export default Penumpang;
