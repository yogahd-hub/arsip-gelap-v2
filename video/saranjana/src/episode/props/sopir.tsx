import React from 'react';
import type {AssetProps} from '../../engine/types';

// Sopir kurir pengiriman (orang ketiga, "aku"): jaket kerja biru tua dengan garis reflektif kuning-oranye, topi kurir biru, celana kargo abu gelap,
// sepatu kerja cokelat, HP di tangan kiri. Proporsi dewasa, kerangka sendi. pose: jalan (melangkah pelan ragu ke kanan, kepala celingak-celinguk, 700x1400)
// | toleh (berhenti, menoleh ke belakang kaget, napas cepat, 700x1400). Semua BERGERAK.
const INK = '#0a0806', KULIT = '#a87450', KULIT_D = '#7e5434', JAKET = '#1e2c48', JAKET_D = '#141e34', REF = '#f0a830', CELANA = '#3a3e44', CELANA_D = '#2a2d32', SEPATU = '#4a3020';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const rad = (d: number) => (d * Math.PI) / 180;
type Pt = [number, number];
const go = (p: Pt, len: number, ang: number): Pt => [p[0] + Math.sin(rad(ang)) * len, p[1] + Math.cos(rad(ang)) * len];
const Limb = ({pts, w, c}: {pts: Pt[]; w: number; c: string}) => { const d = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0]} ${p[1]}`).join(' '); return <g><path d={d} stroke={INK} strokeWidth={w + 8} strokeLinecap="round" strokeLinejoin="round" fill="none" /><path d={d} stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g>; };

const Sopir: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const jalan = (pose ?? 'jalan') === 'jalan';
  const ph = f / 7; const amp = jalan ? 18 : 0; const bob = jalan ? 7 * Math.abs(Math.cos(ph)) : 0;
  const br = Math.sin(f / (jalan ? 10 : 5)) * 5; const lean = jalan ? 3 : -5;
  const H: Pt = [300, 780 + bob]; const S = go(H, 410, 180 + lean); const S2: Pt = [S[0], S[1] - br * 0.5];
  const leg = (a: number, bend: number) => { const k = go(H, 330, a); const an = go(k, 320, a - bend); return [H, k, an] as Pt[]; };
  const L1 = jalan ? leg(amp * Math.sin(ph), 20 * Math.max(0, Math.sin(ph + 1.2)) + 4) : leg(-8, 4);
  const L2 = jalan ? leg(-amp * Math.sin(ph), 20 * Math.max(0, Math.sin(ph + 1.2 + Math.PI)) + 4) : leg(12, 4);
  const arm = (c: number, d: number) => { const e = go(S2, 220, c); const w = go(e, 200, c + d); return [S2, e, w] as Pt[]; };
  const A1 = jalan ? arm(30 - 12 * Math.sin(ph), 70) : arm(60, 60); const A2 = jalan ? arm(14 * Math.sin(ph), 14) : arm(-10, 20);
  const look = jalan ? (Math.sin(f / 25) > 0.4 ? -1 : 1) : (T > 0.3 ? -1 : 1); const headC = go(S2, 150, 180 + lean);
  const Sepatu = ({a}: {a: Pt}) => <g transform={`translate(${a[0]} ${a[1]})`}><path d="M-30 -20 Q-36 18 -24 26 H84 Q100 22 96 4 Q82 -16 40 -24 Z" fill={SEPATU} stroke={INK} strokeWidth="5" /><path d="M-26 22 H92" stroke="#1a120a" strokeWidth="9" /></g>;
  return (
    <svg width={700} height={1400} viewBox="0 0 700 1400">
      <g transform="translate(40 0)">
        <ellipse cx={H[0] + 30} cy="1372" rx="160" ry="18" fill="#000" opacity="0.35" />
        <Limb pts={A2} w={54} c={JAKET_D} /><circle cx={A2[2][0]} cy={A2[2][1]} r="24" fill={KULIT_D} stroke={INK} strokeWidth="5" />
        <Limb pts={L2} w={72} c={CELANA_D} /><Sepatu a={L2[2]} />
        <g transform={`translate(${(S2[0] + H[0]) / 2} ${(S2[1] + H[1]) / 2}) rotate(${lean})`}>
          <path d="M-80 -214 Q-90 -60 -76 210 H78 Q90 -60 80 -214 Q0 -240 -80 -214 Z" fill={JAKET} stroke={INK} strokeWidth="6" />
          <path d="M-80 20 H80 M-80 60 H80" stroke={REF} strokeWidth="14" /><path d="M30 -214 V210" stroke="#0e1424" strokeWidth="6" />
          <rect x="20" y="-130" width="44" height="50" fill={JAKET_D} stroke={INK} strokeWidth="4" />
          <rect x="-76" y="196" width="152" height="34" fill={CELANA} stroke={INK} strokeWidth="5" />
        </g>
        <Limb pts={L1} w={74} c={CELANA} /><Sepatu a={L1[2]} />
        <g transform={`translate(${headC[0]} ${headC[1]}) scale(${look} 1)`}>
          <rect x="-22" y="48" width="44" height="46" fill={KULIT} stroke={INK} strokeWidth="5" />
          <ellipse cx="0" cy="0" rx="64" ry="76" fill={KULIT} stroke={INK} strokeWidth="6" />
          <path d="M-68 -8 Q-66 -88 6 -90 Q62 -86 68 -28 L-68 -22 Z" fill="#24365a" stroke={INK} strokeWidth="5" /><path d="M42 -34 Q104 -34 114 -18 L56 -18 Z" fill="#1a2a48" stroke={INK} strokeWidth="5" />
          <ellipse cx="-14" cy="8" rx="13" ry="19" fill={KULIT_D} stroke={INK} strokeWidth="4" />
          <circle cx="34" cy="0" r={jalan ? 7 : 9} fill={INK} /><path d="M26 -20 l22 -4" stroke={INK} strokeWidth="5" />
          <path d="M60 8 q12 10 2 20" stroke={INK} strokeWidth="5" fill="none" /><path d="M-10 40 q20 20 50 6" stroke="#3a2618" strokeWidth="8" fill="none" opacity="0.5" />
          {jalan ? <path d="M30 46 h22" stroke={INK} strokeWidth="5" /> : <ellipse cx="40" cy="48" rx="9" ry="12" fill="#2a120a" />}
        </g>
        <Limb pts={A1} w={56} c={JAKET} /><circle cx={A1[2][0]} cy={A1[2][1]} r="26" fill={KULIT} stroke={INK} strokeWidth="5" />
        <g transform={`translate(${A1[2][0] + 10} ${A1[2][1] - 30})`}><rect x="-20" y="-40" width="40" height="72" rx="8" fill="#101216" stroke="#7a8090" strokeWidth="4" /><rect x="-15" y="-32" width="30" height="54" rx="4" fill="#d8e4f0" opacity={0.5 + 0.3 * Math.sin(f / 6)} /></g>
      </g>
    </svg>
  );
};
export default Sopir;
