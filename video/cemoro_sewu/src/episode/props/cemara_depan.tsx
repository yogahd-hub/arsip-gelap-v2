import React from 'react';
import type {AssetProps} from '../../engine/types';

// Batang cemara besar di latar depan kiri (1080x1920) + ranting menjuntai yang bergoyang, untuk "DARI BALIK batang cemara".
const Cemara: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <rect x="-40" y="0" width="300" height="1920" fill="#2e241a" stroke="#050403" strokeWidth="10" />
    <rect x="160" y="0" width="100" height="1920" fill="#1a140e" />
    {Array.from({length: 14}, (_, i) => <path key={i} d={`M-20 ${80 + i * 140} q120 -20 270 0`} stroke="#1a140e" strokeWidth="8" fill="none" />)}
    <g transform={`rotate(${Math.sin(f / 16) * 3} 250 200)`}>
      <path d="M250 200 Q600 160 900 260" stroke="#2e241a" strokeWidth="24" fill="none" />
      {Array.from({length: 12}, (_, i) => <g key={i}>{Array.from({length: 5}, (_, j) => <path key={j} d={`M${300 + i * 52} ${190 + i * 5} l${Math.cos(j * 0.8 - 2.2) * 70} ${Math.sin(j * 0.8 - 2.2) * 70 + 60}`} stroke={j % 2 ? '#2a5034' : '#16301e'} strokeWidth="7" />)}</g>)}
    </g>
  </svg>
);
export default Cemara;
