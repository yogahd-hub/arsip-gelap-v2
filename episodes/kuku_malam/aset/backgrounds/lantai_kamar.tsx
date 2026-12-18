import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Lantai kamar gelap, dilihat dekat dari atas-depan: papan kayu menyempit ke belakang,
// tepi kasur & seprai menjuntai di atas, karpet kecil di kiri, genangan cahaya bulan redup dari jendela.
const LantaiKamar: React.FC<AssetProps> = ({frame}) => {
  const flick = 0.85 + Math.sin(frame / 23) * 0.05;
  const planks = Array.from({length: 11}, (_, i) => i);
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <defs>
        <radialGradient id="lk-moon" cx="0.55" cy="0.55" r="0.5">
          <stop offset="0" stopColor="#8ea6d8" stopOpacity={0.35 * flick} />
          <stop offset="1" stopColor="#8ea6d8" stopOpacity="0" />
        </radialGradient>
      </defs>
      <rect width="1080" height="1920" fill="#2a1d18" />
      {/* papan kayu: garis menyempit ke titik hilang di atas */}
      {planks.map((i) => {
        const xb = -300 + i * 170, xt = 300 + i * 48;
        return <path key={i} d={`M${xt} 380 L${xb} 1920`} stroke="#160f0c" strokeWidth="7" />;
      })}
      {[620, 900, 1230, 1650].map((y, i) => (
        <path key={y} d={`M${i % 2 ? 120 : 380} ${y} l140 ${4 + i}`} stroke="#160f0c" strokeWidth="6" />
      ))}
      {[0, 1, 2, 3, 4, 5].map((i) => (
        <path key={i} d={`M${80 + i * 170} ${700 + (i % 3) * 330} q60 -10 120 6`} stroke="#3a2a22" strokeWidth="4" fill="none" opacity="0.7" />
      ))}
      {/* cahaya bulan dari jendela */}
      <path d="M380 760 L900 700 L1080 1500 L460 1620 Z" fill="url(#lk-moon)" />
      {/* karpet kecil di kiri */}
      <path d="M-40 1250 L300 1200 L360 1700 L-40 1780 Z" fill="#4a2230" stroke={INK} strokeWidth="9" strokeLinejoin="round" />
      <path d="M0 1290 L270 1250 L318 1650 L0 1720" fill="none" stroke="#6b3446" strokeWidth="6" strokeDasharray="18 14" />
      {/* tepi kasur + seprai menjuntai di atas */}
      <rect x="-40" y="0" width="1160" height="380" fill="#11131c" />
      <path d="M-40 300 L1120 300 L1120 470 Q980 500 900 460 Q780 520 640 470 Q480 520 360 465 Q200 510 -40 470 Z" fill="#3a3f55" stroke={INK} strokeWidth="10" strokeLinejoin="round" />
      <path d="M200 320 Q230 420 210 480 M560 320 Q590 430 600 488 M880 320 Q900 410 880 470" stroke="#2a2e40" strokeWidth="8" fill="none" strokeLinecap="round" />
      {/* kolong kasur yang hitam */}
      <path d="M-40 470 Q200 510 360 465 Q480 520 640 470 Q780 520 900 460 Q980 500 1120 470 L1120 560 Q540 600 -40 560 Z" fill="#050506" />
      {/* bayangan tepi bawah */}
      <rect y="1700" width="1080" height="220" fill="#000" opacity="0.35" />
    </svg>
  );
};
export default LantaiKamar;
