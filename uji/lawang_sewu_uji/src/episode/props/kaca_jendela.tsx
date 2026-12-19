import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kaca jendela lengkung berdebu di depan sosok (cocok dengan latar lawang_luar varian jendela_kaca):
// palang kayu, kilap miring, debu & tirai tipis di sisi. Pasang x 540, y 1920, z besar.
const KacaJendela: React.FC<AssetProps> = ({frame}) => {
  const sway = Math.sin(frame / 40) * 10;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <defs>
        <clipPath id="kjc"><path d="M140 1560 V700 A400 400 0 0 1 940 700 V1560 Z" /></clipPath>
      </defs>
      <g clipPath="url(#kjc)">
        <rect width="1080" height="1920" fill="#9fb6c0" opacity="0.13" />
        <path d={`M140 300 Q${230 + sway} 900 ${190 + sway} 1560 L140 1560 Z`} fill="#c9c2b0" opacity="0.35" />
        <path d={`M940 300 Q${850 - sway} 900 ${890 - sway} 1560 L940 1560 Z`} fill="#c9c2b0" opacity="0.35" />
        <path d="M200 300 L420 300 L140 900 L140 600 Z" fill="#fff" opacity="0.07" />
        {Array.from({length: 40}, (_, i) => <circle key={i} cx={160 + (i * 173) % 760} cy={340 + (i * 251) % 1200} r={3 + (i % 4)} fill="#d8d0bc" opacity="0.18" />)}
      </g>
      <line x1="540" y1="300" x2="540" y2="1560" stroke="#2a1d14" strokeWidth="22" />
      <line x1="140" y1="1050" x2="940" y2="1050" stroke="#2a1d14" strokeWidth="22" />
      <path d="M140 1560 V700 A400 400 0 0 1 940 700 V1560" fill="none" stroke="#070a0f" strokeWidth="20" />
    </svg>
  );
};
export default KacaJendela;
