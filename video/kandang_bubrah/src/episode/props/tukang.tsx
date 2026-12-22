import React from 'react';
import type {AssetProps} from '../../engine/types';

// "Aku" — tukang bangunan (orang ketiga). Kaos abu lusuh berdebu semen, celana kerja cokelat, sepatu bot hitam, handuk oranye di leher,
// topi lusuh, kulit sawo matang. Proporsi orang dewasa, anatomi lengkap. Box 700x1400, kaki di y≈1372, menghadap kanan.
// pose (semua BERGERAK): jalan | siap (godam di bahu, napas) | ayun (mengayun godam berulang) | senter (menyorot senter ke depan) | lari | toleh (menoleh ke belakang kaget, gemetar)
const INK = '#0a0806', KULIT = '#a8744c', KULIT_D = '#82552f', KAOS = '#8a8478', KAOS_D = '#6a655a', CELANA = '#4e3e2e', CELANA_D = '#3a2e22', BOT = '#141210', HANDUK = '#c86a2a', TOPI = '#2e3e34';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const rad = (d: number) => (d * Math.PI) / 180;
type Pt = [number, number];
const go = (p: Pt, len: number, ang: number): Pt => [p[0] + Math.sin(rad(ang)) * len, p[1] - Math.cos(rad(ang)) * len * -1];
// ang: 0 = lurus ke bawah, +90 = ke kanan (depan), 180 = ke atas
const Limb = ({pts, w, c}: {pts: Pt[]; w: number; c: string}) => {
  const d = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0]} ${p[1]}`).join(' ');
  return <g><path d={d} stroke={INK} strokeWidth={w + 8} strokeLinecap="round" strokeLinejoin="round" fill="none" /><path d={d} stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g>;
};
const Bot = ({a}: {a: Pt}) => <g transform={`translate(${a[0]} ${a[1]})`}><path d="M-30 -30 Q-36 20 -24 28 H84 Q98 24 94 6 Q76 -16 30 -22 L26 -30 Z" fill={BOT} stroke="#3a3a3a" strokeWidth="4" /><path d="M-26 24 H90" stroke="#4a4a46" strokeWidth="8" /></g>;
const Kepala = ({c, look = 1, tilt = 0}: {c: Pt; look?: number; tilt?: number}) => (
  <g transform={`translate(${c[0]} ${c[1]}) rotate(${tilt}) scale(${look} 1)`}>
    <rect x="-22" y="48" width="44" height="46" fill={KULIT} stroke={INK} strokeWidth="5" />
    <ellipse cx="0" cy="0" rx="68" ry="78" fill={KULIT} stroke={INK} strokeWidth="6" />
    <path d="M-72 -10 Q-70 -86 0 -88 Q64 -86 74 -24 L120 -18 Q118 -4 70 -6 Q20 -40 -40 -20 Q-60 0 -66 10 Z" fill={TOPI} stroke={INK} strokeWidth="5" />
    <ellipse cx="-14" cy="10" rx="14" ry="20" fill={KULIT_D} stroke={INK} strokeWidth="4" />
    <circle cx="36" cy="4" r="7" fill={INK} /><path d="M28 -14 l22 -2" stroke={INK} strokeWidth="5" />
    <path d="M62 14 q14 10 2 22" stroke={INK} strokeWidth="5" fill="none" />
    <path d="M26 48 q16 2 24 -6" stroke={INK} strokeWidth="5" fill="none" />
    <path d="M-10 30 q30 30 60 20" stroke="#3a2a1a" strokeWidth="6" opacity="0.5" fill="none" />
  </g>
);
const Godam = ({h, ang}: {h: Pt; ang: number}) => (
  <g transform={`translate(${h[0]} ${h[1]}) rotate(${ang})`}>
    <rect x="-12" y="-420" width="24" height="470" fill="#8a6a3a" stroke={INK} strokeWidth="5" />
    <rect x="-70" y="-500" width="140" height="90" rx="10" fill="#4a4a50" stroke={INK} strokeWidth="6" />
    <rect x="-70" y="-500" width="140" height="20" fill="#6a6a70" />
  </g>
);

const Tukang: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const m = pose ?? 'jalan';
  const lari = m === 'lari'; const ph = f / (lari ? 3.2 : 5.5);
  const amp = lari ? 42 : m === 'jalan' ? 24 : 0; const bob = (lari ? 14 : 8) * Math.abs(Math.cos(ph)) * (amp ? 1 : 0);
  const br = Math.sin(f / 14) * 5;
  const lean = lari ? 14 : m === 'toleh' ? -6 : m === 'senter' ? 6 : 0;
  const shake = m === 'toleh' ? Math.sin(f * 2.2) * 3 : 0;
  const H: Pt = [300 + shake, 780 + bob]; const S = go(H, 410, 180 + lean);
  const S2: Pt = [S[0], S[1] - br * 0.5];
  const leg = (a: number, bend: number) => { const k = go(H, 330, a); const an = go(k, 320, a - bend); return [H, k, an] as Pt[]; };
  let L1: Pt[], L2: Pt[];
  if (amp) { L1 = leg(amp * Math.sin(ph), (lari ? 60 : 22) * Math.max(0, Math.sin(ph + 1.2)) + 4); L2 = leg(-amp * Math.sin(ph), (lari ? 60 : 22) * Math.max(0, Math.sin(ph + 1.2 + Math.PI)) + 4); }
  else if (m === 'ayun') { L1 = leg(18, 10); L2 = leg(-14, 4); }
  else if (m === 'toleh') { L1 = leg(-10, 4); L2 = leg(10, 4); }
  else { L1 = leg(5, 2); L2 = leg(-5, 2); }
  const arm = (c: number, d: number) => { const e = go(S2, 220, c); const w = go(e, 200, c + d); return [S2, e, w] as Pt[]; };
  let A1: Pt[], A2: Pt[], hammer: {h: Pt; ang: number} | null = null, beam = false;
  if (lari) { A1 = arm(-40 * Math.sin(ph), 80); A2 = arm(40 * Math.sin(ph), 80); }
  else if (m === 'siap') { A1 = arm(150, -110); A2 = arm(20, 30); hammer = {h: A1[2], ang: -60}; }
  else if (m === 'ayun') {
    const p = (f % 36) / 36; const sw = p < 0.55 ? 170 - p / 0.55 * 20 : 150 - ease((p - 0.55) / 0.2) * 100; // angkat lalu hantam
    A1 = arm(sw, -10); A2 = arm(sw - 10, -6); hammer = {h: A1[2], ang: sw - 180 + 180};
  }
  else if (m === 'senter') { A1 = arm(85 + Math.sin(f / 12) * 4, 4); A2 = arm(60, 40); beam = true; }
  else if (m === 'toleh') { A1 = arm(30, 60); A2 = arm(40, 70); }
  else { A1 = arm(-20 * Math.sin(ph), 18); A2 = arm(20 * Math.sin(ph), 18); hammer = m === 'jalan' ? {h: A2[2], ang: 180 + 10} : null; }
  const look = m === 'toleh' ? (T > 0.2 ? -1 : 1) : 1;
  const headC = go(S2, 150, 180 + lean);
  const tuck = (pts: Pt[]) => pts;
  return (
    <svg width={700} height={1400} viewBox="0 0 700 1400">
      <g transform={`translate(${lari ? 60 : 40} ${-bob * 0.2})`}>
        <ellipse cx={H[0] + 30} cy="1372" rx="160" ry="18" fill="#000" opacity="0.35" />
        {hammer && m === 'jalan' && <Godam h={hammer.h} ang={hammer.ang} />}
        <Limb pts={tuck(A2)} w={52} c={KAOS_D} /><circle cx={A2[2][0]} cy={A2[2][1]} r="24" fill={KULIT_D} stroke={INK} strokeWidth="5" />
        <Limb pts={L2} w={72} c={CELANA_D} /><Bot a={L2[2]} />
        {/* badan */}
        <g transform={`translate(${(S2[0] + H[0]) / 2} ${(S2[1] + H[1]) / 2}) rotate(${lean})`}>
          <path d="M-74 -214 Q-84 -60 -70 200 H72 Q84 -60 74 -214 Q0 -238 -74 -214 Z" fill={KAOS} stroke={INK} strokeWidth="6" />
          {Array.from({length: 8}, (_, i) => <circle key={i} cx={-50 + (i * 37) % 100} cy={-150 + (i * 53) % 320} r={6 + (i % 3) * 3} fill="#c8c2b0" opacity="0.45" />)}
          <rect x="-74" y="186" width="148" height="34" fill={CELANA} stroke={INK} strokeWidth="5" />
          <path d="M-60 -220 Q0 -170 60 -220 L50 -180 Q0 -150 -50 -180 Z" fill={HANDUK} stroke={INK} strokeWidth="4" />
          <path d="M40 -190 q20 60 8 120" stroke={HANDUK} strokeWidth="22" strokeLinecap="round" fill="none" />
        </g>
        <Limb pts={L1} w={74} c={CELANA} /><Bot a={L1[2]} />
        <Kepala c={headC} look={look} tilt={lean * 0.5} />
        {hammer && m !== 'jalan' && <Godam h={hammer.h} ang={hammer.ang} />}
        <Limb pts={A1} w={54} c={KAOS} /><circle cx={A1[2][0]} cy={A1[2][1]} r="26" fill={KULIT} stroke={INK} strokeWidth="5" />
        {beam && <g transform={`translate(${A1[2][0]} ${A1[2][1]})`}><rect x="-6" y="-16" width="70" height="32" rx="8" fill="#2a2a2e" stroke={INK} strokeWidth="4" /><path d="M64 -16 L700 -200 L700 220 L64 16 Z" fill="#fff6d0" opacity={0.18 + 0.05 * Math.sin(f / 5)} /></g>}
      </g>
    </svg>
  );
};
export default Tukang;
