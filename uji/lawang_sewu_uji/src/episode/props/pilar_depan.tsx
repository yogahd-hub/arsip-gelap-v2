import React from 'react';
import type {AssetProps} from '../../engine/types';

// Pilar beton besar berlumut di latar depan kiri (kamera mengintip dari baliknya). Pasang x≈330, y 1920, z besar.
const PilarDepan: React.FC<AssetProps> = () => (
  <svg width={660} height={1940} viewBox="0 0 660 1940">
    <rect x="0" y="0" width="560" height="1940" fill="#2c3438" stroke="#05080c" strokeWidth="14" />
    <rect x="420" y="0" width="140" height="1940" fill="#3c464b" />
    <path d="M0 1300 q200 -60 560 -20 V1940 H0 Z" fill="#3d5a40" />
    <path d="M480 200 q40 200 -10 500 M500 900 q30 160 -20 300" stroke="#6f8f6a" strokeWidth="26" fill="none" opacity="0.7" />
    <path d="M300 400 l-40 160 l50 120" stroke="#05080c" strokeWidth="8" fill="none" />
  </svg>
);
export default PilarDepan;
