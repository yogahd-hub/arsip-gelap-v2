import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0c0c0e';
const PUTIH = '#d8d4c8', PUTIH_D = '#a8a498', KUNING = '#e8c060';

// Gedung London Sumatra (gedung kolonial putih tua 5 lantai, Medan) dari luar, malam.
// pose: fasad (WIDE dari jalan, lampu jalan kuning) | pilar (DARI BAWAH: deret pilar tinggi & jendela kayu gelap ke langit malam)
const Jendela: React.FC<{x: number; y: number; w: number; h: number; lit?: boolean}> = ({x, y, w, h, lit}) => (
  <g>
    <rect x={x} y={y} width={w} height={h} fill={lit ? '#5a4420' : '#141210'} stroke={INK} strokeWidth="5" />
    <line x1={x + w / 2} y1={y} x2={x + w / 2} y2={y + h} stroke="#3a2a1a" strokeWidth="5" />
    <line x1={x} y1={y + h * 0.4} x2={x + w} y2={y + h * 0.4} stroke="#3a2a1a" strokeWidth="5" />
    <path d={`M${x - 6} ${y} Q${x + w / 2} ${y - w * 0.4} ${x + w + 6} ${y}`} fill="none" stroke={PUTIH_D} strokeWidth="8" />
  </g>
);
const GedungLuar: React.FC<AssetProps> = ({frame: f, pose}) => {
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;
  const sky = <><defs><linearGradient id="gl-s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#04050a" /><stop offset="1" stopColor="#1a1c28" /></linearGradient></defs><rect width="1080" height="1920" fill="url(#gl-s)" /></>;
  if (pose === 'pilar') return svg(<>
    {sky}
    {[[180, 300], [620, 160], [900, 420]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="3" fill="#d8e0ff" opacity={0.4 + 0.3 * Math.sin(f / 9 + i)} />)}
    {/* dinding menjulang dari bawah (perspektif menyempit ke atas) */}
    <path d="M-100 1920 L180 0 H900 L1180 1920 Z" fill={PUTIH_D} stroke={INK} strokeWidth="10" />
    {[0, 1, 2, 3, 4].map((i) => { const xb = -40 + i * 290, xt = 220 + i * 160; return <g key={i}>
      <path d={`M${xb - 60} 1920 L${xt - 22} 0 H${xt + 22} L${xb + 60} 1920 Z`} fill={PUTIH} stroke={INK} strokeWidth="9" />
      <path d={`M${xb + 20} 1920 L${xt + 8} 0`} stroke={PUTIH_D} strokeWidth="14" />
    </g>; })}
    {[0, 1, 2, 3].map((i) => { const xb = 105 + i * 290, xt = 300 + i * 160; return [1500, 1000, 600, 280].map((y, j) => { const k = 1 - y / 1920; const x = xb + (xt - xb) * (1 - y / 1920); const w = 120 * (0.4 + 0.6 * (y / 1920)), h = 240 * (0.4 + 0.6 * (y / 1920)); return <Jendela key={`${i}${j}`} x={x - w / 2} y={y - h} w={w} h={h} lit={i === 2 && j === 1} />; }); })}
    <ellipse cx="540" cy="1900" rx="600" ry="200" fill={KUNING} opacity="0.15" />
    <rect width="1080" height="1920" fill="#000" opacity="0.2" />
  </>);
  return svg(<>
    {sky}
    {/* gedung putih kolonial */}
    <rect x="60" y="420" width="960" height="1100" fill={PUTIH} stroke={INK} strokeWidth="12" />
    <rect x="40" y="380" width="1000" height="60" fill={PUTIH_D} stroke={INK} strokeWidth="10" />
    <path d="M360 380 Q540 220 720 380 Z" fill={PUTIH} stroke={INK} strokeWidth="10" />
    <circle cx="540" cy="330" r="34" fill="#141210" stroke={INK} strokeWidth="6" />
    {[640, 860, 1080, 1300].map((y) => <line key={y} x1="60" y1={y} x2="1020" y2={y} stroke={PUTIH_D} strokeWidth="10" />)}
    {[0, 1, 2, 3, 4, 5].map((c) => [0, 1, 2, 3].map((r) => <Jendela key={`${c}${r}`} x={110 + c * 152} y={470 + r * 220} w={86} h={150} lit={(c === 4 && r === 2)} />))}
    {[100, 260, 412, 564, 716, 868, 990].map((x) => <rect key={x} x={x - 8} y="440" width="16" height="1080" fill={PUTIH_D} opacity="0.6" />)}
    {/* pintu masuk */}
    <path d="M440 1520 V1360 Q540 1280 640 1360 V1520 Z" fill="#1a1410" stroke={INK} strokeWidth="10" />
    <text x="540" y="1250" textAnchor="middle" fontFamily="Georgia, serif" fontWeight="700" fontSize="40" fill="#6a665c" letterSpacing="4">LONDON SUMATRA</text>
    {/* noda kusam */}
    {[[200, 600], [880, 1000], [400, 1150], [760, 500]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="80" ry="40" fill="#8a867a" opacity="0.4" />)}
    <rect y="1520" width="1080" height="400" fill="#18181c" stroke={INK} strokeWidth="8" />
    <path d="M0 1700 H1080" stroke="#d8cc90" strokeWidth="10" strokeDasharray="70 60" opacity="0.4" />
    {/* lampu jalan */}
    {[120, 960].map((x, i) => <g key={x}>
      <ellipse cx={x} cy="1000" rx="200" ry="200" fill={KUNING} opacity={0.16 + 0.02 * Math.sin(f / 8 + i)} />
      <rect x={x - 8} y="980" width="16" height="560" fill="#2a2a2e" stroke={INK} strokeWidth="5" />
      <rect x={x - 26} y="950" width="52" height="40" rx="8" fill="#ffd76a" stroke={INK} strokeWidth="5" />
      <ellipse cx={x} cy="1540" rx="200" ry="40" fill={KUNING} opacity="0.2" />
    </g>)}
    <rect width="1080" height="1920" fill="#0a0c18" opacity="0.4" />
    <rect x="0" y="900" width="1080" height="700" fill={KUNING} opacity="0.04" />
  </>);
};
export default GedungLuar;
