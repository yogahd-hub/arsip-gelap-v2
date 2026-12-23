import React from 'react';
import type {AssetProps} from '../../engine/types';

// Langit malam dilihat dari bawah (low angle): biru tua ke hitam, dahan pohon gelap masuk dari sudut,
// cahaya kuning samar dari lampu taman di bawah.
const LangitBawah: React.FC<AssetProps> = ({frame}) => {
  const sw = Math.sin(frame / 30) * 10;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <defs>
        <linearGradient id="lb-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#03040a" />
          <stop offset="0.7" stopColor="#141a36" />
          <stop offset="1" stopColor="#3a3020" />
        </linearGradient>
      </defs>
      <rect width="1080" height="1920" fill="url(#lb-sky)" />
      {[[120, 300], [900, 180], [700, 420], [300, 600], [980, 700]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="4" fill="#d8e0ff" opacity={0.4 + 0.3 * Math.sin(frame / 10 + i)} />)}
      <g transform={`translate(${sw} 0)`}>
        <path d="M-40 0 Q200 120 160 320 Q300 260 380 120 M-40 420 Q120 380 220 300" stroke="#06080a" strokeWidth="40" fill="none" strokeLinecap="round" />
        <path d="M-40 -40 H420 Q380 140 200 160 Q80 260 -40 220 Z" fill="#0a120c" />
      </g>
      <g transform={`translate(${-sw} 0)`}>
        <path d="M1120 100 Q860 220 900 420 M1120 500 Q980 460 880 380" stroke="#06080a" strokeWidth="40" fill="none" strokeLinecap="round" />
        <path d="M1120 -40 H700 Q760 160 900 180 Q1000 260 1120 240 Z" fill="#0a120c" />
      </g>
      <ellipse cx="540" cy="1920" rx="700" ry="260" fill="#ffcf5a" opacity="0.15" />
    </svg>
  );
};
export default LangitBawah;
