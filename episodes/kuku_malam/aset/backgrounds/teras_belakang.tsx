import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Teras belakang rumah kampung saat lampu mati.
// pose: malam (dinding, pintu belakang, lampu padam, kebun gelap di kanan)
//       semak (close-up semak-semak gelap di tepi teras, tanah kebun)
const TerasBelakang: React.FC<AssetProps> = ({frame, pose = 'malam'}) => {
  const sway = Math.sin(frame / 28) * 6;
  const bush = (cx: number, cy: number, s: number, c: string, k: number) => (
    <g key={k} transform={`translate(${cx + sway * (k % 2 ? 1 : -0.6)} ${cy}) scale(${s})`}>
      <path d="M-160 60 Q-190 -40 -110 -70 Q-90 -150 0 -140 Q80 -190 130 -100 Q210 -80 180 20 Q200 70 150 80 Z" fill={c} stroke={INK} strokeWidth={8 / s} strokeLinejoin="round" />
      <path d="M-80 -40 q20 -20 40 0 M40 -80 q20 -20 40 0 M60 10 q20 -20 40 0" stroke="#0a120c" strokeWidth={6 / s} fill="none" strokeLinecap="round" />
    </g>
  );
  if (pose === 'semak') {
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill="#070a10" />
        <rect y="0" width="1080" height="700" fill="#0b1020" />
        {Array.from({length: 18}, (_, i) => (
          <circle key={i} cx={(i * 211) % 1080} cy={60 + ((i * 131) % 500)} r={i % 4 === 0 ? 3 : 2} fill="#c9d4ff" opacity={0.4 + 0.3 * Math.sin(frame / 9 + i)} />
        ))}
        {/* pohon pisang & semak di belakang */}
        <path d="M120 760 Q90 420 150 260 M150 300 Q20 260 -40 330 M150 300 Q260 220 360 260" stroke="#0d1a11" strokeWidth="40" fill="none" strokeLinecap="round" />
        {bush(260, 780, 1.4, '#0e1d14', 1)}
        {bush(820, 760, 1.6, '#0c1a12', 2)}
        {bush(540, 900, 1.8, '#10241a', 3)}
        {/* tanah kebun */}
        <path d="M-20 1000 Q540 940 1100 1010 V1940 H-20 Z" fill="#1f1812" />
        {[1080, 1200, 1340, 1500].map((y, i) => (
          <path key={y} d={`M${80 + i * 120} ${y} q40 -12 80 0 M${600 - i * 70} ${y + 50} q30 -10 60 0`} stroke="#120d0a" strokeWidth="6" fill="none" strokeLinecap="round" />
        ))}
        {/* tepi lantai teras di kiri bawah */}
        <path d="M-20 1560 L300 1500 L340 1940 H-20 Z" fill="#4b4a48" stroke={INK} strokeWidth="10" strokeLinejoin="round" />
        <rect y="1820" width="1080" height="100" fill="#000" opacity="0.45" />
      </svg>
    );
  }
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#0a0e1c" />
      {/* langit + kebun gelap di kanan */}
      {Array.from({length: 14}, (_, i) => (
        <circle key={i} cx={700 + ((i * 97) % 380)} cy={80 + ((i * 151) % 600)} r="2" fill="#c9d4ff" opacity={0.35 + 0.3 * Math.sin(frame / 11 + i)} />
      ))}
      {bush(860, 930, 1.3, '#0c1910', 1)}
      {bush(1040, 1020, 1.1, '#0e1d13', 2)}
      {/* dinding belakang rumah (kiri) */}
      <path d="M-40 200 H680 V1300 H-40 Z" fill="#3c3d45" stroke={INK} strokeWidth="10" />
      <rect x="-40" y="1060" width="720" height="240" fill="#32333a" />
      {/* pintu belakang */}
      <rect x="80" y="560" width="250" height="740" fill="#2e2018" stroke={INK} strokeWidth="10" />
      <rect x="110" y="600" width="190" height="250" fill="#3a281d" stroke={INK} strokeWidth="6" />
      <circle cx="305" cy="950" r="9" fill="#6d5a3a" stroke={INK} strokeWidth="4" />
      {/* lampu teras padam */}
      <path d="M520 200 V300" stroke={INK} strokeWidth="6" />
      <ellipse cx="520" cy="320" rx="34" ry="40" fill="#4b4d55" stroke={INK} strokeWidth="6" />
      {/* tiang teras + atap seng */}
      <path d="M-40 140 L1120 220 V260 L-40 190 Z" fill="#2a2b32" stroke={INK} strokeWidth="8" />
      <rect x="690" y="240" width="40" height="1080" fill="#5a4636" stroke={INK} strokeWidth="8" />
      {/* lantai teras semen */}
      <path d="M-40 1300 H1120 V1940 H-40 Z" fill="#45474a" />
      <path d="M-40 1300 H1120" stroke={INK} strokeWidth="10" />
      {[1420, 1600, 1800].map((y) => <path key={y} d={`M-40 ${y} H1120`} stroke="#3a3c3f" strokeWidth="6" />)}
      <path d="M720 1300 L1120 1240 V1300 Z" fill="#1d1712" />
      {/* ember & sandal sebagai detail */}
      <path d="M560 1210 L600 1300 H690 L720 1210 Z" fill="#2f5a7a" stroke={INK} strokeWidth="7" strokeLinejoin="round" />
      <rect y="1820" width="1080" height="100" fill="#000" opacity="0.4" />
    </svg>
  );
};
export default TerasBelakang;
