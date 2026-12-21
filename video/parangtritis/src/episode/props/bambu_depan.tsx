import React from 'react';
import type {AssetProps} from '../../engine/types';

// Tiang bambu warung di latar depan (1080x1920): dua tiang kiri-kanan pocong + palang, tali rafia berayun.
const Bambu: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    {[300, 790, 80, 1010].map((x, i) => <g key={x}>
      <rect x={x - (i < 2 ? 34 : 46)} y="0" width={i < 2 ? 68 : 92} height="1920" fill={i < 2 ? '#8a7a42' : '#5a4e2a'} stroke="#060604" strokeWidth="7" />
      {Array.from({length: 7}, (_, j) => <rect key={j} x={x - (i < 2 ? 38 : 50)} y={j * 290 + 120} width={i < 2 ? 76 : 100} height="14" fill="#4a3e1e" />)}
      <rect x={x + (i < 2 ? 10 : 16)} y="0" width="12" height="1920" fill="#a8984e" opacity="0.4" />
    </g>)}
    <rect x="0" y="560" width="1080" height="40" fill="#6a5a30" stroke="#060604" strokeWidth="6" />
    <path d={`M300 600 Q${545 + Math.sin(f / 12) * 40} ${680 + Math.sin(f / 9) * 20} 790 600`} stroke="#3a7a5a" strokeWidth="6" fill="none" />
  </svg>
);
export default Bambu;
