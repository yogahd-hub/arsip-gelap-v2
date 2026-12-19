import React from 'react';
import type {AssetProps} from '../../engine/types';

// Siluet perempuan berambut panjang (sosok kuntilanak) melintas pelan di balik jendela gelap lantai 2.
// Dipasang di tengah bawah jendela (x 560, y 940 pada latar rumah_darmo varian jendela). Terpotong di bingkai.
const BayanganJendela: React.FC<AssetProps> = ({frame}) => {
  const t = frame / 30;
  const dx = Math.sin(t * 0.5) * 50; // melintas pelan kiri-kanan
  const glow = 0.6 + 0.4 * Math.sin(t * 4);
  return (
    <svg width={240} height={420} viewBox="0 0 240 420">
      <defs><clipPath id="bjc"><rect x="0" y="0" width="240" height="420" /></clipPath></defs>
      <g clipPath="url(#bjc)" transform={`translate(${dx} 0)`}>
        <path d="M60 420 Q50 260 80 170 Q90 70 120 60 Q150 70 160 170 Q190 260 180 420 Z" fill="#040405" />
        <ellipse cx="120" cy="120" rx="42" ry="54" fill="#060607" />
        <path d="M78 110 Q70 260 60 420 M162 110 Q172 260 182 420" stroke="#020203" strokeWidth="26" fill="none" />
        <circle cx="106" cy="122" r="4" fill="#ff3a22" opacity={glow} />
        <circle cx="134" cy="122" r="4" fill="#ff3a22" opacity={glow} />
      </g>
    </svg>
  );
};
export default BayanganJendela;
