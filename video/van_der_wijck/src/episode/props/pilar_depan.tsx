import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pilar bata besar di latar depan kiri (1080x1920) untuk "di balik pilar dekat tangga".
const Pilar: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <defs><pattern id="pp" width="96" height="44" patternUnits="userSpaceOnUse"><rect width="96" height="44" fill="#2e1812" /><rect x="2" y="2" width="44" height="18" fill="#7a3a2c" /><rect x="50" y="2" width="44" height="18" fill="#6e3428" /><rect x="-22" y="24" width="44" height="18" fill="#843f30" /><rect x="26" y="24" width="44" height="18" fill="#7a3a2c" /><rect x="74" y="24" width="44" height="18" fill="#6a3226" /></pattern></defs>
    <rect x="-20" y="0" width="400" height="1920" fill="url(#pp)" stroke="#060404" strokeWidth="8" />
    <rect x="280" y="0" width="100" height="1920" fill="#000" opacity="0.45" />
    <rect x="-20" y="0" width="400" height="1920" fill="#000" opacity={0.35 + 0.04 * Math.sin(f / 12)} />
    <ellipse cx="160" cy="1300" rx="120" ry="70" fill="#3a5a2a" opacity="0.7" />
  </svg>
);
export default Pilar;
