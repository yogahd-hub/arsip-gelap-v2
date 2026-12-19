import React from 'react';
import type {AssetProps} from '../../engine/types';

// Lapisan kaca jendela berembun di depan segalanya (pakai x 540, y 1920, z besar): kilap miring,
// embun di tepi, tetes air menetes pelan, dan palang jendela tengah.
const KacaEmbun: React.FC<AssetProps> = ({frame}) => {
  const drips = [[180, 0.6], [330, 1.1], [760, 0.8], [900, 1.4], [470, 0.5]];
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <defs>
        <radialGradient id="kefog" cx="0.5" cy="0.45" r="0.65"><stop offset="0.55" stopColor="#cfe0d6" stopOpacity="0" /><stop offset="1" stopColor="#cfe0d6" stopOpacity="0.28" /></radialGradient>
      </defs>
      <rect width="1080" height="1920" fill="url(#kefog)" />
      <path d="M120 0 L320 0 L0 640 L0 240 Z" fill="#ffffff" opacity="0.06" />
      <path d="M880 1920 L1080 1500 L1080 1700 L980 1920 Z" fill="#ffffff" opacity="0.05" />
      {drips.map(([x, sp], i) => {
        const y = ((frame * (sp as number) * 4 + i * 300) % 1900);
        return (
          <g key={i}>
            <line x1={x as number} y1={0} x2={x as number} y2={y} stroke="#e8f2ec" strokeWidth="3" opacity="0.18" />
            <ellipse cx={x as number} cy={y} rx="7" ry="10" fill="#e8f2ec" opacity="0.45" />
          </g>
        );
      })}
      <rect x="850" y="0" width="40" height="1920" fill="#3a2418" stroke="#0a0a0c" strokeWidth="8" />
    </svg>
  );
};
export default KacaEmbun;
