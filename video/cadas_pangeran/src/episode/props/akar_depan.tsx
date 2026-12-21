import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#040404';
// Akar pohon tua yang tebal dan berbelit di depan kamera (bagian bawah layar), menutupi badan bawah sosok di belakangnya.
const AkarDepan: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    {[[-80, 1100, 600, 1500, 1120, 1300], [-40, 1600, 400, 1250, 1100, 1600], [300, 1920, 520, 1350, 820, 1920], [-40, 1400, 700, 1600, 1120, 1450]].map(([x1, y1, cx, cy, x2, y2], i) => (
      <g key={i}>
        <path d={`M${x1} ${y1} Q${cx} ${cy} ${x2} ${y2}`} stroke={i % 2 ? '#1a120c' : '#24180e'} strokeWidth={110 - i * 15} fill="none" strokeLinecap="round" />
        <path d={`M${x1} ${y1} Q${cx} ${cy} ${x2} ${y2}`} stroke={INK} strokeWidth={122 - i * 15} fill="none" strokeLinecap="round" opacity="0.25" />
        <path d={`M${x1 + 40} ${y1 - 20} Q${cx} ${cy - 30} ${x2 - 40} ${y2 - 20}`} stroke="#3a2a1a" strokeWidth="8" fill="none" opacity="0.6" />
      </g>
    ))}
    <rect y="1700" width="1080" height="220" fill="#0a0806" />
  </svg>
);
export default AkarDepan;
