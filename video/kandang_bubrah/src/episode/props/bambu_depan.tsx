import React from 'react';
import type {AssetProps} from '../../engine/types';

// Tiang & palang perancah bambu di latar depan (1080x1920) untuk "DARI BALIK celah bambu"; tali rafia berayun.
const Bambu: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    {[150, 930, 40].map((x, i) => <g key={x}><rect x={x - (i < 2 ? 34 : 46)} y="0" width={i < 2 ? 68 : 92} height="1920" fill={i < 2 ? '#b09a5a' : '#7a6a3a'} stroke="#060504" strokeWidth="6" />{Array.from({length: 6}, (_, j) => <rect key={j} x={x - (i < 2 ? 38 : 50)} y={j * 330 + 140} width={i < 2 ? 76 : 100} height="14" fill="#6a5a30" />)}</g>)}
    <rect x="0" y="1320" width="1080" height="44" fill="#9a8448" stroke="#060504" strokeWidth="6" transform="rotate(-3 540 1340)" />
    <path d="M0 520 L1080 470" stroke="#9a8448" strokeWidth="30" />
    <path d={`M150 560 q${40 + Math.sin(f / 9) * 20} 80 10 ${160 + Math.sin(f / 7) * 10}`} stroke="#c84a3a" strokeWidth="6" fill="none" />
  </svg>
);
export default Bambu;
