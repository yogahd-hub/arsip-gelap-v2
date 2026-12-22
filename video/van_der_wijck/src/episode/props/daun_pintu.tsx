import React from 'react';
import type {AssetProps} from '../../engine/types';

// Daun pintu kayu tua setengah terbuka di latar depan kiri (1080x1920), berayun pelan; engsel berkarat.
const Pintu: React.FC<AssetProps> = ({frame: f}) => {
  const w = 380 + Math.sin(f / 18) * 30;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <path d={`M0 0 L${w} 120 L${w} 1860 L0 1920 Z`} fill="#3a2a1e" stroke="#0a0604" strokeWidth="10" />
      {Array.from({length: 6}, (_, i) => <path key={i} d={`M${(i + 1) * w / 7} ${20 * (i + 1) / 7 + 10} V${1900}`} stroke="#241810" strokeWidth="6" />)}
      {[400, 1500].map((y) => <rect key={y} x="0" y={y} width={w * 0.6} height="40" fill="#2a1e14" />)}
      <circle cx={w - 50} cy="980" r="22" fill="#141418" />
      <rect x="0" y="0" width={w} height="1920" fill="#000" opacity="0.3" />
    </svg>
  );
};
export default Pintu;
