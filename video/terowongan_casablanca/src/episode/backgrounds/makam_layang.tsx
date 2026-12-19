import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0e1210';
const NEON = '#6dffb0', KUNING = '#f2e6a6';

// Kawasan di atas terowongan: pose 'layang' (dari atas: jalan layang beton dengan bayangan pohon tua raksasa menjulang
// di atasnya) | 'nisan' (close-up nisan batu kuno berlumut di balik pagar besi di sisi gelap jalan).
const MakamLayang: React.FC<AssetProps> = ({frame: f, pose}) => {
  const sw = Math.sin(f / 30) * 12;
  if (pose === 'nisan') return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#06080a" />
      <ellipse cx="900" cy="300" rx="260" ry="200" fill={KUNING} opacity="0.12" />
      <path d="M0 1300 Q400 1240 1080 1300 V1920 H0 Z" fill="#141a12" />
      {/* rumput */}
      {Array.from({length: 30}, (_, i) => <path key={i} d={`M${i * 38} 1320 l${-8 + (i % 3) * 8} -60`} stroke="#2a3a22" strokeWidth="6" />)}
      {/* nisan batu kuno */}
      <g transform="translate(540 1330)">
        <path d="M-200 0 V-520 Q-200 -700 0 -720 Q200 -700 200 -520 V0 Z" fill="#6a6a62" stroke={INK} strokeWidth="12" />
        <path d="M-200 -300 Q-120 -380 -60 -300 Q-20 -240 -200 -180 Z M200 -560 Q120 -640 60 -560 Q100 -480 200 -460 Z" fill="#3e6a32" opacity="0.85" />
        <path d="M-120 -520 H120 M-140 -440 H140 M-100 -360 H100" stroke="#4a4a44" strokeWidth="14" strokeLinecap="round" />
        <path d="M-40 -660 L-20 -560 L-60 -470 M60 -200 L90 -120" stroke={INK} strokeWidth="7" fill="none" />
        <rect x="-240" y="-30" width="480" height="40" fill="#5a5a52" stroke={INK} strokeWidth="10" />
      </g>
      {/* pagar besi di depan */}
      <rect x="0" y="560" width="1080" height="26" fill="#1a1c1c" stroke={INK} strokeWidth="6" />
      <rect x="0" y="1150" width="1080" height="26" fill="#1a1c1c" stroke={INK} strokeWidth="6" />
      {Array.from({length: 9}, (_, i) => (
        <g key={i}>
          <rect x={30 + i * 125} y="500" width="26" height="900" fill="#1a1c1c" stroke={INK} strokeWidth="5" />
          <path d={`M${43 + i * 125} 470 l-20 40 h40 Z`} fill="#1a1c1c" stroke={INK} strokeWidth="4" />
        </g>
      ))}
      <rect width="1080" height="1920" fill={NEON} opacity="0.04" />
      <rect width="1080" height="1920" fill="#000" opacity="0.25" />
    </svg>
  );
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#0c100c" />
      {/* tanah gelap & atap rumah dari atas */}
      {[[80, 200], [860, 1500], [120, 1600], [900, 260]].map(([x, y], i) => <rect key={i} x={x - 80} y={y - 80} width="160" height="160" fill="#3a2a22" stroke={INK} strokeWidth="6" />)}
      {/* jalan layang beton */}
      <rect x="320" y="0" width="440" height="1920" fill="#3e423e" stroke={INK} strokeWidth="10" />
      <rect x="300" y="0" width="24" height="1920" fill="#5a5e5a" /><rect x="756" y="0" width="24" height="1920" fill="#5a5e5a" />
      {Array.from({length: 12}, (_, i) => <rect key={i} x="532" y={i * 170} width="16" height="90" fill="#d8dcd8" opacity="0.4" />)}
      {[400, 1100, 1700].map((y) => <ellipse key={y} cx="540" cy={y} rx="200" ry="90" fill={KUNING} opacity="0.12" />)}
      {/* bayangan pohon tua menjulang */}
      <g transform={`translate(${sw} 0)`} opacity="0.85">
        <path d="M-80 1050 Q120 760 380 820 Q520 640 760 760 Q980 700 1160 900 Q1080 1100 880 1120 Q760 1300 520 1220 Q320 1340 140 1220 Q-60 1240 -80 1050 Z" fill="#020402" />
        {[[200, 960], [520, 900], [800, 980]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r="90" fill="#081008" />)}
      </g>
      <path d="M560 1130 Q600 1500 540 1920" stroke="#020402" strokeWidth="70" opacity="0.7" />
      <rect width="1080" height="1920" fill="#000" opacity="0.2" />
    </svg>
  );
};
export default MakamLayang;
