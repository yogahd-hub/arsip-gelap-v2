import React from 'react';
import type {AssetProps} from '../../engine/types';

// Jeruji besi berkarat sel penjara di latar depan (1080x1920), untuk shot "DARI BALIK jeruji besi". Tetesan air turun di batang.
const Jeruji: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <rect x="0" y="180" width="1080" height="44" fill="#5a3a28" stroke="#050505" strokeWidth="8" />
    <rect x="0" y="1380" width="1080" height="44" fill="#5a3a28" stroke="#050505" strokeWidth="8" />
    {[90, 290, 790, 990].map((x, i) => <g key={x}>
      <rect x={x - 22} y="0" width="44" height="1920" fill="#6a4630" stroke="#050505" strokeWidth="7" />
      <rect x={x + 6} y="0" width="10" height="1920" fill="#3a2418" />
      {Array.from({length: 7}, (_, j) => <ellipse key={j} cx={x + Math.sin(j + i) * 10} cy={j * 280 + 100} rx="20" ry="12" fill="#9a5424" opacity="0.8" />)}
      <circle cx={x - 8} cy={((f * 4 + i * 400) % 1920)} r="6" fill="#a8c0c8" opacity="0.7" />
    </g>)}
  </svg>
);
export default Jeruji;
