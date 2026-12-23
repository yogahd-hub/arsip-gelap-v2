import React from 'react';
import type {AssetProps} from '../../engine/types';

// Semak rimbun tepi aspal di latar depan (1080x1920): gumpalan daun lebat menutup bagian bawah, daun bergoyang, terkena sedikit sorot lampu kuning.
const Semak: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    {Array.from({length: 22}, (_, i) => { const x = (i * 97) % 1180 - 50; const y = 1180 + (i % 4) * 90 + Math.sin(f / 14 + i) * 8; return <g key={i}><ellipse cx={x} cy={y} rx={150 + (i % 3) * 30} ry={120 + (i % 2) * 30} fill={['#0e2018', '#16301e', '#0a1810'][i % 3]} stroke="#030504" strokeWidth="6" /><path d={`M${x - 60} ${y - 40} q60 -40 120 0`} stroke="#5a6a3a" strokeWidth="5" fill="none" opacity="0.5" /></g>; })}
    <rect x="0" y="1500" width="1080" height="420" fill="#0a1810" />
    <ellipse cx="900" cy="1300" rx="260" ry="120" fill="#ffe6a0" opacity={0.08 + 0.03 * Math.sin(f / 3)} />
  </svg>
);
export default Semak;
