import React from 'react';
import type {AssetProps} from '../../engine/types';

// Bingkai ceruk dinding bata terowongan di latar depan (1080x1920): dinding bata gelap dengan lubang lengkung; sosok di belakang terlihat di dalam ceruk.
// Tetes air dari bibir ceruk, sorot senter berayun menyapu bata.
const Ceruk: React.FC<AssetProps> = ({frame: f}) => (
  <svg width={1080} height={1920} viewBox="0 0 1080 1920">
    <defs>
      <pattern id="cd-bt" width="90" height="44" patternUnits="userSpaceOnUse"><rect width="90" height="44" fill="#3a2418" /><path d="M0 22 H90 M0 44 H90 M45 0 V22 M0 22 V44 M90 22 V44" stroke="#1a0e08" strokeWidth="5" /></pattern>
      <mask id="cd-m"><rect width="1080" height="1920" fill="#fff" /><path d="M200 1500 L200 700 A340 300 0 0 1 880 700 L880 1500 Z" fill="#000" /></mask>
    </defs>
    <g mask="url(#cd-m)"><rect width="1080" height="1920" fill="url(#cd-bt)" /><rect width="1080" height="1920" fill="#000" opacity="0.35" /><ellipse cx={540 + Math.sin(f / 4) * 160} cy="900" rx="420" ry="380" fill="#ffe6a0" opacity="0.12" /></g>
    <path d="M200 1500 L200 700 A340 300 0 0 1 880 700 L880 1500" stroke="#0a0604" strokeWidth="14" fill="none" />
    {[300, 540, 780].map((x, i) => { const p = ((f / 20) + i * 0.33) % 1; return <ellipse key={x} cx={x} cy={480 + p * 400} rx="5" ry="10" fill="#c8dce8" opacity={0.7 * (1 - p)} />; })}
  </svg>
);
export default Ceruk;
