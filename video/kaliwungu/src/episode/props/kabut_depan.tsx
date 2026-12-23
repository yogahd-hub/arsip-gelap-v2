import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kabut tipis jalur rel di latar depan (1080x1920): lapisan kabut biru-abu mengalir pelan, menutup kaki sosok di belakangnya.
const Kabut: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <defs><filter id="kk-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30" /></filter></defs>
    <g filter="url(#kk-bl)">{[0, 1, 2, 3].map((i) => <ellipse key={i} cx={(((f * (0.7 + i * 0.25)) + i * 420) % 1700) - 300} cy={1440 + i * 110} rx="560" ry={100 + (i % 2) * 40} fill="#aeb8c4" opacity={0.3 - i * 0.03} />)}</g>
  </svg>
);
export default Kabut;
