import React from 'react';
import type {AssetProps} from '../../engine/types';

// Gunung Kemukus (Sragen) malam — dari "Ciri Geometri Utama": tangga batu menanjak di lereng bukit gelap diapit pohon tinggi rimbun,
// deretan warung tenda kayu berlampu bohlam kuning pucat kiri-kanan, makam tua beratap joglo kayu di puncak dengan kepulan asap kemenyan.
// Warna: kuning pucat lampu warung + putih pekat asap kemenyan. SEMUA pose bergerak.
const INK = '#050605';
const BATU = '#4a4c48', BATU_D = '#2a2c2a', BATU_L = '#6a6c66', POHON = '#0e1a12', POHON_L = '#1e3424', KAYU = '#4a3424', KAYU_L = '#6a4a30', TENDA = '#3a4a5a', KNG = '#ffe08a', ASAP = '#eef0ea', LANGIT = '#0a1222';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;

const Defs = () => <defs><filter id="km-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="24" /></filter><filter id="km-bl2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" /></filter></defs>;
const Asap: React.FC<{x: number; y: number; f: number; h?: number; o?: number; w?: number}> = ({x, y, f, h = 600, o = 0.5, w = 1}) => <g filter="url(#km-bl2)">
  {Array.from({length: 6}, (_, i) => { const p = md(f / 70 + i / 6, 1); return <ellipse key={i} cx={x + Math.sin(f / 20 + i * 1.3) * 40 * w * (0.3 + p)} cy={y - p * h} rx={(16 + p * 90) * w} ry={(12 + p * 50) * w} fill={ASAP} opacity={o * (1 - p)} />; })}
</g>;
const Kabut: React.FC<{y: number; f: number; o?: number}> = ({y, f, o = 0.25}) => <g opacity={o} filter="url(#km-bl)">
  <ellipse cx={md(f * 1.2, 1700) - 300} cy={y} rx="560" ry="90" fill="#aab4c0" />
  <ellipse cx={md(f * 0.8 + 800, 1700) - 300} cy={y + 120} rx="480" ry="70" fill="#aab4c0" />
</g>;
const Langit: React.FC<{f: number; h?: number}> = ({f, h = 1920}) => <g>
  <rect width="1080" height={h} fill={LANGIT} />
  {Array.from({length: 24}, (_, i) => <circle key={i} cx={(i * 197) % 1080} cy={(i * 131) % 700} r={1.5 + (i % 3)} fill="#e8f0ff" opacity={0.25 + 0.5 * Math.abs(Math.sin(f / 15 + i))} />)}
</g>;
const Pohon: React.FC<{x: number; y: number; s: number; f: number}> = ({x, y, s, f}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(f / 24 + x) * 1.5})`}>
  <path d="M-30 0 Q-24 -400 -14 -620 L14 -620 Q24 -400 30 0 Z" fill="#141008" />
  {[0, 1, 2, 3, 4, 5, 6].map((i) => <circle key={i} cx={Math.cos(i * 0.9) * 170} cy={-660 + Math.sin(i * 1.7) * 120} r={150 - (i % 3) * 20} fill={i % 2 ? POHON : POHON_L} />)}
</g>;
const Bohlam: React.FC<{x: number; y: number; f: number; s?: number; on?: number}> = ({x, y, f, s = 1, on = 1}) => { const a = Math.sin(f / 18 + x * 0.01) * 6; const bx = x + Math.sin(a * Math.PI / 180) * 60 * s, by = y + 60 * s; return <g>
  <path d={`M${x} ${y} L${bx} ${by}`} stroke="#1a1a1a" strokeWidth={2 * s} />
  <ellipse cx={bx} cy={by + 12 * s} rx={9 * s} ry={12 * s} fill={on > 0.3 ? '#fff4c8' : '#5a5848'} />
  <circle cx={bx} cy={by + 12 * s} r={70 * s} fill={KNG} opacity={0.18 * on} /><circle cx={bx} cy={by + 12 * s} r={180 * s} fill={KNG} opacity={0.06 * on} />
</g>; };
// warung tenda kayu: x,y kaki depan, s skala, sisi -1 kiri / 1 kanan
const Warung: React.FC<{x: number; y: number; s: number; f: number; kosong?: boolean}> = ({x, y, s, f, kosong}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <path d={`M-160 -300 L160 -300 L200 -240 L-200 -240 Z`} fill={TENDA} stroke={INK} strokeWidth="5" />
  <path d={`M-200 -240 Q-100 ${-220 + Math.sin(f / 8) * 6} 0 -240 Q100 ${-220 + Math.sin(f / 8 + 1) * 6} 200 -240`} stroke="#2a3a4a" strokeWidth="10" fill="none" />
  {[-170, 170].map((px) => <rect key={px} x={px - 8} y="-240" width="16" height="240" fill={KAYU_L} stroke={INK} strokeWidth="3" />)}
  <rect x="-170" y="-110" width="340" height="40" fill={KAYU} stroke={INK} strokeWidth="4" />
  {!kosong && <>{[0, 1, 2, 3].map((i) => <rect key={i} x={-140 + i * 70} y="-150" width="40" height="40" fill={['#c84a3a', '#e8c84a', '#4a8a5a', '#d8d0c0'][i]} />)}</>}
  <Bohlam x={0} y={-240} f={f} s={1} on={kosong ? 0.25 : 1} />
</g>;
// tangga batu perspektif naik ke puncak; cam = langkah
const Tangga: React.FC<{f: number; cam?: number; vy?: number; warung?: boolean; empty?: boolean}> = ({f, cam = 0, vy = 820, warung = true, empty}) => {
  const steps = 18; const els: React.ReactNode[] = []; const war: React.ReactNode[] = [];
  for (let i = steps - 1; i >= 0; i--) {
    const k = md(i / steps + cam, 1); const y = vy + (1920 - vy) * k * k; const hw = 50 + 420 * k * k; const th = 6 + 60 * k * k;
    els.push(<g key={i}><rect x={540 - hw} y={y - th} width={hw * 2} height={th} fill={BATU} stroke={INK} strokeWidth={1 + 3 * k} /><rect x={540 - hw} y={y - th} width={hw * 2} height={th * 0.25} fill={BATU_L} /><rect x={540 - hw} y={y} width={hw * 2} height={th * 0.6} fill={BATU_D} /></g>);
    if (warung && i % 4 === 0 && k > 0.12) { const s = 0.15 + k * 1.1; war.push(<g key={'w' + i}><Warung x={540 - hw - 170 * s} y={y} s={s} f={f + i} kosong={empty} /><Warung x={540 + hw + 170 * s} y={y} s={s} f={f + i * 3} kosong={empty} /></g>); }
  }
  return <g>
    <path d={`M0 ${vy - 200} L540 ${vy - 420} L1080 ${vy - 200} V1920 H0 Z`} fill="#0c140e" />
    {[0, 1, 2, 3, 4].map((i) => <Pohon key={i} x={i % 2 ? 900 - i * 40 : 180 + i * 40} y={vy + 200 + i * 60} s={0.5 + i * 0.12} f={f} />)}
    {els}{war}
  </g>;
};
const Joglo: React.FC<{x: number; y: number; s: number; f: number; light?: number}> = ({x, y, s, f, light = 1}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <path d="M-360 -260 L-120 -440 H120 L360 -260 Z" fill="#2a1e14" stroke={INK} strokeWidth="8" />
  <path d="M-120 -440 L-60 -560 H60 L120 -440 Z" fill="#3a2a1a" stroke={INK} strokeWidth="8" />
  {Array.from({length: 12}, (_, i) => <path key={i} d={`M${-340 + i * 60} -270 L${-110 + i * 20} -430`} stroke="#1a120a" strokeWidth="4" />)}
  <rect x="-300" y="-260" width="600" height="260" fill="#120c08" />
  {[-260, -90, 90, 260].map((px) => <rect key={px} x={px - 12} y="-260" width="24" height="260" fill={KAYU_L} stroke={INK} strokeWidth="4" />)}
  <rect x="-240" y="-230" width="480" height="230" fill={KNG} opacity={0.12 * light + 0.04 * Math.sin(f / 6)} />
  <path d={`M-240 -230 Q-120 ${-200 + Math.sin(f / 15) * 10} 0 -230 Q120 ${-200 + Math.sin(f / 15 + 1) * 10} 240 -230 V0 H-240 Z`} fill="#2a1410" opacity="0.6" />
  <rect x="-330" y="0" width="660" height="40" fill={BATU} stroke={INK} strokeWidth="5" />
  <Asap x={0} y={-30} f={f} h={700} o={0.55} w={1.4} />
</g>;

const Kemukus: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'tangga_wide';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920"><Defs />{c}</svg>;
  const step = Math.abs(Math.sin(f / 7)) * 12;

  if (m === 'tangga_wide' || m === 'tangga_naik' || m === 'tangga_kosong' || m === 'tangga_atas') {
    if (m === 'tangga_atas') return svg(<>
      <rect width="1080" height="1920" fill="#0c140e" />
      {Array.from({length: 30}, (_, i) => <circle key={i} cx={(i * 157) % 1080} cy={(i * 263) % 1920} r={60 + (i % 4) * 18} fill={i % 2 ? POHON : POHON_L} />)}
      <path d="M380 -40 L320 1960 H760 L700 -40 Z" fill={BATU_D} />
      {Array.from({length: 22}, (_, i) => <rect key={i} x={330 - i * 2} y={i * 90} width={420 + i * 4} height="60" fill={BATU} stroke={INK} strokeWidth="3" />)}
      {Array.from({length: 6}, (_, i) => <g key={'w' + i}><rect x={i % 2 ? 790 : 110} y={100 + i * 300} width="180" height="140" fill={TENDA} stroke={INK} strokeWidth="4" /><circle cx={i % 2 ? 880 : 200} cy={170 + i * 300} r="10" fill={KNG} opacity="0.3" /><circle cx={i % 2 ? 880 : 200} cy={170 + i * 300} r="90" fill={KNG} opacity="0.06" /></g>)}
      <rect width="1080" height="1920" fill="#000" opacity="0.35" />
      <Kabut y={900} f={f} o={0.3} />
    </>);
    const walk = m === 'tangga_naik';
    return svg(<g transform={`translate(0 ${walk ? step : 0})`}>
      <Langit f={f} h={900} />
      {m !== 'tangga_naik' && <Joglo x={540} y={600} s={0.38} f={f} />}
      <Tangga f={f} cam={walk ? f * 0.004 : 0} vy={m === 'tangga_naik' ? 760 : 640} empty={m === 'tangga_kosong'} />
      <Asap x={540} y={500} f={f} h={500} o={0.35} w={1.6} />
      <Kabut y={m === 'tangga_kosong' ? 1200 : 1000} f={f} o={m === 'tangga_kosong' ? 0.45 : 0.22} />
      {m === 'tangga_wide' && [0, 1].map((i) => { const p = clamp(T * 0.8 + i * 0.05); const y = 1880 - p * 500, s = 0.22 - p * 0.1; return <g key={i} transform={`translate(${520 + i * 50} ${y}) scale(${s})`}><rect x="-40" y="-300" width="80" height="200" rx="20" fill={i ? '#3a4a3a' : '#2a2e3a'} /><circle cx="0" cy="-330" r="36" fill="#a8744c" /><path d={`M-20 -100 L${-30 + Math.sin(f / 5) * 20} 0 M20 -100 L${30 - Math.sin(f / 5) * 20} 0`} stroke="#1a1a1e" strokeWidth="26" /></g>; })}
    </g>);
  }

  if (m === 'parkir') return svg(<>
    <Langit f={f} h={900} />
    <Pohon x={540} y={1300} s={2} f={f} />
    <rect x="0" y="1200" width="1080" height="720" fill="#2e302a" />
    {Array.from({length: 7}, (_, i) => <g key={i} transform={`translate(${60 + i * 160} ${1520 + (i % 2) * 20})`}>
      <circle cx="-50" cy="60" r="44" fill="#0a0a0a" stroke="#3a3a3a" strokeWidth="6" /><circle cx="60" cy="60" r="44" fill="#0a0a0a" stroke="#3a3a3a" strokeWidth="6" />
      <path d="M-60 20 Q0 -40 80 0 L60 40 H-40 Z" fill={['#4a6a9a', '#9a4a3a', '#6a6a70', '#5a7a5a'][i % 4]} stroke="#c8c0a0" strokeWidth="4" /><path d="M-40 20 H40" stroke="#141414" strokeWidth="18" strokeLinecap="round" />
      <path d="M50 -20 L80 -60" stroke="#2a2a2a" strokeWidth="10" /><circle cx="84" cy="-60" r="10" fill="#c8c8c0" opacity="0.4" />
    </g>)}
    <Bohlam x={860} y={900} f={f} s={1.2} />
    <Kabut y={1600} f={f} o={0.5} />
    <Kabut y={1800} f={f + 60} o={0.4} />
  </>);

  if (m === 'papan') return svg(<>
    <Langit f={f} />
    <Tangga f={f} vy={700} />
    <rect width="1080" height="1920" fill="#000" opacity="0.4" />
    <rect x="500" y="900" width="40" height="1100" fill={KAYU} stroke={INK} strokeWidth="6" />
    <g transform={`rotate(${Math.sin(f / 18) * 2} 520 760)`}>
      <path d="M200 620 H780 L880 760 L780 900 H200 Z" fill={KAYU_L} stroke={INK} strokeWidth="10" />
      {Array.from({length: 6}, (_, i) => <path key={i} d={`M210 ${650 + i * 44} H${770 + (i < 3 ? i * 30 : (5 - i) * 30)}`} stroke={KAYU} strokeWidth="4" />)}
      <text x="490" y="790" fontSize="84" fontWeight="bold" fill="#1a120a" textAnchor="middle" fontFamily="serif">KE MAKAM</text>
      {Array.from({length: 16}, (_, i) => <circle key={i} cx={220 + (i * 47) % 560} cy={640 + (i * 31) % 240} r={4 + (i % 3) * 2} fill="#c8c0a8" opacity="0.5" />)}
    </g>
    <Bohlam x={900} y={400} f={f} s={1.5} />
  </>);

  if (m === 'bara' || m === 'bara_padam') {
    const fade = m === 'bara_padam' ? 1 - ease((T - 0.15) / 0.6) : 1;
    return svg(<>
      <rect width="1080" height="1920" fill="#0c0a08" />
      <ellipse cx="540" cy="1200" rx="500" ry="300" fill="#ff6a2a" opacity={0.08 * fade} />
      <Asap x={540} y={1180} f={f} h={1100} o={0.6 * (0.4 + 0.6 * fade)} w={2.4} />
      <path d="M260 1200 Q540 1420 820 1200 L780 1280 Q540 1440 300 1280 Z" fill="#7a4a2a" stroke={INK} strokeWidth="8" />
      <ellipse cx="540" cy="1200" rx="280" ry="50" fill="#4a2e1a" stroke={INK} strokeWidth="8" />
      {Array.from({length: 7}, (_, i) => <ellipse key={i} cx={430 + i * 36} cy={1190 + (i % 2) * 10} rx="30" ry="16" fill={i % 2 ? '#ff5a1a' : '#ffa03a'} opacity={(0.6 + 0.4 * Math.sin(f / 4 + i)) * fade} />)}
      {Array.from({length: 7}, (_, i) => <ellipse key={'a' + i} cx={430 + i * 36} cy={1190 + (i % 2) * 10} rx="30" ry="16" fill="#5a5450" opacity={1 - fade} />)}
      {Array.from({length: 5}, (_, i) => { const p = md(f / 30 + i / 5, 1); return <circle key={'s' + i} cx={500 + i * 20 + Math.sin(f / 5 + i) * 20} cy={1180 - p * 300} r="4" fill="#ffb05a" opacity={(1 - p) * fade} />; })}
      {Array.from({length: 8}, (_, i) => <ellipse key={'b' + i} cx={150 + i * 110} cy={1500 + (i % 3) * 40} rx="40" ry="16" fill={['#e8e0d0', '#c84a5a', '#f0d84a'][i % 3]} opacity="0.5" />)}
    </>);
  }

  if (m === 'joglo' || m === 'puncak') return svg(<>
    <Langit f={f} h={1100} />
    <Pohon x={80} y={1500} s={1.6} f={f} /><Pohon x={1000} y={1550} s={1.5} f={f + 30} />
    <Joglo x={540} y={m === 'joglo' ? 1380 : 1240} s={m === 'joglo' ? 1.2 : 0.9} f={f} />
    <rect x="0" y={m === 'joglo' ? 1420 : 1280} width="1080" height="700" fill={BATU_D} />
    {m === 'puncak' && <><rect x="140" y="760" width="26" height="540" fill={KAYU_L} stroke={INK} strokeWidth="5" /><rect width="1080" height="1920" fill="#1a2a4a" opacity="0.25" /></>}
    <Kabut y={m === 'puncak' ? 1100 : 1350} f={f} o={m === 'puncak' ? 0.5 : 0.3} />
    <Kabut y={1500} f={f + 50} o={0.3} />
  </>);

  if (m === 'korek') {
    const P = 40; const k = Math.floor(f / P) % 3; const p = (f % P) / P; const spark = p > 0.3 && p < 0.42; const flame = p >= 0.42 && p < 0.55 ? 1 - (p - 0.42) / 0.13 : 0;
    const thumb = p < 0.35 ? -p * 80 : -28 + (p - 0.35) * 40;
    return svg(<>
      <rect width="1080" height="1920" fill="#0a0a0c" />
      <ellipse cx="540" cy="760" rx="400" ry="300" fill={KNG} opacity={0.05 + flame * 0.15} />
      <path d="M1180 1920 Q900 1400 700 1080 L560 1000 L520 1120 L640 1300 Q800 1600 900 1920 Z" fill="#a8744c" stroke={INK} strokeWidth="10" />
      <path d="M1180 1920 Q1000 1500 840 1280" stroke="#2a3040" strokeWidth="200" fill="none" />
      <rect x="440" y="780" width="160" height="300" rx="30" fill="#c84a3a" stroke={INK} strokeWidth="8" />
      <rect x="450" y="720" width="140" height="70" fill="#9a9aa0" stroke={INK} strokeWidth="6" />
      <circle cx="520" cy="755" r="26" fill="#5a5a60" stroke={INK} strokeWidth="5" />
      <g transform={`translate(0 ${thumb})`}><path d="M560 690 Q640 640 700 720 L640 800 Q590 760 560 760 Z" fill="#a8744c" stroke={INK} strokeWidth="8" /></g>
      {spark && Array.from({length: 8}, (_, i) => <circle key={i} cx={540 + Math.cos(i) * (20 + (p - 0.3) * 600)} cy={700 + Math.sin(i * 1.7) * (20 + (p - 0.3) * 400) - 40} r="5" fill="#ffd060" />)}
      {flame > 0 && <path d={`M540 715 Q${520 - flame * 10} ${640 - flame * 40} 540 ${560 - flame * 80} Q${560 + flame * 10} ${640 - flame * 40} 540 715 Z`} fill="#ffb84a" opacity={flame} />}
      <text x="80" y="200" fontSize="0">{k}</text>
      {[0, 1, 2].map((i) => <circle key={'c' + i} cx={80 + i * 40} cy="1820" r="12" fill={i <= k ? '#5a5a60' : '#1a1a1e'} opacity="0" />)}
      <Asap x={600} y={900} f={f} h={400} o={0.15} />
    </>);
  }

  if (m === 'tirai') return svg(<>
    <rect width="1080" height="1920" fill="#0a0806" />
    <rect x="0" y="500" width="1080" height="900" fill="#6a5020" opacity="0.75" /><circle cx="540" cy="700" r="380" fill={KNG} opacity={0.22 + 0.05 * Math.sin(f / 6)} />
    {Array.from({length: 7}, (_, i) => <g key={i} transform={`translate(${120 + i * 140} ${1300 - (i % 2) * 30})`}><path d="M-70 0 Q-80 -160 -40 -200 Q0 -230 40 -200 Q80 -160 70 0 Z" fill="#040302" /><circle cx="0" cy="-250" r="44" fill="#040302" /></g>)}
    <rect x="0" y="1300" width="1080" height="620" fill="#0a0806" />
    <Asap x={540} y={1200} f={f} h={600} o={0.3} w={1.5} />
    {Array.from({length: 12}, (_, i) => (i >= 4 && i <= 7) ? null : <path key={'t' + i} d={`M${i * 90 + 45} 0 Q${i * 90 + 45 + Math.sin(f / 20 + i) * 20} 900 ${i * 90 + 45 + Math.sin(f / 15 + i) * 30} 1920`} stroke={i % 2 ? '#2a1a14' : '#1e120e'} strokeWidth="70" fill="none" opacity="0.85" />)}
    <path d="M380 0 Q360 900 300 1920 L780 1920 Q720 900 700 0 Z" fill="#000" opacity="0.0" />
    <rect x="0" y="0" width="1080" height="60" fill="#3a2a1a" />
  </>);

  if (m === 'gaun_melayang') {
    const x = -300 + ease(T) * 1500;
    return svg(<>
      <rect width="1080" height="1920" fill="#0a0c0e" />
      <rect x="0" y="1200" width="1080" height="720" fill={BATU} />
      {Array.from({length: 5}, (_, i) => <path key={i} d={`M0 ${1240 + i * 140} H1080`} stroke={BATU_D} strokeWidth="10" />)}
      {Array.from({length: 8}, (_, i) => <ellipse key={'w' + i} cx={(i * 157) % 1080} cy={1300 + (i * 61) % 500} rx="90" ry="10" fill="#8aa0b0" opacity="0.25" />)}
      <ellipse cx={x} cy="1290" rx="260" ry="24" fill="#000" opacity="0.25" />
      <g transform={`translate(${x} 0)`}>
        <path d={`M-260 0 L-220 1100 ${Array.from({length: 9}, (_, i) => `L${-220 + i * 55} ${1120 + Math.sin(f / 5 + i) * 18 + (i % 2) * 22}`).join(' ')} L240 1100 L280 0 Z`} fill="#dcdcd4" stroke={INK} strokeWidth="6" />
        {[0, 1, 2].map((i) => <path key={i} d={`M${-150 + i * 140} 0 Q${-160 + i * 140} 600 ${-140 + i * 140} 1100`} stroke="#a8a8a0" strokeWidth="8" fill="none" />)}
      </g>
      <Kabut y={1250} f={f} o={0.35} />
    </>);
  }

  if (m === 'beringin' || m === 'dahan' || m === 'batang') {
    if (m === 'batang') return svg(<>
      <rect width="1080" height="1920" fill="#2a2018" />
      {Array.from({length: 26}, (_, i) => <path key={i} d={`M${i * 44} 0 Q${i * 44 + Math.sin(i) * 30} 960 ${i * 44 + Math.sin(i * 2) * 20} 1920`} stroke={i % 2 ? '#1a140e' : '#3a2c20'} strokeWidth={20 + (i % 3) * 8} fill="none" />)}
      <rect width="1080" height="1920" fill="#000" opacity="0.45" />
      <ellipse cx="760" cy="500" rx="400" ry="500" fill={KNG} opacity="0.06" />
    </>);
    return svg(<>
      <Langit f={f} />
      {m === 'beringin' ? <>
        <path d="M380 1920 Q400 1200 460 700 L620 700 Q680 1200 700 1920 Z" fill="#1e1610" stroke={INK} strokeWidth="8" />
        {Array.from({length: 9}, (_, i) => <circle key={i} cx={540 + Math.cos(i * 0.8) * 360} cy={560 + Math.sin(i * 1.3) * 220} r={260 - (i % 3) * 40} fill={i % 2 ? POHON : POHON_L} />)}
        {Array.from({length: 22}, (_, i) => <path key={'a' + i} d={`M${200 + i * 32} ${700 + (i % 4) * 30} q${Math.sin(f / 20 + i) * 16} 300 ${Math.sin(f / 15 + i) * 24} ${500 + (i % 5) * 120}`} stroke="#2a2018" strokeWidth={4 + (i % 3) * 2} fill="none" />)}
        <path d="M0 1920 L300 1500 H780 L1080 1920 Z" fill={BATU_D} />
        {Array.from({length: 5}, (_, i) => <rect key={i} x={300 - i * 60} y={1500 + i * 84} width={480 + i * 120} height="40" fill={BATU} stroke={INK} strokeWidth="3" />)}
      </> : <>
        <rect x="0" y="1400" width="1080" height="520" fill={BATU_D} />
        {Array.from({length: 6}, (_, i) => <rect key={i} x={-40} y={1420 + i * 80} width="1160" height="40" fill={BATU} stroke={INK} strokeWidth="3" />)}
        <path d="M800 1920 Q820 1000 880 300 L1080 300 V1920 Z" fill="#1e1610" stroke={INK} strokeWidth="8" />
        {Array.from({length: 10}, (_, i) => <path key={'a' + i} d={`M${600 + i * 40} 200 q${Math.sin(f / 20 + i) * 16} 400 ${Math.sin(f / 15 + i) * 24} ${700 + (i % 4) * 150}`} stroke="#2a2018" strokeWidth={5} fill="none" />)}
        <circle cx="900" cy="200" r="300" fill={POHON} />
      </>}
      <Kabut y={1400} f={f} o={0.3} />
    </>);
  }

  if (m === 'langkah') {
    const p = (f % 24) / 24;
    return svg(<>
      <rect width="1080" height="1920" fill="#0e100e" />
      {Array.from({length: 7}, (_, i) => { const y = md(i * 300 + f * 12, 2100) - 200; return <g key={i}><rect x="-40" y={y} width="1160" height="110" fill={BATU} stroke={INK} strokeWidth="5" /><rect x="-40" y={y + 110} width="1160" height="180" fill={BATU_D} /><ellipse cx={300 + (i % 3) * 200} cy={y + 50} rx="160" ry="14" fill={KNG} opacity="0.18" /></g>; })}
      {[0, 1].map((k) => [0, 1].map((leg) => { const ph = p * Math.PI * 2 + leg * Math.PI + k * 0.7; const bx = 330 + k * 380 + leg * 110; const lift = Math.max(0, Math.sin(ph)) * 120; const fy = 1500 - lift + Math.cos(ph) * 60; return <g key={k + '' + leg}>
        <path d={`M${bx} -40 L${bx + Math.sin(ph) * 30} ${fy - 360} L${bx + 10} ${fy - 40}`} stroke={k ? '#2a3440' : '#3a3a44'} strokeWidth="120" strokeLinecap="round" strokeLinejoin="round" fill="none" />
        <path d={`M${bx - 50} ${fy - 50} H${bx + 120} Q${bx + 150} ${fy - 10} ${bx + 120} ${fy + 20} H${bx - 50} Z`} fill={k ? '#e8e4dc' : '#2a2a2e'} stroke={INK} strokeWidth="6" />
      </g>; }))}
      <rect width="1080" height="1920" fill="#000" opacity="0.15" />
    </>);
  }

  if (m === 'warung_gelap' || m === 'tiang_bambu') {
    if (m === 'tiang_bambu') return svg(<>
      <rect width="1080" height="1920" fill="#0c0c0a" />
      <ellipse cx="300" cy="400" rx="400" ry="400" fill={KNG} opacity="0.05" />
      <g transform={`translate(${Math.sin(f * 1.7) * (T > 0.3 ? 3 : 0)} 0)`}><rect x="470" y="-20" width="70" height="1960" fill="#a8925a" stroke={INK} strokeWidth="6" />{[300, 900, 1500].map((y) => <rect key={y} x="460" y={y} width="90" height="18" fill="#7a6a3a" />)}</g>
      <path d="M0 400 H1080" stroke={TENDA} strokeWidth="60" />
    </>);
    return svg(<>
      <Langit f={f} h={1000} />
      <rect x="0" y="800" width="1080" height="1120" fill="#0c0e0c" />
      <Warung x={540} y={1500} s={2.6} f={f} kosong />
      <rect x="0" y="1500" width="1080" height="420" fill={BATU_D} />
      <Kabut y={1300} f={f} o={0.3} />
    </>);
  }

  if (m === 'jalan_turun' || m === 'kabut_jalan') {
    if (m === 'kabut_jalan') return svg(<>
      <Langit f={f} h={1920} />
      {Array.from({length: 8}, (_, i) => <Pohon key={i} x={md(i * 180 - f * 14, 1500) - 200} y={1350} s={0.9} f={f} />)}
      <rect x="0" y="1340" width="1080" height="580" fill="#1a1c1e" />
      {Array.from({length: 6}, (_, i) => <rect key={i} x={md(i * 260 - f * 40, 1400) - 200} y="1600" width="120" height="12" fill="#e8e4d0" opacity="0.4" />)}
      {[0, 1, 2].map((i) => <ellipse key={'k' + i} cx={md(i * 500 - f * 30, 1800) - 300} cy={1200 + i * 120} rx="500" ry="80" fill="#aab4c0" opacity="0.2" filter="url(#km-bl)" />)}
    </>);
    const t = ease(T);
    return svg(<>
      <Langit f={f} h={1200} />
      <path d="M0 700 Q540 560 1080 700 V1920 H0 Z" fill="#0c140e" />
      {Array.from({length: 60}, (_, i) => <circle key={i} cx={200 + (i * 97) % 700} cy={1700 + (i * 31) % 200} r={2 + (i % 3)} fill={KNG} opacity={0.4 + 0.5 * Math.abs(Math.sin(f / 9 + i))} />)}
      <path d="M520 700 Q700 900 460 1100 Q260 1300 600 1500 Q800 1620 560 1900" stroke="#1e2022" strokeWidth="80" fill="none" />
      {(() => { const pts = [[520, 700], [640, 900], [460, 1100], [440, 1300], [600, 1500]]; const seg = Math.min(3, Math.floor(t * 4)); const lt = t * 4 - seg; const a = pts[seg], b = pts[seg + 1]; const x = a[0] + (b[0] - a[0]) * lt, y = a[1] + (b[1] - a[1]) * lt; return <g><circle cx={x} cy={y} r="10" fill="#fff4c8" /><circle cx={x} cy={y} r="60" fill={KNG} opacity="0.25" /></g>; })()}
      <Kabut y={900} f={f} o={0.3} />
    </>);
  }

  if (m === 'kamar' || m === 'jaket' || m === 'celah_pintu') {
    if (m === 'celah_pintu') {
      const show = T > 0.15 && T < 0.75 ? Math.min(1, (T - 0.15) * 6, (0.75 - T) * 6) : 0; const blink = md(f, 70) < 4;
      return svg(<>
        <rect width="1080" height="1920" fill="#14100c" />
        <rect x="0" y="0" width="460" height="1920" fill="#2a2018" stroke={INK} strokeWidth="8" />
        <rect x="620" y="0" width="460" height="1920" fill="#2a2018" stroke={INK} strokeWidth="8" />
        <rect x="460" y="0" width="160" height="1920" fill="#020202" />
        <g opacity={show * (blink ? 0 : 1)}><ellipse cx="520" cy="820" rx="30" ry="14" fill="#ff2a1a" opacity="0.5" /><ellipse cx="580" cy="820" rx="30" ry="14" fill="#ff2a1a" opacity="0.5" /><ellipse cx="520" cy="820" rx="12" ry="7" fill="#ff5a3a" /><ellipse cx="580" cy="820" rx="12" ry="7" fill="#ff5a3a" /></g>
        <circle cx="420" cy="960" r="20" fill="#8a7a4a" />
        <ellipse cx="200" cy="1500" rx="400" ry="300" fill={KNG} opacity="0.06" />
      </>);
    }
    return svg(<>
      <rect width="1080" height="1920" fill="#14100c" />
      <ellipse cx="860" cy="400" rx="500" ry="500" fill={KNG} opacity="0.12" />
      {m === 'kamar' ? <>
        <rect x="760" y="300" width="160" height="200" rx="20" fill="#5a4a3a" /><circle cx="840" cy="380" r="50" fill="#fff0c0" />
        <rect x="240" y="700" width="600" height="600" rx="30" fill="#4a3424" stroke={INK} strokeWidth="8" />
        <path d="M280 760 Q540 640 800 760 L820 1180 Q540 1260 260 1180 Z" fill="#1e2228" stroke={INK} strokeWidth="6" />
        <path d="M300 900 Q540 860 780 900" stroke="#2a3038" strokeWidth="14" fill="none" />
        <path d="M600 1180 Q640 1400 580 1600" stroke="#1e2228" strokeWidth="80" strokeLinecap="round" fill="none" />
        <Asap x={540} y={900} f={f} h={400} o={0.25} />
      </> : <>
        <path d="M0 900 Q300 760 540 860 Q800 960 1080 820 V1920 H0 Z" fill="#1e2228" stroke={INK} strokeWidth="8" />
        {Array.from({length: 5}, (_, i) => <path key={i} d={`M${i * 240 - 60} ${1000 + i * 60} q200 -80 400 0`} stroke="#2a3038" strokeWidth="18" fill="none" />)}
        <Asap x={400} y={1050} f={f} h={800} o={0.5} w={1.6} /><Asap x={700} y={1150} f={f + 30} h={700} o={0.4} w={1.3} />
      </>}
    </>);
  }

  if (m === 'bohlam_warung') return svg(<>
    <Langit f={f} />
    <path d="M-60 900 L540 700 L1140 900 L1100 980 L540 790 L-20 980 Z" fill={TENDA} stroke={INK} strokeWidth="8" />
    <path d={`M-20 980 Q270 ${1010 + Math.sin(f / 7) * 14} 540 980 Q810 ${1010 + Math.sin(f / 7 + 1) * 14} 1100 980`} stroke="#2a3a4a" strokeWidth="16" fill="none" />
    <Bohlam x={540} y={800} f={f * 1.6} s={3} />
    {[140, 940].map((x) => <rect key={x} x={x - 14} y="960" width="28" height="960" fill={KAYU_L} stroke={INK} strokeWidth="5" />)}
    <Kabut y={1500} f={f} o={0.3} />
  </>);

  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Kemukus;
