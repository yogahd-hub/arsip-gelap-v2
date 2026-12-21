import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#040404';
// Semak liar gelap di tepi tebing, di depan kamera (layar penuh, bagian bawah & sisi), daun bergoyang pelan.
const SemakDepan: React.FC<AssetProps> = ({frame: f}) => {
  const sw = Math.sin(f / 18) * 10;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      {[[-60, 1500, 360], [180, 1700, 300], [900, 1500, 380], [1120, 1200, 300], [-80, 1150, 260], [640, 1800, 280]].map(([x, y, r], i) => (
        <g key={i} transform={`translate(${(i % 2 ? sw : -sw)} 0)`}>
          <ellipse cx={x} cy={y} rx={r} ry={r * 0.8} fill={i % 2 ? '#0e1a10' : '#14241a'} stroke={INK} strokeWidth="8" />
          {Array.from({length: 10}, (_, j) => <path key={j} d={`M${x + Math.cos(j) * r * 0.6} ${y + Math.sin(j) * r * 0.5} q${30} ${-60} ${70} ${-50}`} stroke="#2a4422" strokeWidth="10" fill="none" />)}
        </g>
      ))}
    </svg>
  );
};
export default SemakDepan;
