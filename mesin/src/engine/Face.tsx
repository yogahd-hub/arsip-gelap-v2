import React from 'react';
import type {Eyes as EyeT, Mouth as MouthT} from './types';

// Mata + alis standar. Dipakai di dalam <svg> karakter supaya ekspresi semua karakter seragam.
// cx, cy = titik tengah di antara dua mata; gap = jarak antar pusat mata; r = jari-jari mata.
export const Eyes: React.FC<{type?: EyeT; cx: number; cy: number; gap?: number; r?: number; frame?: number; ink?: string}> = ({
  type = 'normal', cx, cy, gap = 70, r = 20, frame = 0, ink = '#141414',
}) => {
  // kedip ±3,5 detik sekali; tidak berkedip saat kaget/takut supaya ekspresi tidak tertangkap terpejam
  const blink = !['tutup', 'kaget', 'takut'].includes(type) && frame % 105 >= 100;
  const sw = Math.max(5, r * 0.32);
  const one = (side: -1 | 1) => {
    const x = cx + (side * gap) / 2;
    if (blink || type === 'tutup') return <path d={`M${x - r} ${cy} Q${x} ${cy + r * 0.8} ${x + r} ${cy}`} stroke={ink} strokeWidth={sw} fill="none" strokeLinecap="round" />;
    if (type === 'senang') return <path d={`M${x - r} ${cy + r * 0.3} Q${x} ${cy - r * 0.9} ${x + r} ${cy + r * 0.3}`} stroke={ink} strokeWidth={sw} fill="none" strokeLinecap="round" />;
    if (type === 'sipit') return <path d={`M${x - r} ${cy} L${x + r} ${cy}`} stroke={ink} strokeWidth={sw * 1.1} strokeLinecap="round" />;
    const big = type === 'kaget' || type === 'takut' ? 1.35 : 1;
    const pr = type === 'kaget' || type === 'takut' ? r * 0.28 : r * 0.5;
    return (
      <g>
        <ellipse cx={x} cy={cy} rx={r * big} ry={r * big * 1.15} fill="#fff" stroke={ink} strokeWidth={sw} />
        <circle cx={x + (type === 'takut' ? side * -r * 0.25 : 0)} cy={cy + (type === 'marah' ? r * 0.2 : 0)} r={pr} fill={ink} />
      </g>
    );
  };
  const brow = (side: -1 | 1) => {
    const x = cx + (side * gap) / 2, y = cy - r * 1.9;
    let d = `M${x - r} ${y} Q${x} ${y - r * 0.4} ${x + r} ${y}`;
    if (type === 'marah') d = side < 0 ? `M${x - r} ${y - r * 0.5} L${x + r} ${y + r * 0.4}` : `M${x - r} ${y + r * 0.4} L${x + r} ${y - r * 0.5}`;
    if (type === 'takut') d = side < 0 ? `M${x - r} ${y + r * 0.3} L${x + r} ${y - r * 0.5}` : `M${x - r} ${y - r * 0.5} L${x + r} ${y + r * 0.3}`;
    if (type === 'kaget') d = `M${x - r} ${y - r * 0.5} Q${x} ${y - r * 1.2} ${x + r} ${y - r * 0.5}`;
    return <path d={d} stroke={ink} strokeWidth={sw * 1.1} fill="none" strokeLinecap="round" />;
  };
  return <g>{brow(-1)}{brow(1)}{one(-1)}{one(1)}</g>;
};

// Mulut standar. cx, cy = tengah mulut; w = lebar.
export const Mouth: React.FC<{type?: MouthT; cx: number; cy: number; w?: number; ink?: string}> = ({type = 'diam', cx, cy, w = 60, ink = '#141414'}) => {
  const h = w / 2, sw = Math.max(5, w * 0.1);
  const inside = '#7a1f2b', tongue = '#e86a6a';
  switch (type) {
    case 'bicara':
      return <g><ellipse cx={cx} cy={cy} rx={h * 0.75} ry={h * 0.6} fill={inside} stroke={ink} strokeWidth={sw} /><ellipse cx={cx} cy={cy + h * 0.3} rx={h * 0.4} ry={h * 0.2} fill={tongue} /></g>;
    case 'teriak':
      return <g><ellipse cx={cx} cy={cy + h * 0.2} rx={h * 0.85} ry={h * 1.1} fill={inside} stroke={ink} strokeWidth={sw} /><ellipse cx={cx} cy={cy + h * 0.8} rx={h * 0.5} ry={h * 0.28} fill={tongue} /></g>;
    case 'senyum':
      return <path d={`M${cx - h} ${cy - h * 0.2} Q${cx} ${cy + h * 0.9} ${cx + h} ${cy - h * 0.2}`} stroke={ink} strokeWidth={sw} fill="none" strokeLinecap="round" />;
    case 'cemberut':
      return <path d={`M${cx - h} ${cy + h * 0.4} Q${cx} ${cy - h * 0.6} ${cx + h} ${cy + h * 0.4}`} stroke={ink} strokeWidth={sw} fill="none" strokeLinecap="round" />;
    case 'takut':
      return <path d={`M${cx - h} ${cy} q${h / 4} ${-h / 3} ${h / 2} 0 t${h / 2} 0 t${h / 2} 0 t${h / 2} 0`} stroke={ink} strokeWidth={sw * 0.9} fill="none" strokeLinecap="round" />;
    default:
      return <path d={`M${cx - h * 0.6} ${cy} L${cx + h * 0.6} ${cy}`} stroke={ink} strokeWidth={sw} strokeLinecap="round" />;
  }
};
