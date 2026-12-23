import React from 'react';
import type {AssetProps} from '../../engine/types';

// Tiang monumen gerbang batu di latar depan kiri (1080x1920) dengan bayangannya — kuntilanak terlihat "dari balik bayangan gerbang". Kabut tipis mengalir di depannya.
const Tiang: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <defs><pattern id="td-bt" width="80" height="60" patternUnits="userSpaceOnUse"><rect width="80" height="60" fill="#4a4c48" /><path d="M0 30 H80 M40 0 V30 M20 30 V60 M60 30 V60" stroke="#2a2c28" strokeWidth="4" /></pattern></defs>
    <rect x="-40" y="0" width="330" height="1920" fill="url(#td-bt)" stroke="#040504" strokeWidth="10" />
    <rect x="-40" y="0" width="330" height="1920" fill="#000" opacity="0.45" />
    <path d="M290 0 L520 0 L380 1920 L290 1920 Z" fill="#000" opacity="0.35" />
    <ellipse cx={((f * 1.2) % 1600) - 300} cy="1500" rx="500" ry="80" fill="#7f97b0" opacity="0.12" />
  </svg>
);
export default Tiang;
