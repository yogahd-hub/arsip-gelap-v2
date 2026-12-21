import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pintu besi penghubung antar gerbong di latar depan, kaca kecil di tengah (lubang x300-780 y470-1110). Bergetar halus (pose diam = tidak).
const INK = '#04060a';
const Pintu: React.FC<AssetProps> = ({frame: f, pose}) => {
  const sh = pose === 'diam' ? 0 : 3;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <g transform={`translate(${Math.sin(f * 2.1) * sh} ${Math.cos(f * 1.7) * sh * 0.5})`}>
        <path d="M-20 -20 H1100 V1940 H-20 Z M300 520 Q300 470 350 470 H730 Q780 470 780 520 V1060 Q780 1110 730 1110 H350 Q300 1110 300 1060 Z" fillRule="evenodd" fill="#3c4a5e" stroke={INK} strokeWidth="10" />
        <rect x="150" y="160" width="780" height="1760" fill="none" stroke="#2a3446" strokeWidth="16" />
        {Array.from({length: 10}, (_, i) => <circle key={i} cx={180 + (i % 2) * 720} cy={240 + Math.floor(i / 2) * 340} r="12" fill="#6a7a90" />)}
        <rect x="760" y="1230" width="60" height="220" rx="22" fill="#7a8aa0" stroke={INK} strokeWidth="8" />
        <rect x="210" y="1500" width="660" height="40" fill="#2a3446" />
        <path d="M330 500 L460 500 L340 760 Z" fill="#fff" opacity="0.07" />
        <path d="M300 520 Q300 470 350 470 H730 Q780 470 780 520 V1060 Q780 1110 730 1110 H350 Q300 1110 300 1060 Z" fill="#9ab0c8" opacity="0.06" />
      </g>
    </svg>
  );
};
export default Pintu;
