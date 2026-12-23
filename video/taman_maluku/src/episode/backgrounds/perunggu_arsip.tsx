import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Tekstur perunggu tua menghijau (patina) dari dekat: lipatan jubah, noda hijau-biru, plakat nama berukir "VERBRAAK"
// di kaki patung, plus tulisan arsip tipis "TAMAN MALUKU BANDUNG — 1922" muncul gaya mesin tik.
const PerungguArsip: React.FC<AssetProps> = ({frame}) => {
  const txt = 'TAMAN MALUKU BANDUNG — 1922';
  const shown = txt.slice(0, Math.min(txt.length, Math.floor(frame / 3)));
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#3c4a3a" />
      {/* lipatan jubah perunggu */}
      {[0, 1, 2, 3, 4, 5].map((i) => (
        <path key={i} d={`M${80 + i * 180} 0 Q${40 + i * 180} 500 ${110 + i * 180} 1000`} stroke={i % 2 ? '#2a3628' : '#5a7058'} strokeWidth="70" fill="none" opacity="0.7" />
      ))}
      {/* patina */}
      {[[200, 300, 120], [760, 520, 160], [420, 820, 100], [900, 200, 90], [120, 900, 80]].map(([x, y, r], i) => (
        <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.6} fill="#6fa08a" opacity="0.35" />
      ))}
      {/* dudukan batu */}
      <rect x="0" y="1000" width="1080" height="920" fill="#77726a" />
      {Array.from({length: 7}, (_, r) => <line key={r} x1="0" y1={1000 + r * 140} x2="1080" y2={1000 + r * 140} stroke="#4e4a44" strokeWidth="6" />)}
      <rect x="0" y="990" width="1080" height="40" fill="#5e5a54" stroke={INK} strokeWidth="8" />
      {/* plakat */}
      <rect x="200" y="1120" width="680" height="300" rx="10" fill="#4a5c48" stroke={INK} strokeWidth="12" />
      <rect x="225" y="1145" width="630" height="250" rx="6" fill="none" stroke="#8aa884" strokeWidth="5" />
      <text x="540" y="1300" textAnchor="middle" fontFamily="Georgia, serif" fontWeight="700" fontSize="92" fill="#22301e" letterSpacing="10">VERBRAAK</text>
      <text x="540" y="1296" textAnchor="middle" fontFamily="Georgia, serif" fontWeight="700" fontSize="92" fill="#a8c4a0" opacity="0.35" letterSpacing="10">VERBRAAK</text>
      <rect width="1080" height="1920" fill="#000" opacity="0.3" />
      {/* tulisan arsip */}
      <rect x="80" y="560" width="920" height="110" fill="#000" opacity="0.5" />
      <text x="540" y="635" textAnchor="middle" fontFamily="Courier New, monospace" fontWeight="700" fontSize="50" fill="#e6dcc4" letterSpacing="3" opacity="0.9">{shown}</text>
    </svg>
  );
};
export default PerungguArsip;
