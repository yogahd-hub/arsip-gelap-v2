import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Jalan samping taman malam dari sudut pandang pengendara: aspal lurus menjauh, di kiri deretan pohon besar gelap
// di balik pagar besi taman, di kanan trotoar & lampu jalan. Bayangan tinggi samar berdiri di balik pagar.
const JalanTaman: React.FC<AssetProps> = ({frame, durationInFrames}) => {
  const t = frame / Math.max(1, durationInFrames);
  const drift = (frame * 3) % 200;
  const ghost = Math.max(0, Math.min(0.7, (t - 0.3) * 2));
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <defs>
        <linearGradient id="jt2-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#04050c" /><stop offset="1" stopColor="#161b33" />
        </linearGradient>
      </defs>
      <rect width="1080" height="1920" fill="url(#jt2-sky)" />
      {/* tajuk pohon kiri */}
      <path d="M-40 0 H560 Q600 300 520 620 Q420 760 300 700 Q160 800 -40 760 Z" fill="#0c170f" stroke={INK} strokeWidth="9" />
      {/* batang pohon kiri */}
      {[[60, 3.0], [250, 1.8], [370, 1.2], [450, 0.8]].map(([x, s], i) => (
        <rect key={i} x={x - 26 * s} y={500} width={52 * s} height={600 + 300 * s} fill="#1e140f" stroke={INK} strokeWidth="8" />
      ))}
      {/* bayangan tinggi di balik pagar */}
      <g opacity={ghost}>
        <path d="M300 1060 Q296 860 320 800 Q300 740 330 700 Q360 670 390 700 Q410 740 390 800 Q414 860 410 1060 Z" fill="#05060a" />
      </g>
      {/* aspal */}
      <path d="M180 1920 L500 1050 H620 L1080 1700 V1920 Z" fill="#2a2a32" stroke={INK} strokeWidth="9" />
      <path d="M560 1060 L640 1920" stroke="#d6cb8e" strokeWidth="12" strokeDasharray="80 80" strokeDashoffset={-drift} opacity="0.5" />
      {/* pagar besi taman kiri (perspektif) */}
      {Array.from({length: 16}, (_, i) => {
        const k = i / 15; const x = 480 - 480 * k * k * 1.1; const y1 = 1000 + 260 * k, y2 = 1060 + 600 * k;
        return <line key={i} x1={x} y1={y1} x2={x - 10} y2={y2} stroke="#121216" strokeWidth={4 + 10 * k} />;
      })}
      <path d="M480 1000 Q240 1100 -40 1300" stroke="#121216" strokeWidth="10" fill="none" />
      {/* trotoar & lampu kanan */}
      <path d="M620 1050 L1080 1650 V1560 L680 1050 Z" fill="#4a4844" />
      <rect x="900" y="560" width="16" height="760" fill="#33333b" stroke={INK} strokeWidth="6" />
      <circle cx="880" cy="560" r="110" fill="#ffc94a" opacity="0.18" />
      <rect x="850" y="548" width="60" height="22" rx="6" fill="#ffd76a" stroke={INK} strokeWidth="6" />
    </svg>
  );
};
export default JalanTaman;
