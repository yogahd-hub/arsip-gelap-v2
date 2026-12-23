import React from 'react';
import type {AssetProps} from '../../engine/types';

// Batu karang besar berlumut di latar depan (1080x1920): menutup bagian bawah sosok di belakangnya; percikan ombak & tetes air bergerak.
const Batu: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <defs><pattern id="bd-lm" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="60" height="60" fill="#2a2e26" /><circle cx="14" cy="18" r="11" fill="#3a5a30" /><circle cx="44" cy="40" r="13" fill="#2e4a2a" /></pattern></defs>
    <path d="M-40 1920 L-40 1180 Q120 1060 300 1100 Q420 1040 560 1080 Q720 1020 860 1100 Q1000 1080 1120 1180 L1120 1920 Z" fill="url(#bd-lm)" stroke="#040504" strokeWidth="9" />
    <path d="M-40 1300 Q300 1240 560 1280 Q820 1240 1120 1320" stroke="#0e100c" strokeWidth="12" fill="none" />
    <path d="M120 1140 Q300 1110 420 1130" stroke="#7a8a78" strokeWidth="8" fill="none" opacity="0.6" />
    {Array.from({length: 12}, (_, i) => { const p = ((f / 22) + i / 12) % 1; return <circle key={i} cx={80 + (i * 91) % 920} cy={1080 - Math.sin(p * Math.PI) * 140} r={6 + (i % 3) * 3} fill="#cfdce4" opacity={0.6 * Math.sin(p * Math.PI)} />; })}
  </svg>
);
export default Batu;
