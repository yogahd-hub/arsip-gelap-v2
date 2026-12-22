import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pengunjung (aku) berjongkok mengikat tali sepatu, siluet seragam sekolah + tas (560x900). BERGERAK: tangan menarik tali, napas, lalu kepala mendongak menoleh.
const Pengunjung: React.FC<AssetProps> = ({frame: f, durationInFrames: D}) => {
  const T = f / Math.max(1, D); const tug = Math.sin(f / 4) * 8; const look = T > 0.6 ? -18 * Math.min(1, (T - 0.6) * 4) : 0; const br = Math.sin(f / 14) * 4;
  return (
    <svg width={560} height={900} viewBox="0 0 560 900">
      <path d="M120 880 L200 640 L300 640 L260 880 Z" fill="#2a3444" stroke="#0a0a0c" strokeWidth="6" />
      <path d="M300 880 Q420 860 440 760 L360 640 L300 650 Z" fill="#2a3444" stroke="#0a0a0c" strokeWidth="6" />
      <path d="M100 880 H280 M400 880 h90" stroke="#e8e4dc" strokeWidth="30" strokeLinecap="round" />
      <g transform={`translate(0 ${br})`}>
        <path d="M180 660 Q140 480 250 380 Q340 360 380 450 L380 660 Z" fill="#e8e6e0" stroke="#0a0a0c" strokeWidth="6" />
        <rect x="320" y="400" width="140" height="200" rx="30" fill="#3a5a8a" stroke="#0a0a0c" strokeWidth="6" />
        <path d={`M240 500 Q200 700 ${250 + tug} 840`} stroke="#e8e6e0" strokeWidth="44" strokeLinecap="round" fill="none" />
        <path d={`M330 520 Q380 700 ${330 - tug} 850`} stroke="#e8e6e0" strokeWidth="44" strokeLinecap="round" fill="none" />
        <circle cx={250 + tug} cy="850" r="22" fill="#c08a5a" /><circle cx={330 - tug} cy="860" r="22" fill="#c08a5a" />
        <g transform={`rotate(${look} 280 360)`}>
          <circle cx="280" cy="300" r="70" fill="#c08a5a" stroke="#0a0a0c" strokeWidth="6" />
          <path d="M210 290 Q280 200 350 290 Q340 250 280 240 Q220 250 210 290 Z" fill="#141414" />
        </g>
      </g>
    </svg>
  );
};
export default Pengunjung;
