import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#050505';
// Pintu jeruji besi sel tua di depan kamera (layar penuh): batang besi tebal berkarat dengan dua palang melintang.
const JerujiDepan: React.FC<AssetProps> = () => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    {Array.from({length: 7}, (_, i) => <g key={i}>
      <rect x={40 + i * 170 - 16} y="-20" width="32" height="1960" fill="#3a3a3e" stroke={INK} strokeWidth="5" />
      <rect x={40 + i * 170 - 10} y="-20" width="8" height="1960" fill="#6a6a70" opacity="0.6" />
      {[300, 1100].map((y) => <ellipse key={y} cx={40 + i * 170} cy={y + i * 30} rx="18" ry="30" fill="#8a4a22" opacity="0.7" />)}
    </g>)}
    {[420, 1500].map((y) => <rect key={y} x="-20" y={y} width="1120" height="40" fill="#3a3a3e" stroke={INK} strokeWidth="6" />)}
  </svg>
);
export default JerujiDepan;
