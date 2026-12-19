import React from 'react';
import type {AssetProps} from '../../engine/types';

// Mengintip menembus celah pagar besi berkarat (jeruji besar di depan, celah di tengah) ke pintu utama kayu
// lapuk setengah terbuka di beranda, gelap pekat di dalam. Pintu bergerak sedikit.
const INK = '#08090b';
const PagarPintu: React.FC<AssetProps> = ({frame}) => {
  const t = frame / 30;
  const door = 8 + Math.sin(t * 0.8) * 3; // derajat terbuka
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#0b1013" />
      {/* beranda: dinding & lantai */}
      <rect x="140" y="420" width="800" height="900" fill="#4c4a42" stroke={INK} strokeWidth="12" />
      <path d="M140 1320 L940 1320 L1080 1700 L0 1700 Z" fill="#2e2d29" stroke={INK} strokeWidth="10" />
      {[0, 1, 2, 3].map((i) => <line key={i} x1={140 + i * 270} y1="1320" x2={i * 360} y2="1700" stroke="#1d1c19" strokeWidth="5" />)}
      {/* kusen + pintu kayu setengah terbuka */}
      <rect x="380" y="560" width="320" height="760" fill="#030303" stroke={INK} strokeWidth="14" />
      <g transform={`translate(380 560) skewY(${door * 0.4}) scale(${1 - door / 60} 1)`}>
        <rect x="0" y="0" width="200" height="760" fill="#4a2e1c" stroke={INK} strokeWidth="10" />
        <rect x="30" y="40" width="140" height="300" fill="#3a2415" stroke={INK} strokeWidth="6" />
        <rect x="30" y="400" width="140" height="300" fill="#3a2415" stroke={INK} strokeWidth="6" />
        <path d="M60 80 l20 200 M120 450 l-10 220" stroke="#2a180e" strokeWidth="5" />
        <circle cx="180" cy="400" r="10" fill="#7a5a2a" stroke={INK} strokeWidth="4" />
      </g>
      <path d="M140 420 q80 160 20 360 M940 440 q-70 180 -10 420" stroke="#2c3b27" strokeWidth="36" fill="none" />
      {/* ilalang halaman */}
      {Array.from({length: 30}, (_, i) => <path key={i} d={`M${i * 37} 1760 q${Math.sin(t + i) * 10} -100 ${(i % 2 ? 20 : -20)} -200`} stroke="#18241a" strokeWidth="9" fill="none" />)}
      {/* jeruji pagar besar di depan, celah di tengah */}
      {[30, 170, 300, 780, 910, 1050].map((x, i) => (
        <g key={i}>
          <rect x={x - 26} y="-20" width="52" height="1960" fill="#3a2418" stroke={INK} strokeWidth="10" />
          <path d={`M${x - 10} ${300 + i * 90} q14 30 4 70 M${x + 6} ${900 + i * 50} q-12 40 2 80`} stroke="#7a3f22" strokeWidth="8" fill="none" />
        </g>
      ))}
      <rect x="-20" y="1460" width="400" height="44" fill="#3a2418" stroke={INK} strokeWidth="10" />
      <rect x="700" y="1460" width="400" height="44" fill="#3a2418" stroke={INK} strokeWidth="10" />
      <rect x="-20" y="230" width="400" height="44" fill="#3a2418" stroke={INK} strokeWidth="10" />
      <rect x="700" y="230" width="400" height="44" fill="#3a2418" stroke={INK} strokeWidth="10" />
      <path d="M1080 0 L1080 700 L600 1920 L1080 1920 Z" fill="#ffb347" opacity="0.06" />
    </svg>
  );
};
export default PagarPintu;
