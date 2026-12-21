import React from 'react';
import type {AssetProps} from '../../engine/types';

// Tangan sopir menggenggam gagang pintu kabin dari dalam (kepalan menutup gagang), lengan baju dari kanan bawah. 760x700, anchor bawah.
const INK = '#050505', KULIT = '#b07a52', KULIT_D = '#8a5a3a', BAJU = '#3a4a5a';
const Tangan: React.FC<AssetProps> = ({frame: f}) => {
  const tremble = Math.sin(f * 1.3) * 2;
  return (
    <svg width={760} height={700} viewBox="0 0 760 700">
      <g transform={`translate(${tremble} 0)`}>
        <path d="M760 700 L760 420 Q620 380 520 330 L420 420 Q560 520 600 700 Z" fill={BAJU} stroke={INK} strokeWidth="8" />
        {/* punggung tangan + kepalan */}
        <path d="M200 230 Q300 160 440 220 Q540 270 520 340 Q470 420 360 420 Q230 410 190 330 Z" fill={KULIT} stroke={INK} strokeWidth="8" />
        {[0, 1, 2, 3].map((i) => <g key={i}>
          <path d={`M${220 + i * 66} 250 Q${210 + i * 66} 320 ${236 + i * 66} 380`} stroke={KULIT_D} strokeWidth="6" fill="none" />
          <ellipse cx={236 + i * 66} cy={392} rx="30" ry="24" fill={KULIT} stroke={INK} strokeWidth="6" />
        </g>)}
        {/* ibu jari melingkar di atas */}
        <path d="M200 260 Q150 200 230 170 Q300 160 320 200" fill={KULIT} stroke={INK} strokeWidth="7" />
        {[0, 1, 2].map((i) => <path key={'u' + i} d={`M${290 + i * 50} 230 L${300 + i * 50} 300`} stroke={KULIT_D} strokeWidth="5" opacity="0.6" />)}
      </g>
    </svg>
  );
};
export default Tangan;
