import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0d0b0b';
const PALE = '#b9b8ad', PALE_D = '#8a897f';

// Dua jari kurus pucat panjang berbuku-buku, kuku hitam runcing seperti cakar, keluar dari celah bawah pintu
// (tepi atas SVG) lalu merayap & meraba debu lantai. pose: meraba
const Jari: React.FC<AssetProps> = ({frame, fps}) => {
  const grow = Math.min(1, frame / (fps * 1.8));
  const ease = grow * grow * (3 - 2 * grow);
  const finger = (x0: number, dir: number, scale: number, k: number) => {
    const L = 230 * scale * (0.25 + 0.75 * ease);
    const sw = Math.sin(frame / 9 + k) * 6 * ease;
    // tiga ruas, makin ke ujung makin menekuk ke lantai
    const a1 = (dir * 22 + sw) * Math.PI / 180, a2 = (dir * 38 + sw * 1.4) * Math.PI / 180, a3 = (dir * 60 + sw * 2) * Math.PI / 180;
    const p0 = [x0, -6];
    const p1 = [p0[0] + Math.sin(a1) * L * 0.42, p0[1] + Math.cos(a1) * L * 0.42];
    const p2 = [p1[0] + Math.sin(a2) * L * 0.34, p1[1] + Math.cos(a2) * L * 0.34];
    const p3 = [p2[0] + Math.sin(a3) * L * 0.24, p2[1] + Math.cos(a3) * L * 0.24];
    const d = `M${p0[0]} ${p0[1]} L${p1[0]} ${p1[1]} L${p2[0]} ${p2[1]} L${p3[0]} ${p3[1]}`;
    const ang = (Math.atan2(p3[1] - p2[1], p3[0] - p2[0]) * 180) / Math.PI;
    return (
      <g key={k}>
        <path d={d} stroke={INK} strokeWidth="30" strokeLinecap="round" strokeLinejoin="round" fill="none" />
        <path d={d} stroke={PALE} strokeWidth="18" strokeLinecap="round" strokeLinejoin="round" fill="none" />
        {[p1, p2].map(([x, y], i) => (
          <g key={i}>
            <circle cx={x} cy={y} r="14" fill={PALE} stroke={INK} strokeWidth="6" />
            <path d={`M${x - 7} ${y - 3} q7 6 14 0`} stroke={PALE_D} strokeWidth="3" fill="none" strokeLinecap="round" />
          </g>
        ))}
        {/* kuku hitam runcing */}
        <path d="M-4 -10 Q34 -6 46 0 Q34 6 -4 10 Z" fill="#0a0808" stroke={INK} strokeWidth="4" transform={`translate(${p3[0]} ${p3[1]}) rotate(${ang})`} />
      </g>
    );
  };
  return (
    <svg width={420} height={300} viewBox="0 0 420 300" style={{overflow: 'visible'}}>
      {/* bayangan gelap yang ikut keluar dari celah */}
      <ellipse cx="210" cy="10" rx={140 * (0.4 + 0.6 * ease)} ry="26" fill="#000" opacity="0.55" />
      {finger(165, 1, 1, 1)}
      {finger(240, 1.6, 0.9, 2)}
    </svg>
  );
};
export default Jari;
