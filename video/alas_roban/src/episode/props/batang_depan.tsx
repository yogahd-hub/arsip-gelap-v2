import React from 'react';
import type {AssetProps} from '../../engine/types';

// Batang pohon jati besar di latar depan (kiri bingkai), untuk shot "DARI BALIK batang pohon jati". 1080x1920, z tinggi.
const Batang: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <rect x="-40" y="0" width="360" height="1920" fill="#3a322a" stroke="#050505" strokeWidth="10" />
    <rect x="200" y="0" width="120" height="1920" fill="#1e1a16" />
    {Array.from({length: 14}, (_, i) => <path key={i} d={`M-20 ${80 + i * 140} q150 -22 330 0`} stroke="#1e1a16" strokeWidth="8" fill="none" />)}
    {Array.from({length: 6}, (_, i) => <path key={'v' + i} d={`M${20 + i * 45} 0 V1920`} stroke="#2a241e" strokeWidth="5" opacity="0.7" />)}
    <g transform={`rotate(${Math.sin(f / 30) * 3} 300 260)`}>
      <ellipse cx="420" cy="230" rx="200" ry="110" fill="#1e3a1e" stroke="#050505" strokeWidth="6" />
      <path d="M260 230 H600" stroke="#0e1a0e" strokeWidth="5" />
    </g>
  </svg>
);
export default Batang;
