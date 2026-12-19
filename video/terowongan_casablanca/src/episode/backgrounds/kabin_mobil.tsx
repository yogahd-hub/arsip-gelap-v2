import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0e1210';
const NEON = '#6dffb0', KUNING = '#f2e6a6';
const KAFAN = '#d6d0bc', KAFAN_D = '#9a9280';

// Dalam kabin mobil: pose 'kabin' (dasbor, setir, kaca depan menampakkan terowongan gelap berlampu neon hijau)
// | 'spion' (CU spion tengah memantulkan jalan belakang sepi berkabut) | 'spion_pocong' (pantulan spion: pocong duduk di kursi belakang).
const JalanDepan: React.FC<{f: number}> = ({f}) => (
  <g>
    <rect width="1080" height="1920" fill="#030504" />
    <path d="M0 0 H1080 L620 640 H460 Z" fill="#1c201d" />
    <path d="M0 0 L460 640 V700 L0 1100 Z" fill="#2a2e2b" /><path d="M1080 0 L620 640 V700 L1080 1100 Z" fill="#2a2e2b" />
    <path d="M0 1100 L460 700 H620 L1080 1100 Z" fill="#141716" />
    {Array.from({length: 7}, (_, i) => { const k = ((i / 7 + f / 300) % 1); const kk = Math.pow(k, 2); return <g key={i}><rect x={460 - 300 * (1 - kk) - 10} y={640 - 600 * (1 - kk)} width={20 + 120 * (1 - kk)} height={6 + 16 * (1 - kk)} fill={NEON} opacity="0.7" /><rect x={620 + 300 * (1 - kk) - 10 - 120 * (1 - kk)} y={640 - 600 * (1 - kk)} width={20 + 120 * (1 - kk)} height={6 + 16 * (1 - kk)} fill={NEON} opacity="0.7" /></g>; })}
    <path d="M540 1100 L540 700" stroke="#d8dcd8" strokeWidth="8" strokeDasharray="40 40" opacity="0.35" />
  </g>
);
const KabinMobil: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'kabin';
  const T = f / Math.max(1, D);
  if (m === 'kabin') return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <JalanDepan f={f} />
      {/* pilar A dan atap kabin */}
      <path d="M0 0 H1080 V180 Q540 120 0 180 Z" fill="#111" />
      <path d="M0 0 L150 0 L40 1200 L0 1200 Z M1080 0 L930 0 L1040 1200 L1080 1200 Z" fill="#111" stroke={INK} strokeWidth="8" />
      {/* spion tengah kecil */}
      <rect x="430" y="180" width="220" height="80" rx="24" fill="#1a1a1a" stroke={INK} strokeWidth="8" /><rect x="445" y="192" width="190" height="56" rx="18" fill="#0c1410" />
      {/* dasbor */}
      <path d="M0 1150 Q540 1060 1080 1150 V1920 H0 Z" fill="#1a1c1e" stroke={INK} strokeWidth="10" />
      <rect x="380" y="1220" width="320" height="120" rx="20" fill="#0c1a14" stroke={INK} strokeWidth="8" />
      <path d="M420 1300 Q540 1240 660 1300" stroke={NEON} strokeWidth="6" fill="none" opacity="0.8" />
      {/* setir */}
      <circle cx="300" cy="1600" r="300" fill="none" stroke="#202224" strokeWidth="60" />
      <circle cx="300" cy="1600" r="300" fill="none" stroke={INK} strokeWidth="8" />
      <path d="M40 1600 H560 M300 1600 V1900" stroke="#202224" strokeWidth="50" />
      <circle cx="300" cy="1600" r="70" fill="#2a2c2e" stroke={INK} strokeWidth="8" />
      <rect width="1080" height="1920" fill="#000" opacity="0.1" />
    </svg>
  );
  const pocong = m === 'spion_pocong' ? Math.min(1, 0.4 + T * 2) : 0;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#040605" />
      <ellipse cx="540" cy="400" rx="700" ry="300" fill={NEON} opacity="0.08" />
      <rect x="500" y="0" width="80" height="560" fill="#141414" stroke={INK} strokeWidth="8" />
      <rect x="60" y="540" width="960" height="640" rx="90" fill="#151515" stroke={INK} strokeWidth="14" />
      <rect x="90" y="570" width="900" height="580" rx="70" fill="#0a100c" />
      <clipPath id="km-spion"><rect x="90" y="570" width="900" height="580" rx="70" /></clipPath>
      <g clipPath="url(#km-spion)">
        {/* bayangan: jok belakang + kaca belakang ke jalan yang menjauh */}
        <rect x="90" y="570" width="900" height="580" fill="#0c120e" />
        <path d="M260 640 H820 L760 860 H320 Z" fill="#141c18" stroke="#000" strokeWidth="6" />
        <path d="M320 860 L500 700 H580 L760 860 Z" fill="#101412" />
        {Array.from({length: 4}, (_, i) => <rect key={i} x={480 - i * 40} y={720 + i * 30} width={14 + i * 10} height="6" fill={NEON} opacity="0.5" />)}
        <ellipse cx={540 + Math.sin(f / 30) * 40} cy="780" rx="360" ry="60" fill="#c8d0c8" opacity="0.18" />
        <path d="M120 860 Q540 820 960 860 V1150 H120 Z" fill="#1e1a18" stroke="#000" strokeWidth="6" />
        <path d="M140 900 Q300 870 460 900 V1150 H140 Z M620 900 Q780 870 940 900 V1150 H620 Z" fill="#2a2420" />
        {/* pocong duduk di jok belakang */}
        {pocong > 0 && <g opacity={pocong} transform="translate(540 0)">
          <path d="M-120 1150 Q-130 900 -100 820 Q0 780 100 820 Q130 900 120 1150 Z" fill={KAFAN} stroke="#000" strokeWidth="7" />
          <path d="M-80 760 Q-80 640 0 630 Q80 640 80 760 Q80 840 0 856 Q-80 840 -80 760 Z" fill={KAFAN} stroke="#000" strokeWidth="7" />
          <path d="M-52 760 Q-52 680 0 672 Q52 680 52 760 Q52 820 0 832 Q-52 820 -52 760 Z" fill="#8c8a86" stroke="#000" strokeWidth="6" />
          <ellipse cx="-22" cy="752" rx="15" ry="20" fill="#020202" /><ellipse cx="22" cy="752" rx="15" ry="20" fill="#020202" />
          <path d="M-12 806 Q0 800 12 806" stroke="#1a1414" strokeWidth="5" fill="none" />
          <path d="M-30 620 Q-36 580 -8 560 Q0 545 8 560 Q36 580 30 620 Z" fill={KAFAN} stroke="#000" strokeWidth="6" />
          <rect x="-40" y="610" width="80" height="20" rx="8" fill={KAFAN_D} stroke="#000" strokeWidth="5" />
          <rect x="-90" y="860" width="180" height="22" rx="9" fill={KAFAN_D} stroke="#000" strokeWidth="5" />
          {[[-60, 960], [50, 1060]].map(([x, y], i) => <ellipse key={i} cx={x} cy={y} rx="26" ry="14" fill="#8a7a5a" opacity="0.5" />)}
        </g>}
        <path d="M120 640 Q300 590 500 610" stroke="#ffffff" strokeWidth="18" opacity="0.1" fill="none" />
      </g>
    </svg>
  );
};
export default KabinMobil;
