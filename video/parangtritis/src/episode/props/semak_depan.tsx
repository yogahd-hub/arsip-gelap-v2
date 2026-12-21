import React from 'react';
import type {AssetProps} from '../../engine/types';

// Semak pantai gelap di latar depan (1080x1920, bawah & kiri-kanan bingkai), daun bergoyang ditiup angin laut.
const Semak: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    {Array.from({length: 26}, (_, i) => {
      const x = i < 9 ? i * 40 - 40 : i < 18 ? 760 + (i - 9) * 45 : 100 + (i - 18) * 120; const y = i < 18 ? 1200 + (i % 9) * 80 : 1700 + (i % 3) * 50;
      const r = Math.sin(f / 9 + i) * 8;
      return <g key={i} transform={`rotate(${r} ${x} ${y + 200})`}>
        {[0, 1, 2].map((j) => <ellipse key={j} cx={x + (j - 1) * 50} cy={y - j * 40} rx="90" ry="34" fill={(i + j) % 2 ? '#0a1612' : '#0e1e18'} stroke="#1c2e26" strokeWidth="3" transform={`rotate(${(j - 1) * 30 + r} ${x} ${y})`} />)}
      </g>;
    })}
    <rect x="0" y="1780" width="1080" height="140" fill="#08100c" />
  </svg>
);
export default Semak;
