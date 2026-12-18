import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#1a1412';

// Serpihan potongan kuku: bulan sabit putih kekuningan.
// pose: diam | terseret (perlahan tertarik ke kanan, masuk ke gelap, bergetar sedikit lalu memudar)
const Kuku: React.FC<AssetProps> = ({frame, durationInFrames, pose = 'diam'}) => {
  let dx = 0, op = 1, wob = 0;
  if (pose === 'terseret') {
    const p = Math.min(1, Math.max(0, (frame - durationInFrames * 0.3) / (durationInFrames * 0.55)));
    const e = p * p;                                // makin lama makin cepat
    dx = e * 300; op = 1 - Math.max(0, (p - 0.65) / 0.35); wob = Math.sin(frame * 1.7) * 3 * (p > 0 && p < 1 ? 1 : 0);
  }
  return (
    <svg width={170} height={90} viewBox="0 0 170 90" style={{overflow: 'visible'}}>
      <g transform={`translate(${dx} ${wob}) rotate(${-8 + dx * 0.05} 85 60)`} opacity={op}>
        <ellipse cx="85" cy="82" rx="60" ry="6" fill="#000" opacity="0.35" />
        <path d="M14 46 Q85 92 156 46 Q150 62 85 72 Q20 62 14 46 Z" fill="#f1ead2" stroke={INK} strokeWidth="6" strokeLinejoin="round" />
        <path d="M40 60 Q85 76 130 60" stroke="#ffffff" strokeWidth="4" fill="none" strokeLinecap="round" opacity="0.8" />
      </g>
    </svg>
  );
};
export default Kuku;
