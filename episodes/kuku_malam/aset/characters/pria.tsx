import React from 'react';
import {Eyes, Mouth} from '../../engine/Face';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';
const SKIN = '#b07a55', SKIN_D = '#946345';
const SHIRT = '#4a4d55', PANTS = '#1b1c22';

// Pria muda kurus, rambut hitam pendek berantakan, kaus abu-abu tua, celana training hitam.
// pose: duduk_potong (duduk di kursi plastik hijau, menunduk memotong kuku, HP di paha menerangi wajah)
//       berbaring (telentang di kasur, kepala di kanan, mata melotot ke plafon)
//       duduk_kaget (duduk di tepi kasur, badan tegak, tangan mencengkeram kasur)
const Pria: React.FC<AssetProps> = ({frame, eyes, mouth, pose = 'duduk_potong'}) => {
  const limb = (d: string, c: string, w = 46) => (
    <g><path d={d} stroke={INK} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" fill="none" />
      <path d={d} stroke={c} strokeWidth={w - 16} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g>
  );
  const hair = (cx: number, cy: number) => (
    <path d={`M${cx - 92} ${cy - 10} Q${cx - 100} ${cy - 110} ${cx} ${cy - 112} Q${cx + 100} ${cy - 110} ${cx + 94} ${cy - 10}
      L${cx + 70} ${cy - 50} L${cx + 50} ${cy - 30} L${cx + 20} ${cy - 62} L${cx - 10} ${cy - 36} L${cx - 40} ${cy - 64} L${cx - 70} ${cy - 30} Z`}
      fill="#141218" stroke={INK} strokeWidth="8" strokeLinejoin="round" />
  );
  const head = (cx: number, cy: number, lit = false) => (
    <g>
      <ellipse cx={cx} cy={cy} rx="86" ry="96" fill={SKIN} stroke={INK} strokeWidth="9" />
      {lit && <ellipse cx={cx} cy={cy + 30} rx="70" ry="60" fill="#bfe0ff" opacity="0.25" />}
      {hair(cx, cy)}
      <circle cx={cx - 86} cy={cy + 10} r="16" fill={SKIN} stroke={INK} strokeWidth="6" />
      <circle cx={cx + 86} cy={cy + 10} r="16" fill={SKIN} stroke={INK} strokeWidth="6" />
      <Eyes type={eyes} cx={cx} cy={cy + 6} gap={70} r={18} frame={frame} />
      <path d={`M${cx - 6} ${cy + 30} q8 12 16 2`} stroke={SKIN_D} strokeWidth="6" fill="none" strokeLinecap="round" />
      <Mouth type={mouth} cx={cx} cy={cy + 58} w={44} />
    </g>
  );

  if (pose === 'berbaring') {
    const br = Math.sin(frame / 4) * 2; // napas pendek & cepat
    return (
      <svg width={820} height={300} viewBox="0 0 820 300" style={{overflow: 'visible'}}>
        {/* kaki di kiri, kepala di kanan */}
        {limb('M120 240 L330 236', PANTS, 64)}
        {limb('M110 270 L330 262', PANTS, 64)}
        <ellipse cx="92" cy="232" rx="26" ry="20" fill={SKIN} stroke={INK} strokeWidth="6" />
        <path d={`M300 ${180 - br} Q470 ${168 - br} 600 ${186 - br} L600 290 H300 Z`} fill={SHIRT} stroke={INK} strokeWidth="9" strokeLinejoin="round" />
        {limb('M560 210 Q460 250 380 240', SKIN)}
        <g transform="rotate(-72 690 190)">{head(690, 170)}</g>
        {/* selimut menutup sampai dada */}
        <path d="M60 210 Q300 170 520 196 L540 300 H40 Z" fill="#7e8aa8" stroke={INK} strokeWidth="9" strokeLinejoin="round" />
        <path d="M150 220 q60 30 120 10 M330 214 q50 24 110 8" stroke="#66708c" strokeWidth="6" fill="none" strokeLinecap="round" />
      </svg>
    );
  }

  const sitting = pose === 'duduk_potong';
  const bob = sitting ? Math.sin(frame / 9) * 3 : 0;
  return (
    <svg width={480} height={820} viewBox="0 0 480 820" style={{overflow: 'visible'}}>
      <ellipse cx="240" cy="808" rx="150" ry="16" fill="#000" opacity="0.3" />
      {sitting && (
        <g>
          {/* kursi plastik hijau */}
          <path d="M120 520 H380 L370 560 H130 Z" fill="#2f7a4e" stroke={INK} strokeWidth="8" strokeLinejoin="round" />
          <path d="M140 560 L120 800 M360 560 L380 800 M170 560 L185 760 M330 560 L315 760" stroke="#2f7a4e" strokeWidth="18" />
          <path d="M140 560 L120 800 M360 560 L380 800" stroke={INK} strokeWidth="5" opacity="0.5" />
          <path d="M150 520 L170 300 H330 L350 520" fill="#2a6d45" stroke={INK} strokeWidth="8" strokeLinejoin="round" />
        </g>
      )}
      {/* kaki */}
      {sitting
        ? (<g>{limb('M200 540 L120 610 L140 790', PANTS, 62)}{limb('M280 540 L360 610 L340 790', PANTS, 62)}
            {[120, 360].map((x) => <ellipse key={x} cx={x} cy="606" rx="34" ry="30" fill={PANTS} stroke={INK} strokeWidth="7" />)}</g>)
        : (<g>{limb('M200 560 L110 620 L130 790', PANTS, 62)}{limb('M280 560 L370 620 L350 790', PANTS, 62)}
            {[110, 370].map((x) => <ellipse key={x} cx={x} cy="616" rx="34" ry="30" fill={PANTS} stroke={INK} strokeWidth="7" />)}</g>)}
      {[140, 340].map((x) => <ellipse key={x} cx={x} cy="796" rx="40" ry="14" fill="#3a3a42" stroke={INK} strokeWidth="6" />)}
      {/* badan */}
      <path d={`M160 ${330 + bob} Q240 ${310 + bob} 320 ${330 + bob} L330 560 H150 Z`} fill={SHIRT} stroke={INK} strokeWidth="9" strokeLinejoin="round" />
      {sitting ? (
        <g>
          {/* HP menyala di paha */}
          <rect x="250" y="520" width="70" height="40" rx="8" fill="#cfe8ff" stroke={INK} strokeWidth="5" />
          <path d="M320 560 L420 200 L120 200 L250 560" fill="#bfe0ff" opacity="0.08" />
          {/* tangan memotong kuku di depan perut */}
          {limb(`M170 ${350 + bob} Q150 450 220 470`, SKIN)}
          {limb(`M310 ${350 + bob} Q330 450 260 470`, SKIN)}
          <rect x="218" y="448" width="54" height="18" rx="6" fill="#b7bdc8" stroke={INK} strokeWidth="5" />
        </g>
      ) : (
        <g>
          {limb('M165 350 Q110 460 120 560', SKIN)}
          {limb('M315 350 Q370 460 360 560', SKIN)}
          <path d="M100 560 h40 M340 560 h40" stroke={INK} strokeWidth="10" strokeLinecap="round" />
        </g>
      )}
      <rect x="215" y={262 + bob} width="50" height="60" fill={SKIN_D} stroke={INK} strokeWidth="7" />
      <g transform={sitting ? `translate(0 ${bob + 20}) rotate(10 240 190)` : ''}>{head(240, 180, sitting)}</g>
    </svg>
  );
};
export default Pria;
