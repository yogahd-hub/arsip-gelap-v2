import React from 'react';
import type {AssetProps} from '../../engine/types';

// Goa Belanda (Dago Pakar, Bandung) — "Ciri Geometri Utama": pintu masuk terowongan BETON kuno lengkung di tengah hutan pinus, lorong batu lurus gelap
// bercabang ke bekas sel-sel kecil kiri-kanan, dinding lembap meneteskan air, pantulan cahaya senter kuning tipis di lantai basah.
// Warna khas: abu-abu gelap batu basah + kuning redup lampu senter. SEMUA pose bergerak (tetes, senter berayun, debu, kabut, pinus bergoyang).
const INK = '#040404';
const BETON = '#6e6e68', BETON_D = '#46463f', BETON_L = '#8c8c84', BATU = '#3a3c3a', BATU_D = '#222422', BATU_L = '#5a5c58', PINUS = '#16261c', PINUS_L = '#24402c',
  TANAH = '#5a4a36', SENTER = '#ffe2a0', HITAM = '#060606', LUMUT = '#3a5230';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;

const Defs = () => <defs>
  <filter id="gb-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="26" /></filter>
  <radialGradient id="gb-sorot" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor={SENTER} stopOpacity="0.5" /><stop offset="1" stopColor={SENTER} stopOpacity="0" /></radialGradient>
  <pattern id="gb-beton" width="120" height="80" patternUnits="userSpaceOnUse"><rect width="120" height="80" fill={BETON} /><path d="M0 79 H120 M60 0 V80" stroke={BETON_D} strokeWidth="3" opacity="0.6" /><circle cx="30" cy="20" r="4" fill={BETON_D} opacity="0.5" /><circle cx="90" cy="56" r="6" fill={BETON_L} opacity="0.4" /></pattern>
  <pattern id="gb-batu" width="100" height="100" patternUnits="userSpaceOnUse"><rect width="100" height="100" fill={BATU} /><path d="M0 30 Q30 20 60 34 T100 28 M10 70 Q40 60 70 76 T100 70" stroke={BATU_D} strokeWidth="4" fill="none" /><circle cx="70" cy="50" r="6" fill={BATU_L} opacity="0.4" /></pattern>
</defs>;
const Pinus: React.FC<{x: number; y: number; s: number; f: number}> = ({x, y, s, f}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(f / 30 + x) * 1.2})`}>
  <rect x="-18" y="-900" width="36" height="900" fill="#2a1e14" />
  {[0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M0 ${-1000 + i * 130} L${-110 - i * 26} ${-820 + i * 130} L${110 + i * 26} ${-820 + i * 130} Z`} fill={i % 2 ? PINUS : PINUS_L} />)}
</g>;
const Tetes: React.FC<{f: number; xs: number[]; y0: number; h: number; sp?: number}> = ({f, xs, y0, h, sp = 18}) => <g>{xs.map((x, i) => { const p = md(f / sp + i * 0.37, 1); return <ellipse key={i} cx={x} cy={y0 + p * h} rx="5" ry="11" fill="#c8d8e4" opacity={0.75 * (1 - p * 0.6)} />; })}</g>;
// mulut beton lengkung: dinding beton tebal + lubang hitam
const Mulut: React.FC<{x: number; y: number; s: number; f: number}> = ({x, y, s, f}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <path d="M-560 0 L-560 -820 Q-280 -1000 0 -980 Q280 -1000 560 -820 L560 0 Z" fill="#2e3a2a" />
  <path d="M-420 0 L-420 -560 Q-420 -820 0 -840 Q420 -820 420 -560 L420 0 Z" fill="url(#gb-beton)" stroke={INK} strokeWidth="9" />
  <path d="M-290 0 L-290 -520 Q-290 -700 0 -710 Q290 -700 290 -520 L290 0 Z" fill={HITAM} />
  <rect x="-200" y="-800" width="400" height="60" fill={BETON_L} stroke={INK} strokeWidth="6" />
  <text x="0" y="-756" textAnchor="middle" fontFamily="Arial" fontWeight="700" fontSize="34" fill="#3a3a34">GOA BELANDA</text>
  {Array.from({length: 7}, (_, i) => <path key={i} d={`M${-380 + i * 120} -600 q${Math.sin(f / 18 + i) * 8} 160 ${Math.sin(f / 13 + i) * 12} ${220 + (i % 3) * 80}`} stroke={LUMUT} strokeWidth="10" fill="none" opacity="0.7" />)}
  {[-1, 1].map((sd) => <rect key={sd} x={sd * 330 - 30} y="-520" width="60" height="520" fill={LUMUT} opacity="0.4" />)}
  <Tetes f={f} xs={[-150, 60, 200]} y0={-700} h={680} />
</g>;
// lorong batu lurus dengan sel di sisi (kiri-kanan), titik hilang di tengah
const Lorong: React.FC<{f: number; vy?: number; terang?: number; sel?: boolean}> = ({f, vy = 840, terang = 1, sel = true}) => <g>
  <rect width="1080" height="1920" fill={HITAM} />
  <path d={`M0 0 L540 ${vy - 80} L1080 0 Z`} fill={BATU_D} opacity={terang} />
  <path d={`M0 0 L540 ${vy - 80} L540 ${vy + 60} L0 1920 Z`} fill="url(#gb-batu)" opacity={0.55 * terang} />
  <path d={`M1080 0 L540 ${vy - 80} L540 ${vy + 60} L1080 1920 Z`} fill="url(#gb-batu)" opacity={0.45 * terang} />
  <path d={`M0 1920 L540 ${vy + 60} L1080 1920 Z`} fill="#2a2a26" opacity={terang} />
  {sel && [0.5, 0.28, 0.16].map((t, i) => [-1, 1].map((sd) => { const x = 540 + sd * 540 * (1 - t) * 0.95; const hgt = 900 * (1 - t); const w = 160 * (1 - t); return <path key={i + '-' + sd} d={`M${x} ${vy + 60 - (vy + 60 - 1920) * (1 - t) * 0.05 - hgt * 0.15} l${-sd * w} ${-hgt * 0.06} v${-hgt * 0.7} l${sd * w} ${hgt * 0.06} Z`} fill="#000" opacity={0.9 * terang} />; }))}
  {Array.from({length: 10}, (_, i) => <ellipse key={'g' + i} cx={540 + Math.sin(i * 2.1) * 300 * (i / 10)} cy={vy + 100 + i * 100} rx={30 + i * 14} ry={4 + i * 2} fill="#a8b8c4" opacity={(0.12 + 0.08 * Math.sin(f / 7 + i)) * terang} />)}
</g>;

const GoaBelanda: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const m = pose ?? 'mulut_wide';
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920"><Defs />{c}</svg>;
  const Sorot = ({x, y, tx, ty, w = 1, o = 1}: {x: number; y: number; tx: number; ty: number; w?: number; o?: number}) => <g opacity={o}>
    <path d={`M${x} ${y} L${tx - 240 * w} ${ty} L${tx + 240 * w} ${ty} Z`} fill={SENTER} opacity={0.12 + 0.03 * Math.sin(f / 3)} />
    <ellipse cx={tx} cy={ty} rx={280 * w} ry={230 * w} fill="url(#gb-sorot)" />
    <ellipse cx={tx} cy={1700} rx={200 * w} ry="40" fill={SENTER} opacity="0.12" />
    {Array.from({length: 10}, (_, i) => { const p = md(f / 80 + i / 10, 1); return <circle key={i} cx={tx - 180 * w + ((i * 89) % (360 * w))} cy={ty + 200 - p * 600} r="3" fill={SENTER} opacity={0.6 * Math.sin(p * Math.PI)} />; })}
  </g>;

  if (m === 'mulut_wide' || m === 'mulut_jauh' || m === 'mulut_kosong' || m === 'gerbang') {
    const sc = m === 'gerbang' ? 1.25 : m === 'mulut_jauh' ? 0.55 : 0.9; const by = m === 'gerbang' ? 1560 : m === 'mulut_jauh' ? 1150 : 1380; const gelap = m === 'mulut_kosong' ? 0.4 : m === 'mulut_jauh' ? 0.05 : 0.2;
    return svg(<>
      <rect width="1080" height="1920" fill="#d8b888" />
      <circle cx="820" cy="360" r="160" fill="#f4d8a0" opacity="0.7" />
      {Array.from({length: 4}, (_, i) => <path key={'s' + i} d={`M${700 + i * 40} 0 L${300 + i * 120} 1920`} stroke="#fff4d0" strokeWidth="40" opacity="0.06" />)}
      {[60, 180, 900, 1020, 300, 780].map((x, i) => <Pinus key={i} x={x} y={by - (i > 3 ? 120 : 0) * sc} s={(i > 3 ? 0.7 : 1) * sc * 1.1} f={f + i * 13} />)}
      <Mulut x={540} y={by} s={sc} f={f} />
      <rect x="0" y={by} width="1080" height={1920 - by} fill={TANAH} />
      <path d={`M${540 - 280 * sc} ${by} L${540 + 280 * sc} ${by} L900 1920 L180 1920 Z`} fill="#6a5a44" />
      {Array.from({length: 26}, (_, i) => <ellipse key={'d' + i} cx={(i * 137) % 1080} cy={by + 40 + (i * 61) % (1880 - by)} rx="16" ry="5" fill={['#8a6a3a', '#6a4a2a', '#4a3a22'][i % 3]} />)}
      {Array.from({length: 6}, (_, i) => { const p = md(f / 110 + i / 6, 1); return <path key={'j' + i} d={`M${(i * 181) % 1080} ${p * 1920} l10 30`} stroke="#5a4a2a" strokeWidth="4" />; })}
      <rect width="1080" height="1920" fill="#0a0806" opacity={gelap} />
    </>);
  }

  if (m === 'papan') return svg(<>
    <rect width="1080" height="1920" fill="url(#gb-batu)" />
    <rect width="1080" height="1920" fill={LUMUT} opacity="0.35" />
    {Array.from({length: 8}, (_, i) => <ellipse key={i} cx={(i * 163) % 1080} cy={(i * 271) % 1920} rx="120" ry="60" fill={LUMUT} opacity="0.6" />)}
    <g transform={`rotate(${3 + Math.sin(f / 30) * 0.6} 540 800)`}>
      <rect x="160" y="560" width="760" height="460" rx="10" fill="#7a5a3a" stroke={INK} strokeWidth="10" />
      {[0, 1, 2, 3].map((i) => <path key={i} d={`M170 ${640 + i * 100} H910`} stroke="#5a3e26" strokeWidth="6" />)}
      <text x="540" y="700" textAnchor="middle" fontFamily="Arial Black, Arial" fontWeight="900" fontSize="64" fill="#e8dcc0">PERHATIAN</text>
      <text x="540" y="800" textAnchor="middle" fontFamily="Arial" fontWeight="700" fontSize="44" fill="#e8dcc0">JAGA SIKAP &amp; UCAPAN</text>
      <text x="540" y="880" textAnchor="middle" fontFamily="Arial" fontWeight="700" fontSize="44" fill="#e8dcc0">SELAMA DI DALAM GOA</text>
      <path d="M680 560 Q800 620 920 580 L920 1020 Q820 980 700 1020 Q720 780 680 560 Z" fill={LUMUT} opacity="0.75" />
    </g>
    <rect x="500" y="1020" width="80" height="900" fill="#5a4026" stroke={INK} strokeWidth="6" />
    <Tetes f={f} xs={[200, 900, 620]} y0={0} h={1900} sp={30} />
    <rect width="1080" height="1920" fill="#d8b888" opacity="0.08" />
  </>);

  if (m === 'lorong_senter' || m === 'lorong_lurus' || m === 'persimpangan' || m === 'deret_sel') {
    const senter = m !== 'lorong_lurus';
    return svg(<>
      <Lorong f={f} terang={senter ? 1 : 0.9} sel={m !== 'lorong_lurus'} />{!senter && <ellipse cx="540" cy="900" rx="420" ry="520" fill="url(#gb-sorot)" opacity="0.35" />}
      {m === 'persimpangan' && <><path d="M0 760 L200 820 L200 1520 L0 1700 Z" fill="#000" /><path d="M1080 760 L880 820 L880 1520 L1080 1700 Z" fill="#000" /><path d="M200 820 L200 1520" stroke={BATU_L} strokeWidth="10" /><path d="M880 820 L880 1520" stroke={BATU_L} strokeWidth="10" /></>}
      {senter && <Sorot x={480} y={2000} tx={540 + Math.sin(f / 22) * (m === 'deret_sel' ? 300 : 60)} ty={820} />}
      <Tetes f={f} xs={[260, 820, 420, 700]} y0={200} h={900} />
      <rect width="1080" height="1920" fill="#000" opacity="0.15" />
    </>);
  }

  if (m === 'tetes' || m === 'genangan' || m === 'senter_padam') {
    const gen = m === 'genangan'; const padam = m === 'senter_padam' ? 1 - ease((T - 0.4) / 0.4) : 1; const p = md(f / 36, 1); const ring = md(f / 36 - 0.6, 1);
    const getar = gen ? ease((T - 0.25) / 0.2) : 0;
    return svg(<>
      <rect width="1080" height="1920" fill={HITAM} />
      <g opacity={padam}>
        <rect width="1080" height="1300" fill="url(#gb-batu)" opacity="0.35" />
        <ellipse cx="540" cy="1100" rx="620" ry="760" fill="url(#gb-sorot)" opacity={padam * (m === 'senter_padam' ? 0.5 + 0.5 * Math.abs(Math.sin(f / 2)) : 1)} />
        {!gen && <><path d="M0 0 H1080 V220 Q700 320 540 260 Q380 320 0 240 Z" fill="#2a2a26" stroke={INK} strokeWidth="6" />{p < 0.6 ? <ellipse cx="540" cy={290 + Math.pow(p / 0.6, 2) * 1080} rx="22" ry="38" fill="#e8f2fa" stroke="#6a8aa0" strokeWidth="4" /> : <ellipse cx="540" cy="300" rx={10 + (p - 0.6) * 30} ry={14 + (p - 0.6) * 40} fill="#e8f2fa" />}</>}
        <rect x="0" y="1360" width="1080" height="560" fill="#3a3a36" />
        <ellipse cx="540" cy="1420" rx="300" ry="60" fill="#3a5266" stroke="#8aa4b8" strokeWidth="5" />
        {!gen && <ellipse cx="540" cy="1420" rx={20 + ring * 260} ry={4 + ring * 50} fill="none" stroke="#c8dce8" strokeWidth="5" opacity={0.7 * (1 - ring)} />}
        {gen && [0, 1, 2, 3].map((i) => <ellipse key={i} cx="540" cy="1420" rx={60 + i * 60} ry={12 + i * 11} fill="none" stroke="#c8dce8" strokeWidth="4" opacity={getar * (0.5 + 0.4 * Math.sin(f * 2 + i))} transform={`translate(${getar * Math.sin(f * 3) * 3} 0)`} />)}
        {!gen && <g><path d="M300 1720 Q290 1880 330 1920 H760 Q800 1880 760 1760 Q660 1680 560 1680 Z" fill="#5a3a22" stroke={INK} strokeWidth="8" /><path d="M310 1900 H770" stroke="#1a120a" strokeWidth="14" /></g>}
      </g>
      {m === 'senter_padam' && <g opacity={padam}><rect x="440" y="1500" width="200" height="420" rx="30" fill="#141414" stroke="#5a5a5a" strokeWidth="6" /><circle cx="540" cy="1520" r="60" fill="#fff4d0" opacity={padam} /></g>}
    </>);
  }

  if (m === 'sudut_retak') return svg(<>
    <rect width="1080" height="1920" fill="url(#gb-batu)" />
    <rect width="1080" height="1920" fill="#000" opacity="0.55" />
    <path d="M0 0 L620 700 L1080 0 Z" fill="#000" opacity="0.35" />
    <path d="M620 700 L620 1920" stroke="#000" strokeWidth="10" opacity="0.5" />
    <ellipse cx="620" cy="820" rx="400" ry="340" fill="url(#gb-sorot)" />
    <path d="M520 420 L560 560 L520 680 L600 820 L560 980 L640 1120" stroke="#0a0a08" strokeWidth="12" fill="none" /><path d="M560 560 L660 600 M600 820 L700 800" stroke="#0a0a08" strokeWidth="6" fill="none" />
    {Array.from({length: 6}, (_, i) => { const p = md(f / 26 + i / 6, 1); return <path key={i} d={`M${560 + i * 20} ${560 + p * 600} v40`} stroke="#c8dce8" strokeWidth="4" opacity={0.6 * (1 - p)} />; })}
    <ellipse cx="620" cy="1100" rx="140" ry="400" fill="#8aa4b8" opacity={0.1 + 0.05 * Math.sin(f / 6)} />
  </>);

  if (m === 'atas_dua') return svg(<>
    <rect width="1080" height="1920" fill={HITAM} />
    <path d="M380 0 L700 0 L700 760 L1080 760 L1080 1100 L700 1100 L700 1920 L380 1920 L380 1100 L0 1100 L0 760 L380 760 Z" fill="#26261f" />
    {Array.from({length: 12}, (_, i) => <path key={i} d={`M380 ${i * 170} H700`} stroke="#1a1a16" strokeWidth="6" />)}
    <ellipse cx="540" cy="930" rx="300" ry="280" fill="url(#gb-sorot)" opacity="0.6" />
    {[[480, 900, '#6a4a2a'], [610, 960, '#141416']].map(([x, y, c], i) => <g key={i} transform={`translate(${x} ${y})`}><ellipse cx="0" cy="40" rx="70" ry="40" fill={i ? '#1a1a1e' : '#6a4e30'} stroke={INK} strokeWidth="5" /><circle cx="0" cy="0" r="36" fill={c as string} stroke={INK} strokeWidth="5" /></g>)}
    <path d={`M500 880 L${360 + Math.sin(f / 30) * 6} 400 L${520 + Math.sin(f / 30) * 6} 380 Z`} fill={SENTER} opacity="0.15" />
    <Tetes f={f} xs={[440, 660]} y0={100} h={1700} sp={30} />
  </>);

  if (m === 'sel_ujung') return svg(<>
    <rect width="1080" height="1920" fill="url(#gb-batu)" />
    <rect width="1080" height="1920" fill="#000" opacity="0.6" />
    <path d="M560 500 L1000 420 L1000 1640 L560 1580 Z" fill="#000" />
    <path d="M560 500 L560 1580" stroke={BATU_L} strokeWidth="12" />
    <ellipse cx={780 + Math.sin(f / 16) * 30} cy="960" rx="260" ry="320" fill="url(#gb-sorot)" opacity={0.5 + 0.1 * Math.sin(f / 4)} />
    {ease((T - 0.5) / 0.3) > 0 && <g opacity={ease((T - 0.5) / 0.3) * 0.35}><ellipse cx="880" cy="900" rx="60" ry="80" fill="#d8d4c8" /><rect x="830" y="960" width="100" height="400" rx="40" fill="#d8d4c8" /></g>}
    <rect x="0" y="1600" width="1080" height="320" fill="#2a2a26" />
    <Tetes f={f} xs={[200, 460]} y0={200} h={1300} />
  </>);

  if (m === 'langit_sel') return svg(<>
    <rect width="1080" height="1920" fill={HITAM} />
    <path d="M-100 1920 L-100 1000 Q540 200 1180 1000 L1180 1920" fill="url(#gb-batu)" />
    <path d="M-100 1920 L-100 1000 Q540 200 1180 1000 L1180 1920" fill="#000" opacity="0.5" />
    <path d="M240 1920 L240 1200 Q540 880 840 1200 L840 1920 Z" fill="#000" />
    <ellipse cx={540 + Math.sin(f / 14) * 160} cy="760" rx="380" ry="260" fill="url(#gb-sorot)" />
    <Tetes f={f} xs={[380, 560, 720]} y0={500} h={1300} />
  </>);

  if (m === 'ambang_sel' || m === 'wajah_senter') return svg(<>
    <rect width="1080" height="1920" fill={HITAM} />
    <ellipse cx="540" cy={m === 'wajah_senter' ? 860 : 1000} rx="640" ry="720" fill="url(#gb-sorot)" opacity={0.75 + 0.08 * Math.sin(f / 3)} />
    {m === 'ambang_sel' && <rect x="0" y="1560" width="1080" height="360" fill="#2a2a26" />}
    <Tetes f={f} xs={[140, 940, 260]} y0={100} h={1700} />
  </>);

  if (m === 'lari') {
    const ph = f / 3;
    return svg(<>
      <Lorong f={f} vy={700} terang={0.6} sel={false} />
      <ellipse cx="540" cy="640" rx="60" ry="80" fill="#f4f0e0" /><circle cx="540" cy="640" r="220" fill="#f4f0e0" opacity="0.15" />
      {[0, 1].map((k) => { const sw = Math.sin(ph + k * Math.PI); const x = 380 + k * 300 + sw * 60; const lift = Math.max(0, sw) * 200; const y = 1600 - lift; return <g key={k}>
        <path d={`M${x - 50} 900 L${x - 60} ${y - 190} L${x + 70} ${y - 190} L${x + 60} 900 Z`} fill={k ? '#1a1a1e' : '#5a4430'} stroke={INK} strokeWidth="7" />
        <path d={`M${x - 80} ${y - 170} Q${x - 90} ${y} ${x - 60} ${y + 20} H${x + 180} Q${x + 210} ${y + 10} ${x + 190} ${y - 40} Q${x + 130} ${y - 120} ${x + 70} ${y - 170} Z`} fill={k ? '#c8c4b8' : '#3a2616'} stroke={INK} strokeWidth="7" />
        {[0, 1, 2].map((j) => <circle key={j} cx={x + j * 40} cy={y + 30 + md(f * 4 + j * 9, 30)} r="5" fill="#9ab0c0" opacity="0.6" />)}
      </g>; })}
    </>);
  }

  if (m === 'tiang_beton' || m === 'dinding_batu') return svg(<>
    {m === 'tiang_beton' ? <><rect width="1080" height="1920" fill="url(#gb-beton)" /><rect width="1080" height="1920" fill="#000" opacity="0.55" /><path d="M0 0 L1080 0 L1080 500 Q540 380 0 500 Z" fill="#1a1a16" /><ellipse cx="900" cy="900" rx="300" ry="500" fill="#f4e8c8" opacity="0.15" /></> : <><rect width="1080" height="1920" fill="url(#gb-batu)" /><rect width="1080" height="1920" fill="#000" opacity="0.45" /></>}
    <ellipse cx={540 + Math.sin(f / 5) * 140} cy="900" rx="500" ry="460" fill="url(#gb-sorot)" opacity="0.55" />
    <Tetes f={f} xs={[160, 920]} y0={200} h={1600} />
    <rect x="0" y="1700" width="1080" height="220" fill="#2a2a26" />
  </>);

  if (m === 'bangku_kayu') return svg(<>
    <rect width="1080" height="1920" fill="#d8b888" />
    {[80, 260, 820, 1000].map((x, i) => <Pinus key={i} x={x} y={1250} s={0.9} f={f + i * 9} />)}
    <Mulut x={540} y={1150} s={0.42} f={f} />
    <rect x="0" y="1150" width="1080" height="770" fill={TANAH} />
    {Array.from({length: 20}, (_, i) => <ellipse key={i} cx={(i * 137) % 1080} cy={1200 + (i * 61) % 700} rx="16" ry="5" fill={['#8a6a3a', '#6a4a2a'][i % 2]} />)}
    <rect x="150" y="1560" width="780" height="40" rx="6" fill="#7a5a3a" stroke={INK} strokeWidth="6" />
    <rect x="150" y="1500" width="780" height="20" rx="6" fill="#6a4a2e" stroke={INK} strokeWidth="5" />
    {[200, 880].map((x) => <rect key={x} x={x} y="1600" width="26" height="200" fill="#5a4026" stroke={INK} strokeWidth="5" />)}
    <rect width="1080" height="1920" fill="#1a0e08" opacity="0.18" />
  </>);

  if (m === 'jaket_meja' || m === 'saku') {
    const saku = m === 'saku';
    return svg(<>
      <rect width="1080" height="1920" fill="#4a3220" />
      {Array.from({length: 14}, (_, i) => <path key={i} d={`M0 ${i * 150 + 40} Q540 ${i * 150 + Math.sin(i) * 30} 1080 ${i * 150 + 60}`} stroke="#3a2618" strokeWidth="10" fill="none" />)}
      <circle cx="760" cy="300" r="700" fill="#ffd28a" opacity={0.12 + 0.03 * Math.sin(f / 8)} />
      {!saku && <g transform="rotate(-8 540 1000)"><path d="M260 520 Q540 460 820 520 L900 1500 Q540 1600 180 1500 Z" fill="#6a4e32" stroke={INK} strokeWidth="9" /><path d="M540 500 V1560" stroke="#4a3420" strokeWidth="8" />{[[300, 820], [780, 820]].map(([x, y], i) => <path key={i} d={`M${x - 90} ${y} h180 v20`} stroke="#3a2816" strokeWidth="10" fill="none" />)}{[0, 1, 2, 3, 4].map((i) => <circle key={i} cx="560" cy={620 + i * 180} r="12" fill="#2a1a0e" />)}<path d="M700 840 q40 20 60 60" stroke="#8a8a82" strokeWidth="6" fill="none" opacity="0.6" /></g>}
      {saku && <g><path d="M-40 -40 H1120 V1960 H-40 Z" fill="#6a4e32" /><path d="M140 600 H940 L900 1500 Q540 1560 180 1500 Z" fill="#5a4028" stroke={INK} strokeWidth="10" /><path d="M140 600 Q540 760 940 600" fill="#1a120a" stroke={INK} strokeWidth="9" />{Array.from({length: 40}, (_, i) => <circle key={i} cx={260 + (i * 37) % 560} cy={680 + (i * 23) % 120 + Math.sin(f / 10 + i) * 2} r={3 + (i % 3) * 3} fill="#9a9a92" />)}{Array.from({length: 8}, (_, i) => { const p = md(f / 40 + i / 8, 1); return <circle key={'d' + i} cx={300 + i * 60} cy={650 - p * 300} r="3" fill="#c8c8c0" opacity={0.6 * (1 - p)} />; })}</g>}
    </>);
  }

  if (m === 'jendela') {
    const muncul = ease((T - 0.2) / 0.15) * (1 - ease((T - 0.7) / 0.15));
    return svg(<>
      <rect width="1080" height="1920" fill="#120e0a" />
      <rect x="220" y="400" width="640" height="980" fill="#060a10" stroke="#6a4e32" strokeWidth="28" />
      <path d="M540 400 V1380 M220 890 H860" stroke="#6a4e32" strokeWidth="20" />
      {Array.from({length: 4}, (_, i) => <Pinus key={i} x={260 + i * 180} y={1380} s={0.5} f={f + i * 9} />)}
      <rect x="236" y="416" width="608" height="948" fill="#000" opacity="0.6" />
      <g opacity={muncul}><ellipse cx="700" cy="680" rx="110" ry="160" fill="#000" opacity="0.6" /><circle cx="670" cy="670" r="13" fill="#ff2a1a" /><circle cx="730" cy="670" r="13" fill="#ff2a1a" /><circle cx="700" cy="670" r="70" fill="#ff2a1a" opacity="0.12" /></g>
      <path d={`M200 380 Q${330 + Math.sin(f / 12) * 20} 900 ${210 + Math.sin(f / 10) * 30} 1440 L160 1440 L160 380 Z`} fill="#5a3a3a" opacity="0.85" />
      <circle cx="540" cy="1700" r="400" fill="#ffd28a" opacity="0.06" />
    </>);
  }

  return svg(<rect width="1080" height="1920" fill="#f0a" />);
};
export default GoaBelanda;
