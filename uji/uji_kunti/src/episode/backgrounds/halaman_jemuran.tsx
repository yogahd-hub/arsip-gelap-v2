import React from 'react';
import type {AssetProps} from '../../engine/types';

// Halaman rumah kampung malam, cahaya bulan hijau pucat, tali jemuran bambu.
// pose: dekat (close-up tali jemuran, baju-baju diam; daster = prop terpisah di x≈560, tali y≈560)
//       atas (wide dari atas atap: halaman tanah, jemuran kecil, pohon gelap di pojok)
//       kosong (medium dari samping: baju lengkap kecuali daster, jepitan kosong bergoyang)
const INK = '#0b0f0d';
const Sky: React.FC = () => (
  <>
    <defs>
      <linearGradient id="hjsky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#050c0a" /><stop offset="1" stopColor="#1c3a2e" />
      </linearGradient>
      <radialGradient id="hjmoon"><stop offset="0" stopColor="#e6f7cf" stopOpacity="0.9" /><stop offset="1" stopColor="#9bd49a" stopOpacity="0" /></radialGradient>
    </defs>
    <rect width="1080" height="1920" fill="url(#hjsky)" />
  </>
);

const Shirt: React.FC<{x: number; y: number; c: string; w?: number; frame: number; k: number}> = ({x, y, c, w = 150, frame, k}) => {
  const sw = Math.sin(frame / 45 + k) * 1.2;
  return (
    <g transform={`rotate(${sw} ${x} ${y})`}>
      <path d={`M${x - w / 2} ${y} L${x + w / 2} ${y} L${x + w / 2 + 30} ${y + 60} L${x + w / 2 - 5} ${y + 80} L${x + w / 2 - 10} ${y + w * 1.3}
        L${x - w / 2 + 10} ${y + w * 1.3} L${x - w / 2 + 5} ${y + 80} L${x - w / 2 - 30} ${y + 60} Z`} fill={c} stroke={INK} strokeWidth="8" strokeLinejoin="round" />
      <rect x={x - 22} y={y - 22} width="14" height="34" rx="4" fill="#8a7a5a" stroke={INK} strokeWidth="4" />
      <rect x={x + 8} y={y - 22} width="14" height="34" rx="4" fill="#8a7a5a" stroke={INK} strokeWidth="4" />
    </g>
  );
};

const HalamanJemuran: React.FC<AssetProps> = ({frame, pose = 'dekat'}) => {
  if (pose === 'atas') {
    // dari atas atap: perspektif menunduk, tanah memenuhi layar
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill="#16241d" />
        {/* tepi genteng di bawah (kita berdiri di atap) */}
        <path d="M-40 1640 L1120 1560 L1120 1960 L-40 1960 Z" fill="#3b1e18" stroke={INK} strokeWidth="10" />
        {Array.from({length: 12}, (_, i) => <path key={i} d={`M${i * 100 - 40} ${1636 - i * 7} q50 40 100 -6`} stroke="#22100c" strokeWidth="8" fill="none" />)}
        {/* tanah halaman dengan bayangan */}
        <path d="M0 0 H1080 V1580 L0 1650 Z" fill="#22352a" />
        <ellipse cx="300" cy="700" rx="380" ry="220" fill="#182820" />
        <path d="M120 1300 Q400 1180 760 1320 Q600 1450 260 1450 Z" fill="#1b2c23" />
        {/* jalan setapak */}
        <path d="M640 0 Q560 500 700 900 Q820 1250 760 1600" stroke="#33473a" strokeWidth="90" fill="none" />
        {/* pohon besar gelap di pojok kanan atas (tajuk dari atas) */}
        <circle cx="920" cy="260" r="300" fill="#0a140f" />
        <circle cx="760" cy="140" r="170" fill="#0d1913" />
        <circle cx="1010" cy="480" r="160" fill="#08110c" />
        {/* bayangan panjang tiang dan tali jemuran */}
        <path d="M200 860 L640 1280" stroke="#0f1a14" strokeWidth="26" opacity="0.8" />
        <line x1="260" y1="760" x2="720" y2="1180" stroke="#a7a58f" strokeWidth="5" />
        <rect x="250" y="740" width="18" height="40" fill="#5a4630" stroke={INK} strokeWidth="5" />
        <rect x="712" y="1160" width="18" height="40" fill="#5a4630" stroke={INK} strokeWidth="5" />
        {/* baju kecil dilihat dari atas */}
        {[[330, 824, '#6b4a3a'], [430, 916, '#3a4a6b'], [520, 998, '#e9e6d6'], [610, 1080, '#6b6b3a']].map(([x, y, c], i) => (
          <rect key={i} x={+x - 30} y={+y - 12} width="60" height="24" rx="6" fill={c as string} stroke={INK} strokeWidth="5" transform={`rotate(42 ${x} ${y})`} />
        ))}
        {/* cahaya bulan menyapu */}
        <path d="M0 0 L1080 0 L1080 700 Z" fill="#c8f0b0" opacity="0.05" />
      </svg>
    );
  }

  const lineY = pose === 'kosong' ? 760 : 560;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <Sky />
      <circle cx="840" cy="300" r="260" fill="url(#hjmoon)" />
      <circle cx="840" cy="300" r="92" fill="#e3f4cb" />
      <circle cx="815" cy="285" r="16" fill="#c6dcb0" /><circle cx="866" cy="322" r="11" fill="#c6dcb0" />
      {/* lapis jauh: atap rumah & pohon pisang siluet */}
      <path d="M-20 1180 L180 1000 L380 1180 L560 1040 L760 1180 L1100 1080 V1920 H-20 Z" fill="#0b1712" />
      <path d="M80 1100 Q60 900 120 820 M120 820 q-90 -20 -150 40 M120 820 q80 -60 150 -30" stroke="#091410" strokeWidth="22" fill="none" strokeLinecap="round" />
      {/* tanah */}
      <rect x="0" y="1300" width="1080" height="620" fill="#1d2e24" />
      <path d="M0 1300 Q540 1250 1080 1300" stroke={INK} strokeWidth="8" fill="none" />
      {/* tiang & tali */}
      <rect x="40" y={lineY - 40} width="30" height={1400 - lineY} fill="#5a4630" stroke={INK} strokeWidth="8" />
      <rect x="1010" y={lineY - 40} width="30" height={1400 - lineY} fill="#5a4630" stroke={INK} strokeWidth="8" />
      <path d={`M55 ${lineY - 30} Q540 ${lineY + 20} 1025 ${lineY - 30}`} stroke="#b9b59e" strokeWidth="6" fill="none" />
      {pose === 'dekat' ? (
        <>
          <Shirt x={220} y={lineY - 8} c="#5d4636" frame={0} k={0} w={170} />
          <Shirt x={880} y={lineY - 8} c="#33405a" frame={0} k={1} w={170} />
        </>
      ) : (
        <>
          <Shirt x={190} y={lineY} c="#5d4636" frame={0} k={0} />
          <Shirt x={380} y={lineY + 12} c="#33405a" frame={0} k={1} />
          {/* tempat daster: hanya dua jepitan kosong bergoyang */}
          {[-1, 1].map((d) => (
            <g key={d} transform={`rotate(${Math.sin(frame / 8 + d) * 18} ${560 + d * 26} ${lineY + 16})`}>
              <rect x={553 + d * 26} y={lineY + 10} width="14" height="36" rx="4" fill="#8a7a5a" stroke={INK} strokeWidth="4" />
            </g>
          ))}
          <Shirt x={740} y={lineY + 8} c="#5f5f34" frame={0} k={2} />
          <Shirt x={910} y={lineY - 4} c="#6a2e2e" frame={0} k={3} w={130} />
        </>
      )}
      {/* cahaya bulan miring */}
      <path d="M1080 0 L1080 900 L300 1920 L0 1920 L0 1700 Z" fill="#c8f0b0" opacity="0.035" />
    </svg>
  );
};
export default HalamanJemuran;
