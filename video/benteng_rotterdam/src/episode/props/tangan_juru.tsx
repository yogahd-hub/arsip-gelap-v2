import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#060606';
// Tangan juru kunci (pria tua, kemeja batik cokelat lengan panjang) dari kiri bawah, telunjuk menunjuk pelan ke dinding belakang.
const TanganJuru: React.FC<AssetProps> = ({frame: f}) => {
  const mv = Math.min(1, f / 30) * 30;
  return (
    <svg width={700} height={600} viewBox="0 0 700 600">
      <g transform={`translate(${mv} ${-mv * 0.4})`}>
        <path d="M-40 620 Q120 420 300 330 L360 420 Q200 520 80 640 Z" fill="#6a4426" stroke={INK} strokeWidth="9" />
        {[0, 1, 2].map((i) => <path key={i} d={`M${40 + i * 70} ${560 - i * 50} q30 -20 50 0`} stroke="#c8963a" strokeWidth="8" fill="none" />)}
        <path d="M300 330 Q360 290 420 300 Q440 340 400 380 Q370 410 340 420 Z" fill="#a87650" stroke={INK} strokeWidth="8" />
        <path d="M410 310 L600 240" stroke="#a87650" strokeWidth="34" strokeLinecap="round" />
        <path d="M410 310 L600 240" stroke={INK} strokeWidth="42" strokeLinecap="round" opacity="0.15" />
        {[0, 1, 2].map((i) => <path key={i} d={`M${400 - i * 10} ${340 + i * 22} q30 6 34 30`} stroke="#a87650" strokeWidth="26" fill="none" strokeLinecap="round" />)}
        <path d="M570 248 l12 -4" stroke="#6a4a30" strokeWidth="6" />
      </g>
    </svg>
  );
};
export default TanganJuru;
