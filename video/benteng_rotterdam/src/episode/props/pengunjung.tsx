import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#060606';
// Pengunjung (laki-laki berjaket) dalam siluet gelap, berdiri diam membelakangi dinding, bahu hampir menyentuh batu.
// pose: siluet (default, seluruh badan) | bahu (ECU bahu & punggung atas jaket di sisi kanan layar)
const Pengunjung: React.FC<AssetProps> = ({frame: f, pose}) => {
  const br = Math.sin(f / 18) * 3;
  if (pose === 'bahu') return (
    <svg width={760} height={1100} viewBox="0 0 760 1100">
      <path d={`M60 1100 Q40 600 200 420 Q360 300 560 330 Q700 360 760 420 V1100 Z`} fill="#1c222c" stroke={INK} strokeWidth="12" transform={`translate(0 ${br})`} />
      <path d="M200 420 Q260 360 360 340" stroke="#3a4454" strokeWidth="16" fill="none" />
      <path d="M560 330 Q600 160 520 60 Q440 0 380 80 Q340 180 400 320" fill="#141414" stroke={INK} strokeWidth="10" />
    </svg>
  );
  return (
    <svg width={360} height={1000} viewBox="0 0 360 1000">
      <ellipse cx="180" cy="990" rx="140" ry="12" fill="#000" opacity="0.5" />
      <g transform={`translate(0 ${br})`}>
        <rect x="110" y="600" width="60" height="390" rx="20" fill="#14161a" stroke={INK} strokeWidth="7" />
        <rect x="190" y="600" width="60" height="390" rx="20" fill="#14161a" stroke={INK} strokeWidth="7" />
        <path d="M90 320 Q90 260 180 250 Q270 260 270 320 L262 630 H98 Z" fill="#1c222c" stroke={INK} strokeWidth="8" />
        <path d="M92 330 Q60 480 70 620 M268 330 Q300 480 290 620" stroke="#1c222c" strokeWidth="46" fill="none" strokeLinecap="round" />
        <ellipse cx="180" cy="190" rx="62" ry="70" fill="#1a1612" stroke={INK} strokeWidth="7" />
        <path d="M118 180 Q120 118 180 116 Q240 118 242 180 Q220 146 180 146 Q140 146 118 180 Z" fill="#0a0806" />
        <path d="M90 320 Q180 300 270 320" stroke="#3a4454" strokeWidth="8" fill="none" opacity="0.6" />
      </g>
    </svg>
  );
};
export default Pengunjung;
