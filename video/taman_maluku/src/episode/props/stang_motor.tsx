import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Stang sepeda motor bebek/matik dilihat dari posisi pengendara: batang stang, dua spion bulat,
// panel speedometer bercahaya di tengah, dua tangan bersarung tangan memegang handgrip.
const StangMotor: React.FC<AssetProps> = ({frame}) => {
  const needle = -50 + Math.sin(frame / 14) * 6;
  return (
    <svg width={1000} height={620} viewBox="0 0 1000 620">
      {/* spion */}
      <path d="M190 330 L150 150" stroke="#6a6a74" strokeWidth="16" strokeLinecap="round" />
      <path d="M810 330 L850 150" stroke="#6a6a74" strokeWidth="16" strokeLinecap="round" />
      <ellipse cx="140" cy="110" rx="80" ry="56" fill="#4a4a54" stroke={INK} strokeWidth="9" />
      <ellipse cx="140" cy="110" rx="58" ry="38" fill="#8aa0c8" />
      <ellipse cx="860" cy="110" rx="80" ry="56" fill="#4a4a54" stroke={INK} strokeWidth="9" />
      <ellipse cx="860" cy="110" rx="58" ry="38" fill="#8aa0c8" />
      {/* bodi depan */}
      <path d="M260 620 Q260 380 500 340 Q740 380 740 620 Z" fill="#56607a" stroke={INK} strokeWidth="10" strokeLinejoin="round" />
      {/* batang stang */}
      <path d="M40 400 Q260 330 500 340 Q740 330 960 400" stroke="#8a8a96" strokeWidth="34" fill="none" strokeLinecap="round" />
      <path d="M40 400 Q260 330 500 340 Q740 330 960 400" stroke={INK} strokeWidth="44" fill="none" strokeLinecap="round" opacity="0.25" />
      {/* speedometer */}
      <path d="M380 470 Q380 370 500 370 Q620 370 620 470 Z" fill="#11151c" stroke={INK} strokeWidth="9" />
      <path d="M405 460 Q405 395 500 395 Q595 395 595 460" stroke="#7fd6ff" strokeWidth="6" fill="none" opacity="0.8" />
      <line x1="500" y1="462" x2={500 + Math.cos((needle - 90) * Math.PI / 180) * 70} y2={462 + Math.sin((needle - 90) * Math.PI / 180) * 70} stroke="#ff4a3a" strokeWidth="6" strokeLinecap="round" />
      <circle cx="500" cy="462" r="9" fill="#ff4a3a" />
      {/* tangan kiri & kanan bersarung tangan */}
      <g>
        <rect x="20" y="360" width="190" height="90" rx="40" fill="#4a4a52" stroke={INK} strokeWidth="9" transform="rotate(-12 115 405)" />
        <path d="M60 470 Q20 560 30 620 H200 Q200 520 180 440 Z" fill="#6a7ea0" stroke={INK} strokeWidth="9" strokeLinejoin="round" />
        {[0, 1, 2].map((i) => <path key={i} d={`M${70 + i * 40} 360 Q${80 + i * 40} 330 ${100 + i * 40} 352`} stroke={INK} strokeWidth="6" fill="none" />)}
      </g>
      <g>
        <rect x="790" y="360" width="190" height="90" rx="40" fill="#4a4a52" stroke={INK} strokeWidth="9" transform="rotate(12 885 405)" />
        <path d="M940 470 Q980 560 970 620 H800 Q800 520 820 440 Z" fill="#6a7ea0" stroke={INK} strokeWidth="9" strokeLinejoin="round" />
        {[0, 1, 2].map((i) => <path key={i} d={`M${930 - i * 40} 360 Q${920 - i * 40} 330 ${900 - i * 40} 352`} stroke={INK} strokeWidth="6" fill="none" />)}
      </g>
    </svg>
  );
};
export default StangMotor;
