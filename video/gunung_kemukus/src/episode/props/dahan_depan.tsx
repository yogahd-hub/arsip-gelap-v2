import React from 'react';
import type {AssetProps} from '../../engine/types';

// Dahan rendah beringin di latar depan (1080x1920): dahan melintang miring atas + akar gantung + daun, bergoyang. Untuk "DARI BALIK dahan rendah".
const Dahan: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <g transform={`rotate(${Math.sin(f / 22) * 1.5} -100 500)`}>
      <path d="M-100 380 Q400 420 1180 640 L1180 720 Q400 520 -100 480 Z" fill="#1e1610" stroke="#050403" strokeWidth="8" />
      {Array.from({length: 16}, (_, i) => <ellipse key={i} cx={60 + i * 70} cy={400 + i * 18 + (i % 2) * 40} rx="70" ry="40" fill={i % 2 ? '#0e1a12' : '#1e3424'} />)}
      {Array.from({length: 9}, (_, i) => <path key={'a' + i} d={`M${120 + i * 110} ${430 + i * 22} q${Math.sin(f / 18 + i) * 18} 300 ${Math.sin(f / 14 + i) * 26} ${500 + (i % 3) * 160}`} stroke="#2a2018" strokeWidth={6} fill="none" />)}
    </g>
    <path d="M-40 1920 Q40 1500 140 1300 L260 1320 Q180 1600 200 1920 Z" fill="#1e1610" stroke="#050403" strokeWidth="8" />
  </svg>
);
export default Dahan;
