import React from 'react';
import type {AssetProps} from '../../engine/types';

// Tiang kayu & meja warung kosong di latar depan (1080x1920) — genderuwo setengah badan di baliknya. Terpal sobek berkibar.
const Tiang: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    {[170, 900].map((x) => <rect key={x} x={x - 30} y="0" width="60" height="1920" fill="#6a4a30" stroke="#050403" strokeWidth="6" />)}
    <rect x="0" y="1300" width="1080" height="70" fill="#4a3424" stroke="#050403" strokeWidth="6" />
    <rect x="60" y="1370" width="960" height="550" fill="#2a1e14" />
    {Array.from({length: 7}, (_, i) => <path key={i} d={`M${60 + i * 140} 1370 V1920`} stroke="#1a120a" strokeWidth="6" />)}
    <path d={`M140 0 Q${300 + Math.sin(f / 7) * 30} ${120 + Math.sin(f / 5) * 20} ${260 + Math.sin(f / 6) * 40} ${300 + Math.sin(f / 8) * 30} L140 200 Z`} fill="#3a4a5a" opacity="0.9" />
  </svg>
);
export default Tiang;
