import React from 'react';
import type {AssetProps} from '../../engine/types';

// Mobil hatchback abu perak (tampak samping menghadap kanan) dengan sopir terlihat di jendela — naik (miring menanjak, roda berputar, lampu sorot kuning
// menembus kabut, getar mesin, asap knalpot) | parkir (diam, mesin mati, bergoyang halus saat pintu ditutup) — 1000x700. belakang (tampak belakang,
// lampu rem merah, mengecil menjauh ke kota) 700x700.
const INK = '#05060a', BODI = '#a8acb0', BODI_D = '#7e8286', KACA = '#141c2a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const Mobil: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const p = pose ?? 'naik';
  if (p === 'belakang') {
    const s = 1 - ease(T) * 0.75; const y = -ease(T) * 300; const v = Math.sin(f * 2) * 2;
    return (
      <svg width={700} height={700} viewBox="0 0 700 700">
        <g transform={`translate(350 ${640 + y}) scale(${s}) translate(-350 -640) translate(0 ${v})`}>
          <ellipse cx="350" cy="660" rx="260" ry="24" fill="#000" opacity="0.5" />
          <path d="M120 600 L130 360 Q150 240 350 230 Q550 240 570 360 L580 600 Z" fill={BODI} stroke={INK} strokeWidth="8" />
          <path d="M170 360 Q190 270 350 266 Q510 270 530 360 Z" fill={KACA} stroke={INK} strokeWidth="6" />
          {[140, 500].map((x) => <g key={x}><rect x={x} y="400" width="60" height="70" rx="10" fill="#ff2418" /><circle cx={x + 30} cy="435" r="90" fill="#ff2418" opacity={0.22 + 0.05 * Math.sin(f / 3)} /></g>)}
          <rect x="300" y="480" width="100" height="34" fill="#e8e0b0" />
          {[170, 530].map((x) => <rect key={'r' + x} x={x - 40} y="590" width="80" height="70" rx="12" fill="#121212" />)}
        </g>
      </svg>
    );
  }
  const naik = p === 'naik'; const v = naik ? Math.sin(f * 2) * 3 : Math.sin(f / 6) * Math.max(0, 1 - T * 3) * 4; const spin = naik ? f * 14 : 0;
  const Roda = ({x}: {x: number}) => <g transform={`translate(${x} 590) rotate(${spin})`}><circle r="80" fill="#111" stroke="#2e2e2e" strokeWidth="12" /><circle r="44" fill="#9a9aa0" />{[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M0 0 L${Math.cos(i * 1.256) * 44} ${Math.sin(i * 1.256) * 44}`} stroke="#3a3a3e" strokeWidth="9" />)}</g>;
  return (
    <svg width={1000} height={700} viewBox="0 0 1000 700">
      <g transform={naik ? 'rotate(-10 500 600)' : ''}>
        <ellipse cx="500" cy="672" rx="420" ry="22" fill="#000" opacity="0.5" />
        {naik && <path d="M900 420 L1000 340 L1000 560 Z" fill="#ffe6a8" opacity={0.45 + 0.08 * Math.sin(f / 3)} />}
        {naik && [0, 1, 2].map((i) => { const q = ((f / 16) + i / 3) % 1; return <ellipse key={i} cx={90 - q * 140} cy={590 - q * 30} rx={18 + q * 50} ry={12 + q * 26} fill="#c8c8c0" opacity={0.3 * (1 - q)} />; })}
        <Roda x={250} /><Roda x={760} />
        <g transform={`translate(0 ${v})`}>
          <path d="M80 560 L100 400 Q140 330 240 320 L360 200 Q420 170 560 170 L700 180 Q780 200 840 330 L920 360 Q950 380 950 460 L940 560 Z" fill={BODI} stroke={INK} strokeWidth="8" />
          <path d="M380 220 Q430 200 520 200 L530 330 L280 330 Z" fill={KACA} stroke={INK} strokeWidth="6" />
          <path d="M560 200 L690 210 Q750 230 790 330 L570 330 Z" fill={KACA} stroke={INK} strokeWidth="6" />
          <path d="M548 200 V540" stroke={BODI_D} strokeWidth="6" />
          {naik && <g><circle cx="640" cy="270" r="40" fill="#141210" /><path d="M610 310 Q640 300 680 320 L690 330 L600 330 Z" fill="#2a3042" /></g>}
          <rect x="420" y="380" width="60" height="12" rx="4" fill="#5a5c60" /><rect x="640" y="380" width="60" height="12" rx="4" fill="#5a5c60" />
          <rect x="910" y="400" width="40" height="44" rx="8" fill={naik ? '#fff4c8' : '#c8c8b8'} stroke={INK} strokeWidth="5" />
          <rect x="74" y="380" width="30" height="60" rx="6" fill={naik ? '#ff2418' : '#7a1410'} />{naik && <circle cx="89" cy="410" r="60" fill="#ff2418" opacity="0.2" />}
          <rect x="70" y="520" width="880" height="40" rx="12" fill="#3a3c40" stroke={INK} strokeWidth="6" />
        </g>
      </g>
    </svg>
  );
};
export default Mobil;
