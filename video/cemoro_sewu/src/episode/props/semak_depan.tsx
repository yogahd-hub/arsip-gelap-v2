import React from 'react';
import type {AssetProps} from '../../engine/types';

// Semak tinggi basah di latar depan (1080x1920, sepertiga bawah), bergoyang & menetes, menutup setengah badan genderuwo.
const Semak: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    {Array.from({length: 22}, (_, i) => { const x = i * 52; return <g key={i} transform={`rotate(${Math.sin(f / 10 + i) * 5} ${x} 1920)`}>
      {[0, 1, 2].map((j) => <path key={j} d={`M${x} 1920 q${(j - 1) * 60} -400 ${(j - 1) * 110 + Math.sin(f / 9 + i) * 10} -${620 + ((i * 7 + j * 3) % 5) * 70}`} stroke={(i + j) % 2 ? '#1e3a26' : '#0e2214'} strokeWidth={34 - j * 6} strokeLinecap="round" fill="none" />)}
    </g>; })}
    {Array.from({length: 8}, (_, i) => <circle key={'d' + i} cx={60 + i * 130} cy={1300 + ((f * 4 + i * 90) % 600)} r="6" fill="#c8d8c8" opacity="0.6" />)}
    <rect x="0" y="1750" width="1080" height="170" fill="#0a1a10" />
  </svg>
);
export default Semak;
