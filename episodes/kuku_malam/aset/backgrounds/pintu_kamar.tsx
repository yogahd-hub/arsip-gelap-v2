import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Pintu kamar dari dalam kamar yang gelap.
// pose: lorong_terang (pintu terbuka, lampu lorong kuning di belakang, cahaya tumpah ke lantai)
//       celah_bawah (close-up bagian bawah pintu kayu tertutup, celah hitam di bawahnya, lantai berdebu)
const PintuKamar: React.FC<AssetProps> = ({frame, pose = 'lorong_terang'}) => {
  if (pose === 'celah_bawah') {
    const glow = 0.25 + Math.sin(frame / 17) * 0.05;
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill="#16110f" />
        {/* dinding kiri-kanan */}
        <rect x="0" y="0" width="140" height="1180" fill="#2b2a33" />
        <rect x="940" y="0" width="140" height="1180" fill="#2b2a33" />
        {/* kusen */}
        <rect x="110" y="-20" width="60" height="1210" fill="#3b2418" stroke={INK} strokeWidth="10" />
        <rect x="910" y="-20" width="60" height="1210" fill="#3b2418" stroke={INK} strokeWidth="10" />
        {/* daun pintu kayu */}
        <rect x="170" y="-20" width="740" height="1175" fill="#5a3522" stroke={INK} strokeWidth="11" />
        <rect x="230" y="60" width="620" height="460" rx="8" fill="#643c27" stroke={INK} strokeWidth="7" />
        <rect x="230" y="600" width="620" height="480" rx="8" fill="#643c27" stroke={INK} strokeWidth="7" />
        {[130, 260, 400, 700, 860, 1000].map((y, i) => (
          <path key={y} d={`M${260 + (i % 2) * 90} ${y} q140 ${8 - i * 2} 300 0`} stroke="#4c2c1c" strokeWidth="5" fill="none" />
        ))}
        {/* celah hitam di bawah pintu */}
        <rect x="170" y="1155" width="740" height="42" fill="#020203" />
        <rect x="170" y="1155" width="740" height="42" fill="#5a6a8a" opacity={glow * 0.25} />
        {/* lantai berdebu */}
        <path d="M-20 1197 H1100 V1940 H-20 Z" fill="#2b211c" />
        {[1260, 1360, 1480, 1620, 1780].map((y, i) => (
          <path key={y} d={`M-20 ${y} H1100`} stroke="#1c1512" strokeWidth={5 + i} />
        ))}
        {Array.from({length: 40}, (_, i) => (
          <circle key={i} cx={(i * 263) % 1080} cy={1215 + ((i * 97) % 520)} r={2 + (i % 3)} fill="#6d625a" opacity="0.5" />
        ))}
        {/* jejak usapan di debu */}
        <path d="M430 1230 q60 30 130 10 M470 1270 q50 20 110 6" stroke="#4a3f38" strokeWidth="6" fill="none" strokeLinecap="round" opacity="0.6" />
      </svg>
    );
  }
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <defs>
        <linearGradient id="pk-lorong" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#f3c86e" />
          <stop offset="1" stopColor="#a8742f" />
        </linearGradient>
        <linearGradient id="pk-spill" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#e9b55c" stopOpacity="0.55" />
          <stop offset="1" stopColor="#e9b55c" stopOpacity="0" />
        </linearGradient>
      </defs>
      {/* dinding kamar gelap */}
      <rect width="1080" height="1920" fill="#14141c" />
      <rect y="1440" width="1080" height="480" fill="#1d1715" />
      {/* lorong terang di balik pintu */}
      <rect x="290" y="430" width="500" height="1010" fill="url(#pk-lorong)" />
      <path d="M290 430 L420 560 V1330 L290 1440 Z" fill="#c58f45" opacity="0.6" />
      <path d="M790 430 L660 560 V1330 L790 1440 Z" fill="#b6823c" opacity="0.6" />
      <rect x="420" y="560" width="240" height="770" fill="#e2b15e" />
      <ellipse cx="540" cy="500" rx="40" ry="14" fill="#fff6d0" stroke={INK} strokeWidth="5" />
      {/* kusen */}
      <path d="M260 1440 V400 H820 V1440" fill="none" stroke="#3b2418" strokeWidth="40" />
      <path d="M240 1440 V380 H840 V1440" fill="none" stroke={INK} strokeWidth="8" />
      {/* daun pintu terbuka ke dalam (kiri) */}
      <path d="M280 420 L120 330 V1560 L280 1440 Z" fill="#3e2516" stroke={INK} strokeWidth="10" strokeLinejoin="round" />
      <circle cx="160" cy="980" r="12" fill="#8a6a3a" stroke={INK} strokeWidth="4" />
      {/* cahaya tumpah ke lantai kamar */}
      <path d="M290 1440 L790 1440 L1000 1920 L120 1920 Z" fill="url(#pk-spill)" />
      {/* lemari gelap di kanan */}
      <rect x="880" y="700" width="260" height="900" fill="#0d0d12" stroke={INK} strokeWidth="9" />
      <rect y="1880" width="1080" height="40" fill="#000" opacity="0.4" />
    </svg>
  );
};
export default PintuKamar;
