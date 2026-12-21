import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pengunjung (aku) — siluet gelap berdiri sendirian memegang ponsel menyala, 520x1300. BERGERAK: napas naik-turun,
// kepala menoleh pelan kiri-kanan, ponsel diangkat memotret, cahaya layar berkedip menerangi wajah.
const INK = '#030404';
const Pengunjung: React.FC<AssetProps> = ({frame: f}) => {
  const br = Math.sin(f / 14) * 6; const look = Math.sin(f / 35) * 14; const lift = Math.sin(f / 40) * 30;
  const glow = 0.5 + 0.15 * Math.sin(f / 3) + (Math.floor(f / 45) % 4 === 0 && f % 45 < 3 ? 0.4 : 0);
  return (
    <svg width={520} height={1300} viewBox="0 0 520 1300">
      <path d="M210 840 L200 1290 H250 L262 860 Z M310 840 L320 1290 H270 L258 860 Z" fill="#3a4250" stroke={INK} strokeWidth="5" />
      <g transform={`translate(0 ${br * 0.3})`}>
        <path d="M160 470 Q150 380 260 360 Q370 380 360 470 L370 860 H150 Z" fill="#4a5a72" stroke={INK} strokeWidth="6" />
        <path d="M170 360 Q140 300 260 300 Q380 300 350 360" fill="#3a4a62" />
        <path d={`M170 470 Q140 640 ${220} ${700 - lift}`} stroke="#4a5a72" strokeWidth="44" strokeLinecap="round" fill="none" />
        <path d={`M350 470 Q380 640 ${300} ${700 - lift}`} stroke="#4a5a72" strokeWidth="44" strokeLinecap="round" fill="none" />
        <g transform={`translate(260 ${680 - lift})`}>
          <rect x="-46" y="-80" width="92" height="160" rx="12" fill="#0a0a0c" stroke="#3a3e44" strokeWidth="5" />
          <rect x="-38" y="-70" width="76" height="140" rx="8" fill="#9ac8f0" opacity={glow} />
          <ellipse cx="0" cy="-200" rx="160" ry="240" fill="#9ac8f0" opacity={glow * 0.12} />
        </g>
        <g transform={`rotate(${look} 260 300)`}>
          <ellipse cx="260" cy="230" rx="70" ry="84" fill="#8a6a52" stroke={INK} strokeWidth="6" />
          <path d="M190 210 Q260 130 330 210 Q300 170 260 168 Q220 170 190 210 Z" fill="#0a0a0a" />
          <ellipse cx={260 + look} cy="255" rx="48" ry="40" fill="#9ac8f0" opacity={glow * 0.25} />
        </g>
      </g>
    </svg>
  );
};
export default Pengunjung;
