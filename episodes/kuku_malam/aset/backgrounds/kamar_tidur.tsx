import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Kamar tidur sederhana pada malam hari.
// pose: gelap (kasur melintang, bantal di kanan, plafon, jendela bertirai)
//       pintu_terbuka (sudut kamar, pintu di kanan terbuka ke lorong hitam pekat, tepi kasur di kiri bawah)
//       sudut_lemari (kamar kosong, lemari kayu di kanan, celah gelap di samping lemari)
const KamarTidur: React.FC<AssetProps> = ({frame, durationInFrames, pose = 'gelap'}) => {
  const wall = '#22253a', floor = '#2a211d';
  const curtain = Math.sin(frame / 30) * 8;
  if (pose === 'pintu_terbuka') {
    const open = Math.min(1, Math.max(0, (frame - 15) / (durationInFrames * 0.55)));
    const w = 280 * (1 - open * 0.75);
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill={wall} />
        <rect y="1420" width="1080" height="500" fill={floor} />
        <path d="M0 1420 H1080" stroke={INK} strokeWidth="8" />
        {/* lorong hitam pekat */}
        <rect x="600" y="420" width="330" height="1000" fill="#000" />
        <rect x="600" y="420" width="330" height="1000" fill="#1b2340" opacity={0.08 + 0.04 * Math.sin(frame / 7)} />
        <path d="M580 1420 V400 H950 V1420" fill="none" stroke="#3b2418" strokeWidth="34" />
        <path d="M560 1420 V380 H970 V1420" fill="none" stroke={INK} strokeWidth="8" />
        {/* daun pintu berayun ke dalam */}
        <path d={`M600 420 L${600 - w} ${380 - w * 0.12} V${1470 + w * 0.12} L600 1420 Z`} fill="#4a2c1b" stroke={INK} strokeWidth="9" strokeLinejoin="round" />
        <circle cx={600 - w * 0.85} cy="930" r="10" fill="#8a6a3a" stroke={INK} strokeWidth="4" />
        {/* jendela kecil di kiri */}
        <rect x="70" y="420" width="280" height="340" fill="#0d1430" stroke={INK} strokeWidth="10" />
        <path d={`M70 420 Q${150 + curtain} 600 110 760 H70 Z M350 420 Q${270 + curtain} 600 310 760 H350 Z`} fill="#4b2b3f" stroke={INK} strokeWidth="6" />
        {/* tepi kasur kiri bawah */}
        <path d="M-40 1500 H520 Q560 1500 560 1540 V1700 H-40 Z" fill="#cfd3e0" stroke={INK} strokeWidth="10" strokeLinejoin="round" />
        <rect x="-40" y="1690" width="610" height="60" fill="#5a3a26" stroke={INK} strokeWidth="9" />
        <rect y="1840" width="1080" height="80" fill="#000" opacity="0.4" />
      </svg>
    );
  }
  if (pose === 'sudut_lemari') {
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill="#1a1c2c" />
        <path d="M420 0 V1300" stroke="#121420" strokeWidth="10" />
        <path d="M-40 1300 L420 1300 L1120 1460 V1940 H-40 Z" fill="#241c18" />
        <path d="M-40 1300 H420 L1120 1460" fill="none" stroke={INK} strokeWidth="8" />
        {[1420, 1560, 1720].map((y, i) => <path key={y} d={`M-40 ${y} L1120 ${y + 120 - i * 30}`} stroke="#1a1310" strokeWidth="6" />)}
        {/* stop kontak & kalender */}
        <rect x="140" y="760" width="160" height="200" fill="#d9d2c0" stroke={INK} strokeWidth="6" opacity="0.5" />
        <rect x="200" y="1140" width="44" height="60" rx="6" fill="#c9c4b4" stroke={INK} strokeWidth="5" opacity="0.6" />
        {/* lemari kayu */}
        <path d="M620 420 L1080 360 V1470 L620 1380 Z" fill="#3e2a1c" stroke={INK} strokeWidth="11" strokeLinejoin="round" />
        <path d="M850 400 V1420" stroke={INK} strokeWidth="8" />
        <circle cx="820" cy="900" r="10" fill="#8a6a3a" stroke={INK} strokeWidth="4" />
        <circle cx="880" cy="900" r="10" fill="#8a6a3a" stroke={INK} strokeWidth="4" />
        <path d="M620 420 L560 440 V1360 L620 1380 Z" fill="#2a1c13" stroke={INK} strokeWidth="9" strokeLinejoin="round" />
        {/* celah gelap di samping & kolong lemari */}
        <path d="M560 1360 L620 1380 L1080 1470 V1530 L540 1420 Z" fill="#000" />
        <path d="M480 1300 L560 1300 L560 1430 L480 1400 Z" fill="#000" opacity="0.85" />
        <rect y="1840" width="1080" height="80" fill="#000" opacity="0.4" />
      </svg>
    );
  }
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill={wall} />
      {/* plafon */}
      <rect width="1080" height="300" fill="#181a28" />
      <path d="M0 300 H1080" stroke={INK} strokeWidth="8" />
      <circle cx="540" cy="150" r="40" fill="#3a3c48" stroke={INK} strokeWidth="6" />
      {/* jendela bertirai di kiri */}
      <rect x="90" y="420" width="300" height="380" fill="#0d1430" stroke={INK} strokeWidth="10" />
      <path d={`M90 420 Q${180 + curtain} 610 130 800 H90 Z M390 420 Q${300 + curtain} 610 350 800 H390 Z`} fill="#4b2b3f" stroke={INK} strokeWidth="6" />
      {/* lantai */}
      <rect y="1360" width="1080" height="560" fill={floor} />
      <path d="M0 1360 H1080" stroke={INK} strokeWidth="8" />
      {/* kasur melintang: sandaran di kanan, bantal di kanan */}
      <rect x="930" y="880" width="90" height="480" rx="14" fill="#4a3020" stroke={INK} strokeWidth="10" />
      <rect x="40" y="1150" width="900" height="120" fill="#cfd3e0" stroke={INK} strokeWidth="10" />
      <rect x="40" y="1260" width="900" height="100" fill="#5a3a26" stroke={INK} strokeWidth="9" />
      <rect x="60" y="1355" width="34" height="60" fill="#3e2818" stroke={INK} strokeWidth="6" />
      <rect x="880" y="1355" width="34" height="60" fill="#3e2818" stroke={INK} strokeWidth="6" />
      <rect x="760" y="1080" width="170" height="80" rx="34" fill="#e6e8f0" stroke={INK} strokeWidth="9" />
      {/* sisi gelap di samping kasur (kanan bawah) */}
      <rect x="940" y="1160" width="140" height="760" fill="#07070b" />
      <rect y="1840" width="1080" height="80" fill="#000" opacity="0.4" />
    </svg>
  );
};
export default KamarTidur;
