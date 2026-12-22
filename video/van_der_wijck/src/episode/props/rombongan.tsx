import React from 'react';
import type {AssetProps} from '../../engine/types';
import Siswa from './siswa';

// Rombongan study tour (4 siswa) berjalan melintasi halaman dari kiri ke kanan, kaki & tangan berayun. 1080x1920, orang di sepertiga bawah.
const Rombongan: React.FC<AssetProps> = (p) => {
  const T = p.frame / Math.max(1, p.durationInFrames);
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      {[0, 1, 2, 3].map((i) => { const x = -200 + T * 700 + i * 170; const y = 1330 + (i % 2) * 40; const s = 0.26 + (i % 2) * 0.02; return (
        <g key={i} transform={`translate(${x} ${y}) scale(${s})`}>
          <Siswa {...p} frame={p.frame + i * 7} pose="jalan" />
        </g>); })}
    </svg>
  );
};
export default Rombongan;
