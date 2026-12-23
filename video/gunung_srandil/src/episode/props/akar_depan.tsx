import React from 'react';
import type {AssetProps} from '../../engine/types';

// Tirai akar gantung beringin di latar depan (1080x1920): akar tebal-tipis menjuntai dari atas, bergoyang angin laut, celah di tengah.
const Akar: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <path d="M-40 0 H1120 V120 Q540 220 -40 120 Z" fill="#0e1a10" />
    {Array.from({length: 26}, (_, i) => { const x = i < 13 ? 10 + i * 30 : 700 + (i - 13) * 30; const w = 4 + (i % 4) * 4; const len = 1300 + (i % 5) * 140; return <path key={i} d={`M${x} 80 Q${x + Math.sin(f / 20 + i) * 30} ${len / 2} ${x + Math.sin(f / 15 + i * 1.3) * 46} ${len}`} stroke={i % 3 ? '#3a2c20' : '#5a4632'} strokeWidth={w} fill="none" strokeLinecap="round" />; })}
    {Array.from({length: 4}, (_, i) => { const x = 420 + i * 70; return <path key={'t' + i} d={`M${x} 80 Q${x + Math.sin(f / 18 + i) * 24} 300 ${x + Math.sin(f / 14 + i) * 30} ${380 + i * 40}`} stroke="#3a2c20" strokeWidth="5" fill="none" />; })}
  </svg>
);
export default Akar;
