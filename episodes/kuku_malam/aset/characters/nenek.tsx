import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#050507';

// Nenek berkebaya & berkain, rambut disanggul. pose: siluet (hampir hitam pekat dengan garis cahaya
// lampu lorong di tepi tubuh; hanya mata pucat yang menatap tajam ke dalam kamar).
const Nenek: React.FC<AssetProps> = ({frame}) => {
  const rim = '#f2c36b';
  const breath = Math.sin(frame / 20) * 3;
  const body = 'M150 300 Q240 280 330 300 L350 520 Q360 560 340 600 L360 790 H120 L140 600 Q120 560 130 520 Z';
  return (
    <svg width={480} height={820} viewBox="0 0 480 820" style={{overflow: 'visible'}}>
      <ellipse cx="240" cy="808" rx="150" ry="14" fill="#000" opacity="0.4" />
      <g transform={`translate(0 ${breath * 0.3})`}>
        {/* garis cahaya di tepi (rim light) */}
        <path d={body} fill="none" stroke={rim} strokeWidth="18" opacity="0.55" />
        <ellipse cx="240" cy="185" rx="88" ry="98" fill="none" stroke={rim} strokeWidth="16" opacity="0.5" />
        <circle cx="240" cy="78" r="44" fill="none" stroke={rim} strokeWidth="12" opacity="0.5" />
        {/* tubuh: kebaya + kain */}
        <path d={body} fill="#0c0b10" stroke={INK} strokeWidth="9" strokeLinejoin="round" />
        <path d="M140 600 H340" stroke="#17151d" strokeWidth="10" />
        <path d="M200 300 L240 420 L280 300" fill="none" stroke="#17151d" strokeWidth="8" />
        {/* lengan menempel di sisi tubuh */}
        <path d="M150 320 Q110 450 140 560" stroke="#0c0b10" strokeWidth="40" strokeLinecap="round" fill="none" />
        <path d="M330 320 Q370 450 340 560" stroke="#0c0b10" strokeWidth="40" strokeLinecap="round" fill="none" />
        {/* kepala + sanggul */}
        <rect x="215" y="255" width="50" height="50" fill="#0c0b10" />
        <ellipse cx="240" cy="185" rx="88" ry="98" fill="#0d0c12" stroke={INK} strokeWidth="9" />
        <circle cx="240" cy="78" r="44" fill="#0d0c12" stroke={INK} strokeWidth="8" />
        <path d="M160 150 Q240 90 320 150" stroke="#1d1b24" strokeWidth="10" fill="none" />
        {/* mata pucat menyipit tajam */}
        {[-38, 38].map((dx) => (
          <g key={dx}>
            <path d={`M${240 + dx - 22} 190 Q${240 + dx} 176 ${240 + dx + 22} 190 Q${240 + dx} 200 ${240 + dx - 22} 190 Z`} fill="#dfe4d0" />
            <circle cx={240 + dx * 0.9} cy="189" r="6" fill="#050507" />
            <path d={dx < 0 ? `M${240 + dx - 26} 168 L${240 + dx + 22} 178` : `M${240 + dx - 22} 178 L${240 + dx + 26} 168`} stroke="#050507" strokeWidth="9" strokeLinecap="round" />
          </g>
        ))}
        <path d="M220 248 Q240 240 260 248" stroke="#2a2830" strokeWidth="5" fill="none" strokeLinecap="round" />
      </g>
    </svg>
  );
};
export default Nenek;
