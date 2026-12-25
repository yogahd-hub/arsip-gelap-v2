import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {backgrounds, characters, props as propAssets} from '../episode/registry';
import {Atmos, gradeFilter, isDark} from './Atmos';
import {CoverView} from './Cover';
import {Fx} from './Fx';
import {anim, camera, enter} from './motion';
import {Subtitle} from './Subtitle';
import type {Element, EpisodeData, Scene, SceneTime, Shot, Timeline} from './types';

// Volume per efek, supaya efek tidak menabrak narasi.
const SFX_VOL: Record<string, number> = {stinger: 0.5, hit: 0.55, detak: 0.6, derit: 0.32, bisikan: 0.4, angin: 0.35, rumble: 0.45, whoosh: 0.45, pop: 0.5, ting: 0.4, jangkrik: 0.42};

const clean = (s: string) => s.toLowerCase().replace(/[^a-z0-9\u00C0-\u024F-]/g, '');

// Frame (di dalam adegan) saat kata `at` mulai diucapkan.
function startFrame(el: Element, t: SceneTime, fps: number) {
  if (!el.at) return 0;
  const key = clean(el.at);
  const w = t.words.find((x) => clean(x.w).includes(key));
  return w ? Math.max(0, Math.round(w.s * fps) - 3) : 0;
}

const Missing: React.FC<{name: string}> = ({name}) => (
  <div style={{padding: 20, background: '#ff00aa', color: '#fff', fontSize: 40, fontFamily: 'sans-serif'}}>BELUM DIGAMBAR: {name}</div>
);

const ElementView: React.FC<{el: Element; t: SceneTime; idx: number; sceneId: string; dur: number; off?: number}> = ({el, t, idx, sceneId, dur, off = 0}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const x = el.x ?? 540, y = el.y ?? 1300, sc = el.scale ?? 1;
  const f0 = Math.max(0, startFrame(el, t, fps) - off);
  const en = enter(el.enter, f, f0, fps);
  if (el.kind === 'fx') {
    if (f < f0) return null;
    return <div style={{position: 'absolute', inset: 0, opacity: en.opacity}}><Fx name={el.ref} f={f - f0} fps={fps} x={x} y={y} scale={sc} seed={`${sceneId}-${idx}`} /></div>;
  }
  const Comp = el.kind === 'character' ? characters[el.ref] : propAssets[el.ref];
  // gerak bibir: buka-tutup tiap 3 frame selama ada kata yang sedang diucapkan
  const sec = (f + off) / fps;
  const speaking = t.words.some((w) => sec >= w.s && sec <= w.e);
  let mouth = el.mouth ?? 'diam';
  if (el.talking || mouth === 'bicara') mouth = speaking && Math.floor(f / 3) % 2 === 0 ? 'bicara' : el.mouth === 'bicara' ? 'diam' : mouth;
  return (
    <div style={{position: 'absolute', left: x, top: y, zIndex: el.z ?? Math.round(y), opacity: en.opacity,
      transform: `translate(-50%, -100%) ${en.transform} scale(${(el.flip ? -1 : 1) * sc}, ${sc})`, transformOrigin: '50% 100%'}}>
      <div style={{transform: anim(el.anim, f, fps), transformOrigin: el.pivot === 'top' ? '50% 0%' : el.pivot === 'center' || el.anim === 'spin' || el.anim === 'pulse' ? '50% 50%' : '50% 100%'}}>
        {Comp ? <Comp frame={f} fps={fps} durationInFrames={dur} eyes={el.eyes} mouth={mouth} pose={el.pose} /> : <Missing name={`${el.kind}.${el.ref}`} />}
      </div>
    </div>
  );
};

// Satu shot: latar + kamera + elemen. Frame di sini dihitung dari awal shot.
const ShotLayer: React.FC<{sh: Shot; s: Scene; t: SceneTime; mood: string; off: number; len: number; idx: number}> = ({sh, s, t, mood, off, len, idx}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const Bg = backgrounds[sh.background];
  const c = sh.camera ?? {move: 'static'};
  const atF = c.at ? Math.max(0, startFrame({kind: 'fx', ref: '', at: c.at}, t, fps) + 3 - off) : undefined;
  const cam = camera(c.move, c.strength ?? 0.5, f, len, c.focus, atF);
  const flash = idx > 0 && sh.transition === 'flash' ? Math.max(0, 1 - f / 5) : 0;
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <AbsoluteFill style={{...cam, filter: gradeFilter(mood, f + off, s.id)}}>
        {Bg ? <Bg frame={f} fps={fps} durationInFrames={len} pose={sh.background_variant} /> : <Missing name={`backgrounds.${sh.background}`} />}
        {(sh.elements ?? []).map((el, i) => <ElementView key={i} el={el} t={t} idx={i} sceneId={`${s.id}-${idx}`} dur={len} off={off} />)}
      </AbsoluteFill>
      {flash > 0 && <AbsoluteFill style={{background: '#fff', opacity: flash}} />}
    </AbsoluteFill>
  );
};

const SceneView: React.FC<{s: Scene; t: SceneTime; mood: string}> = ({s, t, mood}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const wordFrame = (w?: string) => (w ? startFrame({kind: 'fx', ref: '', at: w}, t, fps) + 3 : 0);
  const shots: Shot[] = s.shots?.length ? s.shots : [{background: s.background, background_variant: s.background_variant, camera: s.camera, elements: s.elements}];
  // awal tiap shot = 2 frame sebelum kata pemicunya; selalu naik dan minimal 1 detik per shot
  const st: number[] = [];
  shots.forEach((sh, i) => {
    const want = i === 0 ? 0 : Math.max(0, wordFrame(sh.at) - 2);
    st.push(i === 0 ? 0 : Math.min(t.frames - 1, Math.max(st[i - 1] + fps, want)));
  });
  const trans = s.transition ?? 'cut';
  const flash = trans === 'flash' ? Math.max(0, 1 - f / 6) : 0;
  const fade = trans === 'fade' ? Math.max(0, 1 - f / 9) : 0;
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#111'}}>
      {shots.map((sh, i) => {
        const end = i + 1 < shots.length ? st[i + 1] : t.frames;
        return <Sequence key={i} from={st[i]} durationInFrames={Math.max(1, end - st[i])} layout="none">
          <ShotLayer sh={sh} s={s} t={t} mood={mood} off={st[i]} len={Math.max(1, end - st[i])} idx={i} />
        </Sequence>;
      })}
      <Atmos mood={mood} f={f} seed={s.id} />
      <Subtitle words={t.words} t={f / fps} horror={isDark(mood)} />
      {flash > 0 && <AbsoluteFill style={{background: '#fff', opacity: flash}} />}
      {fade > 0 && <AbsoluteFill style={{background: '#000', opacity: fade}} />}
      <Audio src={staticFile(t.audio)} />
      {(s.sfx ?? '').split('+').includes('jangkrik') && (() => { const end = Math.max(6, wordFrame(s.sfx_at) || t.frames); return (
        <Sequence from={0} durationInFrames={end} layout="none"><Audio src={staticFile('audio/sfx_jangkrik.wav')}
          volume={(f) => SFX_VOL.jangkrik * Math.min(1, f / 8, (end - f) / 2)} /></Sequence>); })()}
      <Sequence from={wordFrame(s.sfx_at)} layout="none">{(s.sfx ?? 'none').split('+').filter((x) => x && x !== 'none' && x !== 'jangkrik').map((x) => <Audio key={x} src={staticFile(`audio/sfx_${x}.wav`)} volume={SFX_VOL[x] ?? 0.55} />)}</Sequence>
    </AbsoluteFill>
  );
};

// Komposisi untuk memotret satu opsi sampul (thumbnail) sebagai gambar diam.
// Judul + nomor part. Part dari `part`, atau dari ujung judul ("Sandal Terbalik — Part 1").
const judulPart = (ep: EpisodeData): [string, string] => {
  const j = ep.title ?? '';
  const m = j.match(/\W*\bpart\s*(\w+)\)?\s*$/i);
  return [ep.judul_pendek || (m ? j.slice(0, m.index) : j).trim(), String(ep.part ?? m?.[1] ?? '')];
};

// Watermark kiri atas sepanjang video: ARSIP GELAP · PART n, lalu judul (maksimal 2 baris).
const Watermark: React.FC<{ep: EpisodeData}> = ({ep}) => {
  const [judul, part] = judulPart(ep);
  return (
    <div style={{position: 'absolute', top: 130, left: 56, width: 660, fontFamily: 'Poppins, sans-serif', fontWeight: 700, color: '#fff', opacity: 0.62, textShadow: '0 3px 6px rgba(0,0,0,0.9)'}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 12, fontSize: 28, letterSpacing: 5, lineHeight: '40px'}}>
        <span>{ep.watermark}</span>
        {part && <span style={{background: '#be1818', borderRadius: 10, padding: '0 14px', letterSpacing: 0, fontWeight: 800, textShadow: 'none'}}>PART {part}</span>}
      </div>
      <div style={{fontSize: 34, lineHeight: '44px', marginTop: 4, display: '-webkit-box', WebkitBoxOrient: 'vertical', WebkitLineClamp: 2, overflow: 'hidden'}}>{judul}</div>
    </div>
  );
};

export const CoverStill: React.FC<{ep: EpisodeData | null; i: number}> = ({ep, i}) => {
  const c = i < 0 ? ep?.cover : ep?.cover_options?.[i];
  if (!ep || !c) return <AbsoluteFill style={{background: '#222'}} />;
  return <CoverView c={c} mood={ep.mood} still />;
};

export const Episode: React.FC<{ep: EpisodeData | null; tl: Timeline | null}> = ({ep, tl}) => {
  if (!ep || !tl) return <AbsoluteFill style={{background: '#222', color: '#fff', fontSize: 50, padding: 80}}>Jalankan scripts/tts.py dulu.</AbsoluteFill>;
  const coverF = ep.cover ? Math.round((ep.cover_seconds ?? 0.8) * 30) : 0;
  let from = coverF;
  const base = isDark(ep.mood) ? 0.2 : 0.13;
  const starts: number[] = [];
  tl.scenes.reduce((a, sc) => { starts.push(a); return a + sc.frames; }, 0);
  const level = (i: number) => {
    const m = ep.scenes[i]?.music ?? 'normal';
    return m === 'hening' ? 0 : m === 'redup' ? base * 0.35 : base;
  };
  const bgmVol = (frAll: number) => {
    const fr = frAll - coverF;
    if (fr < 0) return 0;
    let i = starts.findIndex((st, k) => fr >= st && fr < st + tl.scenes[k].frames);
    if (i < 0) i = starts.length - 1;
    const into = fr - starts[i];
    const prev = i > 0 ? level(i - 1) : level(i);
    return into < 8 ? prev + (level(i) - prev) * (into / 8) : level(i);
  };
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {ep.cover && <Sequence durationInFrames={coverF}><CoverView c={ep.cover} mood={ep.mood} /></Sequence>}
      <Sequence from={coverF} layout="none"><Audio src={staticFile('audio/bgm.wav')} volume={(f) => bgmVol(f + coverF)} /></Sequence>
      {ep.scenes.map((s, i) => {
        const t = tl.scenes[i];
        const at = from;
        from += t.frames;
        return <Sequence key={s.id} from={at} durationInFrames={t.frames}><SceneView s={s} t={t} mood={ep.mood} /></Sequence>;
      })}
      {ep.watermark && <Sequence from={coverF} layout="none"><Watermark ep={ep} /></Sequence>}
    </AbsoluteFill>
  );
};
