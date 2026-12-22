import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pagar besi balkon di latar depan (1080x1920): pegangan atas y≈1050, jeruji renggang, ujung tentakel patung menjuntai di sisi kanan.
const Pagar: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <rect x="0" y="1040" width="1080" height="44" fill="#1a1c22" stroke="#4a4e5a" strokeWidth="5" />
    <rect x="0" y="1880" width="1080" height="40" fill="#1a1c22" />
    {Array.from({length: 9}, (_, i) => <g key={i}><rect x={30 + i * 130} y="1080" width="22" height="820" fill="#1a1c22" stroke="#3a3e4a" strokeWidth="3" />{i % 2 === 0 && <circle cx={41 + i * 130} cy="1480" r="30" fill="none" stroke="#2a2c34" strokeWidth="8" />}</g>)}
    <path d={`M1120 600 Q960 ${800 + Math.sin(f / 40) * 5} 1000 1200 Q1030 1400 980 1600`} stroke="#0c0c10" strokeWidth="80" strokeLinecap="round" fill="none" />
  </svg>
);
export default Pagar;
