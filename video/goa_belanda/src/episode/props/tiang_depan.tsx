import React from 'react';
import type {AssetProps} from '../../engine/types';

// Tiang beton persegi tebal di latar depan kiri (1080x1920) dekat pintu masuk goa, berlumut & retak; sosok membungkuk di baliknya. Cahaya luar menyapu tepi.
const Tiang: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <defs><pattern id="td-bn" width="120" height="80" patternUnits="userSpaceOnUse"><rect width="120" height="80" fill="#6e6e68" /><circle cx="30" cy="20" r="4" fill="#46463f" opacity="0.5" /><circle cx="90" cy="56" r="6" fill="#8c8c84" opacity="0.4" /></pattern></defs>
    <rect x="-20" y="0" width="440" height="1920" fill="url(#td-bn)" stroke="#040404" strokeWidth="10" />
    <rect x="-20" y="0" width="440" height="1920" fill="#000" opacity="0.3" />
    <rect x="380" y="0" width="40" height="1920" fill="#f4e8c8" opacity={0.18 + 0.04 * Math.sin(f / 9)} />
    <path d="M140 300 L180 520 L130 700 L200 900" stroke="#262622" strokeWidth="8" fill="none" />
    {Array.from({length: 5}, (_, i) => <ellipse key={i} cx={80 + (i * 77) % 300} cy={1300 + i * 110} rx="70" ry="30" fill="#3a5230" opacity="0.6" />)}
  </svg>
);
export default Tiang;
