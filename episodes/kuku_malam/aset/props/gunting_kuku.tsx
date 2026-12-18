import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Gunting kuku logam dilihat dari samping-atas: badan dua bilah melengkung, tuas di atas, rantai kecil.
const GuntingKuku: React.FC<AssetProps> = ({frame}) => {
  const glint = 0.5 + 0.5 * Math.sin(frame / 14);
  return (
    <svg width={340} height={170} viewBox="0 0 340 170" style={{overflow: 'visible'}}>
      <ellipse cx="170" cy="160" rx="140" ry="10" fill="#000" opacity="0.35" />
      {/* badan bawah */}
      <path d="M30 120 Q30 95 60 92 L300 92 Q322 100 318 130 Q300 150 60 150 Q30 148 30 120 Z" fill="#9aa1ad" stroke={INK} strokeWidth="8" strokeLinejoin="round" />
      {/* badan atas */}
      <path d="M40 92 Q50 70 80 68 L300 80 Q320 86 318 96 L60 100 Z" fill="#b7bdc8" stroke={INK} strokeWidth="7" strokeLinejoin="round" />
      {/* tuas */}
      <path d="M70 64 Q170 10 300 44 Q312 52 300 60 Q190 36 82 76 Z" fill="#c9ced8" stroke={INK} strokeWidth="7" strokeLinejoin="round" />
      <circle cx="96" cy="74" r="10" fill="#7c8290" stroke={INK} strokeWidth="5" />
      {/* ujung pemotong */}
      <path d="M300 92 L326 104 L300 118" fill="none" stroke={INK} strokeWidth="6" strokeLinejoin="round" />
      {/* lubang rantai + kilap */}
      <circle cx="50" cy="122" r="9" fill="#2a2a30" stroke={INK} strokeWidth="4" />
      <path d="M120 108 H250" stroke="#ffffff" strokeWidth="6" strokeLinecap="round" opacity={0.35 + 0.4 * glint} />
    </svg>
  );
};
export default GuntingKuku;
