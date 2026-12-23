import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pagar pembatas jalur di latar depan (1080x1920): pagar besi hijau kusam berjeruji vertikal & palang, sedikit bergetar; sosok di rel terlihat di baliknya.
const Pagar: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    {[1180, 1620].map((y) => <rect key={y} x="-20" y={y} width="1120" height="34" fill="#2e4a36" stroke="#040505" strokeWidth="6" />)}
    {Array.from({length: 10}, (_, i) => <rect key={i} x={20 + i * 116} y="1120" width="22" height="820" fill="#3a5a44" stroke="#040505" strokeWidth="5" />)}
    {Array.from({length: 10}, (_, i) => <path key={'k' + i} d={`M${20 + i * 116} ${1200 + (i % 3) * 120} h22`} stroke="#7a4a2a" strokeWidth="10" opacity="0.6" />)}
    <rect x="-20" y="1700" width="1120" height="240" fill="#1a1a18" />
    <ellipse cx={540 + Math.sin(f / 30) * 40} cy="1400" rx="420" ry="200" fill="#ffe29a" opacity="0.05" />
  </svg>
);
export default Pagar;
