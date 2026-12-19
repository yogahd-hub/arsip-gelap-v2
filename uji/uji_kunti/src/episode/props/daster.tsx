import React from 'react';
import type {AssetProps} from '../../engine/types';

// Daster putih panjang dijepit di tali jemuran. Atas-tengah SVG = tali (pakai pivot top + anim swing).
const INK = '#0b0f0d';
const Daster: React.FC<AssetProps> = ({frame}) => {
  const f = Math.sin(frame / 9) * 14;
  return (
    <svg width={300} height={470} viewBox="0 0 300 470" style={{overflow: 'visible'}}>
      <rect x="105" y="0" width="16" height="40" rx="4" fill="#8a7a5a" stroke={INK} strokeWidth="5" />
      <rect x="180" y="0" width="16" height="40" rx="4" fill="#8a7a5a" stroke={INK} strokeWidth="5" />
      <path d={`M80 24 L220 24 L265 100 L232 120 L226 170 Q240 320 ${262 + f} 460 L${200 + f * 0.5} 440 L${150 + f * 0.3} 466 L${100 + f * 0.5} 440 L${38 + f} 460 Q60 320 74 170 L68 120 L35 100 Z`}
        fill="#e6e3d3" stroke={INK} strokeWidth="9" strokeLinejoin="round" />
      <path d="M118 24 Q150 70 182 24" fill="none" stroke={INK} strokeWidth="6" />
      <path d={`M110 180 Q105 320 ${95 + f * 0.6} 430 M190 180 Q196 320 ${206 + f * 0.6} 430`} stroke="#b4b19f" strokeWidth="8" fill="none" />
      <path d="M70 200 q30 -10 40 20" stroke="#8a8a70" strokeWidth="5" fill="none" opacity="0.6" />
    </svg>
  );
};
export default Daster;
