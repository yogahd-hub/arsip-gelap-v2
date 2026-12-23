import React from 'react';
import type {AssetProps} from '../../engine/types';

// Mobil boks pengiriman putih kusam (tampak samping menghadap kanan) — pose melaju (roda berputar, getar, garis angin) | diam (mesin idle bergetar halus,
// lampu sorot menyala, asap knalpot, pintu sopir terbuka) | mundur (bergeser ke kiri, lampu mundur putih + rem merah) 1000x700.
// belakang (tampak belakang, lampu rem merah, mengecil menjauh, 700x700).
const INK = '#05070a';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const Mobil: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const p = pose ?? 'melaju';
  if (p === 'belakang') {
    const s = 1 - ease(T) * 0.75; const y = -ease(T) * 260; const v = Math.sin(f * 2) * 2;
    return (
      <svg width={700} height={700} viewBox="0 0 700 700">
        <g transform={`translate(350 ${640 + y}) scale(${s}) translate(-350 -640) translate(0 ${v})`}>
          <ellipse cx="350" cy="660" rx="260" ry="26" fill="#000" opacity="0.5" />
          <rect x="120" y="180" width="460" height="400" rx="20" fill="#cfcfc6" stroke={INK} strokeWidth="8" />
          <path d="M350 190 V570" stroke="#9a9a92" strokeWidth="6" /><rect x="300" y="360" width="40" height="14" fill="#5a5a56" /><rect x="360" y="360" width="40" height="14" fill="#5a5a56" />
          {[150, 520].map((x) => <g key={x}><rect x={x} y="470" width="34" height="70" rx="6" fill="#ff2a1a" /><circle cx={x + 17} cy="505" r="70" fill="#ff2a1a" opacity={0.2 + 0.05 * Math.sin(f / 3)} /></g>)}
          <rect x="110" y="580" width="480" height="50" rx="10" fill="#2a2c30" stroke={INK} strokeWidth="6" />
          <rect x="300" y="588" width="100" height="32" fill="#e8e0b0" />
          {[160, 540].map((x) => <rect key={'r' + x} x={x - 40} y="600" width="80" height="70" rx="12" fill="#121212" />)}
        </g>
      </svg>
    );
  }
  const mundur = p === 'mundur'; const melaju = p === 'melaju'; const v = Math.sin(f * (melaju ? 2 : 3)) * (melaju ? 3 : 1.5);
  const dx = mundur ? -ease(T) * 240 : 0; const spin = melaju ? f * 22 : mundur ? -f * 10 : 0;
  const Roda = ({x}: {x: number}) => <g transform={`translate(${x} 590) rotate(${spin})`}><circle r="78" fill="#111" stroke="#2e2e2e" strokeWidth="12" /><circle r="38" fill="#8a8a90" />{[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M0 0 L${Math.cos(i * 1.256) * 38} ${Math.sin(i * 1.256) * 38}`} stroke="#3a3a3e" strokeWidth="9" />)}</g>;
  return (
    <svg width={1000} height={700} viewBox="0 0 1000 700">
      <g transform={`translate(${dx} 0)`}>
        <ellipse cx="480" cy="672" rx="420" ry="22" fill="#000" opacity="0.5" />
        {melaju && [0, 1, 2, 3].map((i) => <path key={i} d={`M${-((f * 30 + i * 90) % 400)} ${260 + i * 70} h160`} stroke="#9ab0c8" strokeWidth="5" opacity="0.4" />)}
        {[0, 1, 2].map((i) => { const q = ((f / 16) + i / 3) % 1; return <ellipse key={'a' + i} cx={70 - q * 140} cy={600 - q * 40} rx={18 + q * 50} ry={12 + q * 26} fill="#c8c8c0" opacity={0.3 * (1 - q)} />; })}
        <Roda x={250} /><Roda x={760} />
        <g transform={`translate(0 ${v})`}>
          <rect x="80" y="160" width="560" height="400" rx="16" fill="#cfcfc6" stroke={INK} strokeWidth="8" />
          <rect x="80" y="160" width="560" height="400" rx="16" fill="#3a4a5a" opacity="0.08" />
          <text x="360" y="380" textAnchor="middle" fontFamily="Arial Black, Arial" fontWeight="900" fontSize="54" fill="#4a5a7a" opacity="0.8">EKSPEDISI</text>
          <path d="M640 260 H790 Q870 270 900 400 L920 560 H640 Z" fill="#dcdcd4" stroke={INK} strokeWidth="8" />
          <path d="M664 286 H780 Q840 296 862 400 H664 Z" fill="#0e1626" stroke={INK} strokeWidth="6" />
          {!mundur && <><circle cx="760" cy="350" r="36" fill="#141210" /><rect x="736" y="380" width="50" height="60" fill="#1e2c48" /></>}
          <path d="M680 450 V556" stroke="#9a9a92" strokeWidth="5" /><rect x="700" y="470" width="40" height="10" rx="4" fill="#5a5a56" />
          <rect x="890" y="430" width="34" height="50" rx="8" fill="#fff4c8" stroke={INK} strokeWidth="5" />
          {!mundur && <path d="M924 440 L1000 400 L1000 520 L924 470 Z" fill="#ffe6a0" opacity={0.5 + 0.1 * Math.sin(f / 3)} />}
          <rect x="60" y="440" width="26" height="60" rx="6" fill={mundur ? '#ffffff' : '#ff2a1a'} /><circle cx="73" cy="470" r="50" fill={mundur ? '#ffffff' : '#ff2a1a'} opacity="0.2" />
          <rect x="60" y="540" width="880" height="34" rx="10" fill="#2a2c30" stroke={INK} strokeWidth="6" />
        </g>
      </g>
    </svg>
  );
};
export default Mobil;
