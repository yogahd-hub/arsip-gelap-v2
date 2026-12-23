import React from 'react';
import type {AssetProps} from '../../engine/types';

// Motor matic melaju (samping menghadap kanan), dua pemuda berboncengan: aku (helm hitam, kemeja flanel merah tua) menyetir,
// teman (hoodie abu bertudung) di belakang memeluk tas. BERGERAK: roda berputar, getar mesin, ujung kemeja & tudung berkibar, sorot lampu, asap.
const INK = '#0a0806';
const Motor: React.FC<AssetProps> = ({frame: f}) => {
  const v = Math.sin(f * 1.9) * 3; const spin = f * 26;
  const Roda = ({x}: {x: number}) => <g transform={`translate(${x} 700) rotate(${spin})`}><circle r="84" fill="#141414" stroke="#3a3a3a" strokeWidth="12" /><circle r="44" fill="#9a9aa0" />{[0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M0 0 L${Math.cos(i * 1.047) * 44} ${Math.sin(i * 1.047) * 44}`} stroke="#3a3a3e" strokeWidth="9" />)}</g>;
  return (
    <svg width={1000} height={800} viewBox="0 0 1000 800">
      <path d="M880 500 L1000 420 L1000 660 Z" fill="#fff4c8" opacity="0.2" />
      {[0, 1, 2].map((i) => { const p = ((f / 18) + i / 3) % 1; return <ellipse key={i} cx={150 - p * 160} cy={650 - p * 30} rx={20 + p * 60} ry={14 + p * 30} fill="#c8c8c0" opacity={0.3 * (1 - p)} />; })}
      <Roda x={250} /><Roda x={760} />
      <g transform={`translate(0 ${v})`}>
        <path d="M220 640 Q240 520 380 520 H640 L720 640 Z" fill="#e8e6de" stroke={INK} strokeWidth="6" />
        <path d="M640 520 L760 360 L800 640 L720 640 Z" fill="#e8e6de" stroke={INK} strokeWidth="6" />
        <path d="M760 360 L780 300 L830 300" stroke="#2a2a2e" strokeWidth="16" fill="none" />
        <path d="M800 420 L860 470 L840 520 L790 500 Z" fill="#fff4c8" stroke={INK} strokeWidth="5" />
        <rect x="330" y="470" width="330" height="54" rx="20" fill="#1a1a1c" stroke={INK} strokeWidth="5" />
        {/* teman (belakang) */}
        <path d="M330 480 L300 290 Q320 220 400 230 L450 480 Z" fill="#a8acb0" stroke={INK} strokeWidth="6" />
        <path d={`M300 300 Q${250 + Math.sin(f / 2) * 12} ${320 + Math.sin(f / 3) * 10} ${236 + Math.sin(f / 2) * 16} 290`} stroke="#a8acb0" strokeWidth="18" fill="none" />
        <path d="M370 480 L420 640 L470 640" stroke="#6a5238" strokeWidth="44" strokeLinecap="round" fill="none" />
        <path d="M310 230 Q300 120 380 110 Q450 120 450 210 Q420 160 360 170 Z" fill="#a8acb0" stroke={INK} strokeWidth="6" />
        <ellipse cx="390" cy="190" rx="44" ry="52" fill="#b88058" stroke={INK} strokeWidth="5" />
        <path d="M360 140 Q340 200 350 250 L420 240 Q430 160 360 140 Z" fill="#a8acb0" />
        {/* aku menyetir */}
        <path d="M470 480 L460 270 Q490 200 570 210 L610 480 Z" fill="#7a2a26" stroke={INK} strokeWidth="6" />
        {[490, 530, 570].map((x) => <path key={x} d={`M${x} 220 V470`} stroke="#2a0e0c" strokeWidth="5" opacity="0.6" />)}
        <path d={`M460 330 Q${410 + Math.sin(f / 2) * 12} ${350 + Math.sin(f / 3) * 8} ${392 + Math.sin(f / 2) * 16} 330`} stroke="#7a2a26" strokeWidth="18" fill="none" />
        <path d="M560 250 L720 330 L780 310" stroke="#7a2a26" strokeWidth="38" strokeLinecap="round" fill="none" /><circle cx="782" cy="306" r="18" fill="#b88058" stroke={INK} strokeWidth="4" />
        <path d="M510 480 L590 630 L650 630" stroke="#3a5a8a" strokeWidth="46" strokeLinecap="round" fill="none" />
        <circle cx="540" cy="150" r="66" fill="#141416" stroke={INK} strokeWidth="6" /><path d="M560 120 Q610 130 606 172 L560 172 Z" fill="#8aa0b8" opacity="0.6" />
      </g>
    </svg>
  );
};
export default Motor;
