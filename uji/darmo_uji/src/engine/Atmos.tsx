import React from 'react';
import {AbsoluteFill, Img, random, staticFile} from 'remotion';

// Lapisan suasana untuk mood horor/tegang: warna dingin, pinggir gelap, grain film, kedip cahaya.
// Dipasang di atas gambar adegan, di bawah subtitle.
export const isDark = (mood?: string) => mood === 'horor' || mood === 'tegang';

// Filter warna untuk lapisan kamera (gambar adegan).
export const gradeFilter = (mood: string | undefined, f: number, seed: string) => {
  if (!isDark(mood)) return undefined;
  // kedip: sesekali cahaya turun sejenak, seperti lampu yang mau padam
  const r = random(`${seed}-fl-${Math.floor(f / 2)}`);
  const dip = r < 0.035 ? 0.55 : r < 0.07 ? 0.78 : 1;
  return `saturate(0.62) contrast(1.18) brightness(${(0.93 * dip).toFixed(3)}) hue-rotate(-10deg)`;
};

export const Atmos: React.FC<{mood?: string; f: number; seed: string}> = ({mood, f, seed}) => {
  if (!isDark(mood)) return null;
  const grain = Math.floor(random(`${seed}-g-${f}`) * 4);
  const ox = Math.floor(random(`${seed}-gx-${f}`) * 200), oy = Math.floor(random(`${seed}-gy-${f}`) * 200);
  const breathe = 0.82 + 0.08 * Math.sin(f / 38);
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      {/* rona biru-hijau dingin */}
      <AbsoluteFill style={{background: '#16324a', mixBlendMode: 'multiply', opacity: 0.3}} />
      {/* gelap dari atas, seperti ruang tanpa lampu */}
      <AbsoluteFill style={{background: 'linear-gradient(to bottom, rgba(0,0,0,0.45), rgba(0,0,0,0) 34%, rgba(0,0,0,0) 70%, rgba(0,0,0,0.5))'}} />
      {/* vignette yang "bernapas" */}
      <AbsoluteFill style={{background: `radial-gradient(ellipse 75% 60% at 50% 48%, rgba(0,0,0,0) 45%, rgba(0,0,0,${breathe}) 100%)`}} />
      {/* grain film */}
      <AbsoluteFill style={{overflow: 'hidden', opacity: 0.16, mixBlendMode: 'screen'}}>
        <Img src={staticFile(`fx/grain_${grain}.png`)} style={{position: 'absolute', left: -ox, top: -oy, width: 1280, height: 2120}} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
