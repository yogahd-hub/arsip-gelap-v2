import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Rimbun dedaunan gelap di latar depan (menutupi sebagian sosok berjongkok), bergoyang pelan.
const DaunDepan: React.FC<AssetProps> = ({frame}) => {
  const leaves = Array.from({length: 16}, (_, i) => {
    const x = 40 + ((i * 137) % 1040), y = 260 + ((i * 89) % 240);
    const r = -60 + ((i * 47) % 120) + Math.sin(frame / 18 + i) * 5;
    const s = 0.8 + (i % 4) * 0.15;
    return {x, y, r, s, c: i % 3 === 0 ? '#0f2116' : i % 3 === 1 ? '#0b1a11' : '#132a1c'};
  });
  return (
    <svg width={1120} height={560} viewBox="0 0 1120 560" style={{overflow: 'visible'}}>
      {leaves.map((l, i) => (
        <g key={i} transform={`translate(${l.x} ${l.y}) rotate(${l.r}) scale(${l.s})`}>
          <path d="M0 0 Q70 -60 200 0 Q70 60 0 0 Z" fill={l.c} stroke={INK} strokeWidth="7" strokeLinejoin="round" />
          <path d="M10 0 H185" stroke="#06100a" strokeWidth="4" />
        </g>
      ))}
      <path d="M-20 560 Q560 420 1140 560 Z" fill="#081109" />
    </svg>
  );
};
export default DaunDepan;
