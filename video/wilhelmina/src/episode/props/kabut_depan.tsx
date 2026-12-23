import React from 'react';
import type {AssetProps} from '../../engine/types';

// Kabut lembap tebal di latar depan lorong (1080x1920): lapisan kabut putih-abu bergerak menyamping & bergelombang, menutup kaki sosok di belakangnya.
const Kabut: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <defs><filter id="kd-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30" /></filter></defs>
    <g filter="url(#kd-bl)">
      {[0, 1, 2, 3].map((i) => <ellipse key={i} cx={(((f * (0.8 + i * 0.3)) + i * 420) % 1700) - 300} cy={1480 + i * 110} rx="560" ry={110 + (i % 2) * 40} fill="#cfd2cc" opacity={0.32 - i * 0.03} />)}
      <ellipse cx={540 + Math.sin(f / 30) * 200} cy="1300" rx="700" ry="90" fill="#cfd2cc" opacity="0.18" />
    </g>
  </svg>
);
export default Kabut;
