import React from 'react';
import type {AssetProps} from '../../engine/types';

// Motor bebek melaju (tampak samping menghadap kanan) dengan dua pemuda berboncengan: aku (jaket hitam, helm) menyetir, teman (peci, koko hijau) di belakang.
// BERGERAK: roda berputar, badan bergetar, jaket berkibar, lampu depan menyorot, asap knalpot. 1000x800, anchor bawah.
const INK = '#0a0806';
const Motor: React.FC<AssetProps> = ({frame: f}) => {
  const v = Math.sin(f * 1.8) * 3; const spin = f * 24;
  const Roda = ({x}: {x: number}) => <g transform={`translate(${x} 700) rotate(${spin})`}><circle r="90" fill="#141414" stroke="#3a3a3a" strokeWidth="10" /><circle r="40" fill="#5a5a5e" />{[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M0 0 L${Math.cos(i * 1.256) * 80} ${Math.sin(i * 1.256) * 80}`} stroke="#8a8a8e" strokeWidth="5" />)}</g>;
  return (
    <svg width={1000} height={800} viewBox="0 0 1000 800">
      <path d="M860 560 L1000 480 L1000 700 Z" fill="#fff4c8" opacity="0.18" />
      {[0, 1, 2].map((i) => { const p = ((f / 20) + i / 3) % 1; return <ellipse key={i} cx={180 - p * 200} cy={640 - p * 40} rx={20 + p * 60} ry={14 + p * 30} fill="#c8c8c0" opacity={0.3 * (1 - p)} />; })}
      <Roda x={250} /><Roda x={760} />
      <g transform={`translate(0 ${v})`}>
        <path d="M250 700 L380 560 H640 L760 700" stroke="#2a2a2e" strokeWidth="24" fill="none" />
        <path d="M330 560 Q340 480 460 470 H660 Q720 480 720 560 Z" fill="#3a5a8a" stroke={INK} strokeWidth="6" />
        <path d="M700 560 L800 380 L840 380" stroke="#2a2a2e" strokeWidth="18" fill="none" />
        <ellipse cx="850" cy="470" rx="30" ry="40" fill="#fff4c8" stroke={INK} strokeWidth="5" />
        <rect x="380" y="450" width="300" height="40" rx="16" fill="#141414" />
        {/* teman di belakang */}
        <path d="M400 460 L360 300 Q380 220 450 230 L470 460 Z" fill="#c8dcc0" stroke={INK} strokeWidth="6" />
        <path d="M420 460 L470 620 L520 620" stroke="#2a2a30" strokeWidth="44" strokeLinecap="round" fill="none" />
        <ellipse cx="420" cy="190" rx="50" ry="58" fill="#b07a52" stroke={INK} strokeWidth="5" />
        <rect x="372" y="128" width="96" height="46" rx="8" fill="#0e0e10" />
        {/* aku menyetir */}
        <path d={`M520 460 L500 280 Q520 200 600 210 L640 460 Z`} fill="#1c1e24" stroke={INK} strokeWidth="6" />
        <path d={`M500 300 Q${440 + Math.sin(f / 2) * 10} ${320 + Math.sin(f / 3) * 8} ${420 + Math.sin(f / 2) * 14} 300`} stroke="#1c1e24" strokeWidth="20" fill="none" />
        <path d="M600 260 L740 380 L800 380" stroke="#1c1e24" strokeWidth="40" strokeLinecap="round" fill="none" />
        <path d="M560 460 L620 620 L680 620" stroke="#3a5a8a" strokeWidth="46" strokeLinecap="round" fill="none" />
        <circle cx="580" cy="150" r="68" fill="#2a2a30" stroke={INK} strokeWidth="6" /><path d="M600 120 Q650 130 648 170 L600 170 Z" fill="#8aa0b8" opacity="0.6" />
      </g>
    </svg>
  );
};
export default Motor;
