import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Patung perunggu tua (patina hijau kecokelatan) sosok pria berjubah panjang berkerah, satu tangan di dada,
// berdiri di atas dudukan batu tinggi. pose: 'utuh' (default) | 'gelap' (siluet gelap) | 'atas' (close-up kepala-bahu dari bawah).
const Patung: React.FC<AssetProps> = ({frame, pose}) => {
  const g = pose === 'gelap';
  const b1 = g ? '#14171a' : '#4f6a56', b2 = g ? '#0c0e10' : '#36493c', hl = g ? '#1e2226' : '#7e9a78';
  if (pose === 'atas') {
    const glint = 0.35 + 0.25 * Math.sin(frame / 18);
    return (
      <svg width={1080} height={1180} viewBox="0 0 1080 1180">
        {/* bahu & jubah */}
        <path d="M40 1180 Q60 820 300 740 L780 740 Q1020 820 1040 1180 Z" fill={b2} stroke={INK} strokeWidth="12" strokeLinejoin="round" />
        <path d="M420 740 L540 900 L660 740" fill="none" stroke={INK} strokeWidth="10" />
        <path d="M430 745 L540 880 L650 745 Z" fill={b1} />
        <path d="M540 900 V1180" stroke={INK} strokeWidth="8" />
        {[960, 1040, 1120].map((y) => <circle key={y} cx="540" cy={y} r="12" fill={hl} stroke={INK} strokeWidth="5" />)}
        <path d="M120 1180 Q140 900 300 800" stroke={hl} strokeWidth="14" fill="none" opacity="0.5" strokeLinecap="round" />
        {/* leher */}
        <rect x="455" y="620" width="170" height="140" fill={b2} stroke={INK} strokeWidth="10" />
        {/* kepala dari bawah: dagu lebar */}
        <path d="M330 420 Q330 200 540 180 Q750 200 750 420 Q750 610 540 690 Q330 610 330 420 Z" fill={b1} stroke={INK} strokeWidth="12" />
        <path d="M335 380 Q360 220 540 200 Q720 220 745 380 Q700 300 540 300 Q380 300 335 380 Z" fill={b2} />
        {/* alis tegas, mata cekung menatap */}
        <path d="M395 405 Q450 420 505 445 M575 445 Q630 420 685 405" stroke={INK} strokeWidth="14" fill="none" strokeLinecap="round" />
        <ellipse cx="450" cy="465" rx="40" ry="22" fill="#0b0d0c" />
        <ellipse cx="630" cy="465" rx="40" ry="22" fill="#0b0d0c" />
        <circle cx="455" cy="463" r="7" fill="#e8f0d0" opacity={glint} />
        <circle cx="635" cy="463" r="7" fill="#e8f0d0" opacity={glint} />
        <path d="M540 470 L515 560 Q540 575 565 560" stroke={INK} strokeWidth="9" fill="none" strokeLinejoin="round" />
        <path d="M485 625 Q540 600 595 625" stroke={INK} strokeWidth="10" fill="none" strokeLinecap="round" />
        {/* kilap patina */}
        <path d="M370 470 Q380 580 450 640" stroke={hl} strokeWidth="14" fill="none" opacity="0.5" strokeLinecap="round" />
        <path d="M600 230 Q680 250 720 320" stroke={hl} strokeWidth="10" fill="none" opacity="0.5" strokeLinecap="round" />
      </svg>
    );
  }
  return (
    <svg width={340} height={900} viewBox="0 0 340 900">
      {/* dudukan batu */}
      <rect x="30" y="860" width="280" height="40" fill={g ? '#101012' : '#6a6660'} stroke={INK} strokeWidth="8" />
      <rect x="60" y="580" width="220" height="285" fill={g ? '#141416' : '#8a857c'} stroke={INK} strokeWidth="8" />
      <rect x="45" y="560" width="250" height="30" fill={g ? '#101012' : '#6a6660'} stroke={INK} strokeWidth="8" />
      <rect x="100" y="660" width="140" height="70" fill={g ? '#0c0c0e' : '#4a5a4a'} stroke={INK} strokeWidth="5" />
      {/* jubah */}
      <path d="M95 560 Q100 330 125 250 L215 250 Q240 330 245 560 Z" fill={b1} stroke={INK} strokeWidth="9" strokeLinejoin="round" />
      <path d="M170 255 V560" stroke={INK} strokeWidth="5" />
      <path d="M125 260 Q110 400 115 555" stroke={b2} strokeWidth="18" fill="none" />
      {/* lengan & tangan di dada */}
      <path d="M215 270 Q250 330 200 360 L160 350" stroke={b2} strokeWidth="30" fill="none" strokeLinecap="round" strokeLinejoin="round" />
      <circle cx="160" cy="350" r="16" fill={b1} stroke={INK} strokeWidth="6" />
      {/* kerah */}
      <path d="M135 250 L170 290 L205 250 Z" fill={b2} stroke={INK} strokeWidth="6" />
      {/* kepala */}
      <rect x="155" y="215" width="30" height="40" fill={b2} stroke={INK} strokeWidth="6" />
      <ellipse cx="170" cy="180" rx="42" ry="50" fill={b1} stroke={INK} strokeWidth="9" />
      <path d="M130 170 Q140 125 170 125 Q200 125 210 170 Q190 150 170 150 Q150 150 130 170 Z" fill={b2} />
      <path d="M150 182 H162 M178 182 H190" stroke={INK} strokeWidth="6" strokeLinecap="round" />
      <path d="M118 300 Q112 420 118 540" stroke={hl} strokeWidth="8" fill="none" opacity="0.6" />
      <path d="M150 150 Q160 140 175 140" stroke={hl} strokeWidth="6" fill="none" opacity="0.6" />
    </svg>
  );
};
export default Patung;
