import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {backgrounds, characters, props as propAssets} from '../episode/registry';
import {Atmos, gradeFilter} from './Atmos';
import {camera} from './motion';
import type {CoverSpec, Element} from './types';

// Sampul (thumbnail) di awal video. Gambar diambil dari aset episode pada "detik foto" tertentu
// (supaya animasi masuk sudah selesai), lalu judul besar ala thumbnail di zona aman atas-tengah.
const Piece: React.FC<{el: Element; f: number; fps: number}> = ({el, f, fps}) => {
  const Comp = el.kind === 'character' ? characters[el.ref] : propAssets[el.ref];
  if (!Comp) return null;
  const sc = el.scale ?? 1;
  return (
    <div style={{position: 'absolute', left: el.x ?? 540, top: el.y ?? 1300, zIndex: el.z ?? Math.round(el.y ?? 1300),
      transform: `translate(-50%, -100%) scale(${(el.flip ? -1 : 1) * sc}, ${sc})`, transformOrigin: '50% 100%'}}>
      <Comp frame={f} fps={fps} durationInFrames={f + 1} eyes={el.eyes} mouth={el.mouth} pose={el.pose} />
    </div>
  );
};

export const CoverView: React.FC<{c: CoverSpec; mood: string; still?: boolean}> = ({c, mood, still}) => {
  const fr = useCurrentFrame();
  const {fps} = useVideoConfig();
  const f = Math.round((c.photo_at ?? 3) * fps); // waktu "foto" untuk aset
  const Bg = backgrounds[c.background];
  const cam = camera(c.zoom ? 'push_in' : 'static', c.zoom ?? 0, 30, 30, c.focus);
  const pop = still ? 1 : Math.min(1, 0.85 + fr * 0.03);
  const top = c.text_y ?? 260;
  const lines = c.title;
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <AbsoluteFill style={{...cam, filter: gradeFilter(mood, 1, 'cover')}}>
        {Bg && <Bg frame={f} fps={fps} durationInFrames={f + 1} pose={c.background_variant} />}
        {(c.elements ?? []).map((el, i) => <Piece key={i} el={el} f={f} fps={fps} />)}
      </AbsoluteFill>
      <Atmos mood={mood} f={2} seed="cover" />
      {/* bayangan gelap di belakang teks supaya terbaca */}
      <AbsoluteFill style={{background: `linear-gradient(to bottom, rgba(0,0,0,0.0) ${Math.max(0, top - 120)}px, rgba(0,0,0,0.62) ${top + 60}px, rgba(0,0,0,0.62) ${top + 120 * lines.length + 60}px, rgba(0,0,0,0) ${top + 120 * lines.length + 240}px)`}} />
      <div style={{position: 'absolute', left: 60, right: 60, top, transform: `scale(${pop})`, transformOrigin: '50% 0%',
        textAlign: 'center', fontFamily: 'Poppins', fontWeight: 800, textTransform: 'uppercase'}}>
        {c.kicker && (
          <div style={{display: 'inline-block', background: '#d81f26', color: '#fff', fontSize: 46, padding: '6px 22px', borderRadius: 10,
            marginBottom: 22, letterSpacing: 1, transform: 'rotate(-2deg)'}}>{c.kicker}</div>
        )}
        {lines.map((ln, i) => (
          <div key={i} style={{fontSize: c.size ?? 118, lineHeight: 1.02, color: c.accent?.includes(i) ? '#ff2b2b' : '#fff',
            WebkitTextStroke: '16px #0a0a0a', paintOrder: 'stroke fill', textShadow: '0 10px 0 rgba(0,0,0,0.55)'}}>{ln}</div>
        ))}
      </div>
      {c.arrow && (
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <path d={`M${c.arrow.x1} ${c.arrow.y1} Q${(c.arrow.x1 + c.arrow.x2) / 2 + 120} ${(c.arrow.y1 + c.arrow.y2) / 2} ${c.arrow.x2} ${c.arrow.y2}`}
            stroke="#0a0a0a" strokeWidth="34" fill="none" strokeLinecap="round" />
          <path d={`M${c.arrow.x1} ${c.arrow.y1} Q${(c.arrow.x1 + c.arrow.x2) / 2 + 120} ${(c.arrow.y1 + c.arrow.y2) / 2} ${c.arrow.x2} ${c.arrow.y2}`}
            stroke="#ff2b2b" strokeWidth="20" fill="none" strokeLinecap="round" />
          <circle cx={c.arrow.x2} cy={c.arrow.y2} r="26" fill="#ff2b2b" stroke="#0a0a0a" strokeWidth="8" />
        </svg>
      )}
      {c.circle && (
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <ellipse cx={c.circle.x} cy={c.circle.y} rx={c.circle.r} ry={c.circle.r * 0.9} stroke="#0a0a0a" strokeWidth="26" fill="none" />
          <ellipse cx={c.circle.x} cy={c.circle.y} rx={c.circle.r} ry={c.circle.r * 0.9} stroke="#ff2b2b" strokeWidth="14" fill="none" />
        </svg>
      )}
    </AbsoluteFill>
  );
};
