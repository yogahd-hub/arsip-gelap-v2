import React from 'react';
import type {AssetProps} from '../../engine/types';

// Close-up pilar beton retak berlumut di kiri, jendela lantai dua tanpa kaca di kanan atas,
// tulisan arsip tipis "RUMAH DARMO — SURABAYA" muncul huruf demi huruf gaya mesin tik.
const INK = '#08090b';
const TEXT = 'RUMAH DARMO — SURABAYA';
const PilarArsip: React.FC<AssetProps> = ({frame}) => {
  const n = Math.min(TEXT.length, Math.max(0, Math.floor((frame - 15) / 3)));
  const caret = frame % 20 < 10;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#2a2925" />
      {/* dinding belakang + jendela tanpa kaca */}
      <rect x="430" y="0" width="650" height="1920" fill="#4a4840" />
      <rect x="560" y="260" width="400" height="620" fill="#020304" stroke={INK} strokeWidth="16" />
      <path d="M560 260 L700 420 L650 560 M960 300 L880 470" stroke="#25282c" strokeWidth="8" fill="none" />
      <rect x="540" y="870" width="440" height="40" fill="#3a3832" stroke={INK} strokeWidth="10" />
      {/* pilar besar retak */}
      <rect x="80" y="-20" width="330" height="1960" fill="#7a776a" stroke={INK} strokeWidth="14" />
      <rect x="80" y="-20" width="70" height="1960" fill="#5d5b51" />
      <path d="M260 120 l-40 140 l60 110 l-70 160 l40 120 M330 900 l-50 120 l30 90 l-60 140" stroke={INK} strokeWidth="9" fill="none" strokeLinejoin="round" />
      <path d="M220 260 l-30 40 M280 370 l40 30" stroke={INK} strokeWidth="5" />
      {/* beton terkelupas memperlihatkan besi berkarat */}
      <path d="M190 1180 q60 -40 120 10 q10 80 -40 120 q-70 10 -80 -130 Z" fill="#3b3a33" stroke={INK} strokeWidth="8" />
      <path d="M220 1170 V1320 M260 1170 V1320" stroke="#7a3f22" strokeWidth="10" />
      {/* lumut tebal */}
      <path d="M80 1400 q120 -80 330 -40 V1940 H80 Z" fill="#2c3b27" />
      {Array.from({length: 9}, (_, i) => <circle key={i} cx={100 + i * 36} cy={1380 - (i % 3) * 30} r={30} fill={i % 2 ? '#34482d' : '#26351f'} />)}
      <path d="M100 600 q40 30 20 90 q60 20 50 80" stroke="#34482d" strokeWidth="22" fill="none" strokeLinecap="round" />
      {/* tulisan arsip mesin tik */}
      <g fontFamily="Courier New, monospace" fontWeight="700">
        <rect x="120" y="1040" width="840" height="110" fill="#0b0a08" opacity="0.55" />
        <text x="150" y="1112" fontSize="52" fill="#e8dfc4" letterSpacing="3">{TEXT.slice(0, n)}{n < TEXT.length && caret ? '▌' : ''}</text>
        <text x="150" y="1180" fontSize="30" fill="#bfb69c" opacity={n >= TEXT.length ? 0.85 : 0}>BERKAS ARSIP · KOTA SURABAYA</text>
      </g>
    </svg>
  );
};
export default PilarArsip;
