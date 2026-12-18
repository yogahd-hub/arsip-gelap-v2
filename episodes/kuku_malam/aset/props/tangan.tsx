import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';
const SKIN = '#b07a55', SKIN_D = '#946345';

// Tangan kiri pria tertelungkup di atas seprai (punggung tangan terlihat, jari ke atas).
// pose: kuku_hitam (kuku kelingking di kanan hitam, retak, dengan noda gelap menjalar)
const Tangan: React.FC<AssetProps> = ({frame}) => {
  const tw = Math.sin(frame / 6) * 1.2;
  const fing = (x: number, top: number, w: number, k: number, black = false) => (
    <g key={k}>
      <rect x={x - w / 2} y={top} width={w} height={560 - top} rx={w / 2} fill={SKIN} stroke={INK} strokeWidth="9" />
      <path d={`M${x - w * 0.3} ${top + (560 - top) * 0.45} q${w * 0.3} 10 ${w * 0.6} 0`} stroke={SKIN_D} strokeWidth="5" fill="none" strokeLinecap="round" />
      <rect x={x - w * 0.32} y={top + 14} width={w * 0.64} height={w * 0.8} rx={w * 0.22} fill={black ? '#141012' : '#ead2c0'} stroke={INK} strokeWidth="5" />
      {black && (
        <g>
          <path d={`M${x - 6} ${top + 22} l8 18 l-6 14 l10 16`} stroke="#6d6a70" strokeWidth="4" fill="none" strokeLinecap="round" />
          <path d={`M${x - w * 0.2} ${top + w * 0.9} q6 30 -4 60 M${x + w * 0.15} ${top + w * 0.9} q-2 26 6 50`} stroke="#3a2a30" strokeWidth="6" fill="none" strokeLinecap="round" opacity="0.7" />
        </g>
      )}
    </g>
  );
  return (
    <svg width={620} height={760} viewBox="0 0 620 760" style={{overflow: 'visible'}}>
      <ellipse cx="300" cy="740" rx="270" ry="26" fill="#5a6070" opacity="0.35" />
      <g transform={`rotate(${tw} 300 700)`}>
        {/* lengan bawah masuk dari bawah */}
        <path d="M200 760 L220 600 H420 L430 760 Z" fill={SKIN} stroke={INK} strokeWidth="9" strokeLinejoin="round" />
        {fing(150, 230, 76, 1)}
        {fing(245, 140, 82, 2)}
        {fing(340, 150, 80, 3)}
        {fing(430, 250, 70, 4, true)}
        {/* ibu jari di kiri */}
        <path d="M150 560 Q60 520 40 430 Q34 400 64 396 Q100 400 120 460 L190 520" fill={SKIN} stroke={INK} strokeWidth="9" strokeLinejoin="round" />
        <rect x="38" y="396" width="44" height="40" rx="14" fill="#ead2c0" stroke={INK} strokeWidth="5" transform="rotate(-25 60 416)" />
        {/* punggung tangan */}
        <path d="M110 520 Q110 470 160 470 H460 Q500 480 480 560 L440 650 Q320 690 200 650 Z" fill={SKIN} stroke={INK} strokeWidth="9" strokeLinejoin="round" />
        <path d="M210 540 l20 70 M300 530 v80 M380 540 l-10 70" stroke={SKIN_D} strokeWidth="5" strokeLinecap="round" opacity="0.6" />
      </g>
    </svg>
  );
};
export default Tangan;
