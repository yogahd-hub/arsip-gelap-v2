import React from 'react';
import type {AssetProps} from '../../engine/types';

// Terowongan Wilhelmina (Pangandaran) — "Ciri Geometri Utama": mulut terowongan kereta tua lengkung batu bata tinggi di tengah tebing hutan,
// lorong panjang gelap gulita yang dindingnya meneteskan air, rel tua berkarat tertutup kerikil & semak liar di pintu masuk.
// Warna khas: hitam pekat dinding lembap + kuning redup lampu senter HP. SEMUA pose bergerak (tetes, debu di sorot, daun, kabut, sorot berayun).
const INK = '#040404';
const BATA = '#7a4a34', BATA_D = '#4a2c20', BATA_L = '#9a6448', TEBING = '#3a3a2e', DAUN = '#1e3a1e', DAUN_L = '#3a6a2a', DAUN_D = '#10220f',
  REL = '#6a3a22', KERIKIL = '#4a4640', SENTER = '#ffe6a0', HITAM = '#070707', LUMUT = '#3a5a2a', LANGIT = '#bcd4e0';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;

const Defs = () => <defs>
  <filter id="wh-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="26" /></filter>
  <filter id="wh-bl2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" /></filter>
  <pattern id="wh-bata" width="90" height="44" patternUnits="userSpaceOnUse"><rect width="90" height="44" fill={BATA} /><path d="M0 22 H90 M0 44 H90 M45 0 V22 M0 22 V44 M90 22 V44" stroke={BATA_D} strokeWidth="5" /><rect x="6" y="4" width="30" height="6" fill={BATA_L} opacity="0.35" /></pattern>
  <pattern id="wh-bata-g" width="90" height="44" patternUnits="userSpaceOnUse"><rect width="90" height="44" fill="#1a1410" /><path d="M0 22 H90 M0 44 H90 M45 0 V22 M0 22 V44 M90 22 V44" stroke="#0a0706" strokeWidth="5" /></pattern>
  <radialGradient id="wh-sorot" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor={SENTER} stopOpacity="0.45" /><stop offset="1" stopColor={SENTER} stopOpacity="0" /></radialGradient>
</defs>;
const Semak: React.FC<{x: number; y: number; s: number; f: number}> = ({x, y, s, f}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(f / 14 + x) * 2})`}>
  {[0, 1, 2, 3, 4].map((i) => <ellipse key={i} cx={-120 + i * 60} cy={-40 - (i % 2) * 40} rx="90" ry="70" fill={i % 2 ? DAUN : DAUN_L} stroke={DAUN_D} strokeWidth="5" />)}
</g>;
const Pohon: React.FC<{x: number; y: number; s: number; f: number}> = ({x, y, s, f}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(f / 26 + x) * 1.2})`}>
  <path d="M-30 0 Q-22 -400 -14 -620 L14 -620 Q22 -400 30 0 Z" fill="#2a1e14" />
  {[0, 1, 2, 3, 4, 5, 6].map((i) => <circle key={i} cx={Math.cos(i * 0.9) * 180} cy={-680 + Math.sin(i * 1.7) * 120} r={160 - (i % 3) * 24} fill={i % 2 ? DAUN : DAUN_L} />)}
</g>;
const Daun: React.FC<{f: number; n?: number}> = ({f, n = 8}) => <g>{Array.from({length: n}, (_, i) => { const p = md(f / 100 + i / n, 1); return <ellipse key={i} cx={(i * 151 + Math.sin(f / 20 + i) * 70) % 1080} cy={p * 1920} rx="14" ry="6" fill={['#8a7a2a', '#6a8a2a', '#9a6a2a'][i % 3]} transform={`rotate(${f * 3 + i * 40} ${(i * 151) % 1080} ${p * 1920})`} />; })}</g>;
// mulut terowongan lengkung bata di tebing; dalam hitam pekat
const Mulut: React.FC<{x: number; y: number; s: number; f: number; gelap?: number}> = ({x, y, s, f, gelap = 0}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <path d="M-600 0 L-600 -1100 Q-300 -1260 0 -1240 Q300 -1260 600 -1100 L600 0 Z" fill={TEBING} />
  <path d="M-600 -1100 Q-300 -1260 0 -1240 Q300 -1260 600 -1100 L600 -900 Q0 -1000 -600 -900 Z" fill={DAUN} />
  <path d="M-380 0 L-380 -560 A380 380 0 0 1 380 -560 L380 0 Z" fill="url(#wh-bata)" stroke={INK} strokeWidth="8" />
  <path d="M-300 0 L-300 -560 A300 300 0 0 1 300 -560 L300 0 Z" fill={HITAM} />
  {Array.from({length: 13}, (_, i) => { const a = Math.PI + (i / 12) * Math.PI; return <path key={i} d={`M${Math.cos(a) * 300} ${-560 + Math.sin(a) * 300} L${Math.cos(a) * 380} ${-560 + Math.sin(a) * 380}`} stroke={BATA_D} strokeWidth="7" />; })}
  {[-1, 1].map((sd) => Array.from({length: 6}, (_, i) => <path key={sd + '-' + i} d={`M${sd * (300 + i * 14)} -900 q${Math.sin(f / 18 + i) * 10} 160 ${Math.sin(f / 14 + i) * 16} ${260 + i * 50}`} stroke={DAUN_L} strokeWidth="9" fill="none" />))}
  {Array.from({length: 4}, (_, i) => { const p = md(f / 30 + i / 4, 1); return <ellipse key={'t' + i} cx={-200 + i * 130} cy={-700 + p * 680} rx="4" ry="8" fill="#a8c8d8" opacity={0.6 * (1 - p)} />; })}
  <rect x="-600" y="-1300" width="1200" height="1300" fill="#000" opacity={gelap} />
</g>;
// rel & bantalan dalam perspektif ke titik hilang (vx, vy)
const Rel: React.FC<{vx: number; vy: number; f: number; lebar?: number; sp?: number}> = ({vx, vy, f, lebar = 520, sp = 0}) => <g>
  <path d={`M${vx - 20} ${vy} L${vx + 20} ${vy} L${540 + lebar} 1920 L${540 - lebar} 1920 Z`} fill={KERIKIL} />
  {Array.from({length: 12}, (_, i) => { const p = md(i / 12 + f * sp, 1); const t = Math.pow(p, 2); const y = vy + t * (1920 - vy); const w = 20 + t * (lebar * 1.1); return <rect key={i} x={vx + (540 - vx) * t - w} y={y} width={w * 2} height={4 + t * 40} fill="#3a2a1e" stroke={INK} strokeWidth="2" />; })}
  {[-1, 1].map((sd) => <path key={sd} d={`M${vx + sd * 6} ${vy} L${540 + sd * lebar * 0.62} 1920`} stroke={REL} strokeWidth="14" />)}
  {Array.from({length: 30}, (_, i) => <circle key={'k' + i} cx={(i * 137) % 1080} cy={1500 + (i * 53) % 420} r={4 + (i % 3) * 2} fill="#6a665e" />)}
</g>;
const Tetes: React.FC<{f: number; xs: number[]; y0: number; h: number; sp?: number}> = ({f, xs, y0, h, sp = 18}) => <g>{xs.map((x, i) => { const p = md(f / sp + i * 0.37, 1); return <ellipse key={i} cx={x} cy={y0 + p * h} rx="5" ry="11" fill="#c8dce8" opacity={0.75 * (1 - p * 0.6)} />; })}</g>;
const Lorong: React.FC<{f: number; vy?: number; terang?: number; titik?: number}> = ({f, vy = 820, terang = 1, titik = 0}) => <g>
  <rect width="1080" height="1920" fill={HITAM} />
  {Array.from({length: 9}, (_, i) => { const t = Math.pow(i / 9, 1.4); const r = 40 + t * 900; return <path key={i} d={`M${540 - r} ${vy + r * 1.1} L${540 - r} ${vy - r * 0.2} A${r} ${r * 0.9} 0 0 1 ${540 + r} ${vy - r * 0.2} L${540 + r} ${vy + r * 1.1}`} stroke="#1c1612" strokeWidth={2 + t * 10} fill="none" opacity={terang} />; })}
  {titik > 0 && <g><ellipse cx="540" cy={vy} rx={18 * titik} ry={22 * titik} fill="#f0f4f0" /><circle cx="540" cy={vy} r={60 * titik} fill="#f0f4f0" opacity="0.15" /></g>}
  <Rel vx={540} vy={vy + 40} f={f} />
</g>;

const Wilhelmina: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const m = pose ?? 'mulut_wide';
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920"><Defs />{c}</svg>;
  const SorotSenter = ({x, y, tx, ty, w = 1}: {x: number; y: number; tx: number; ty: number; w?: number}) => <g>
    <path d={`M${x} ${y} L${tx - 260 * w} ${ty} L${tx + 260 * w} ${ty} Z`} fill={SENTER} opacity={0.12 + 0.03 * Math.sin(f / 3)} />
    <ellipse cx={tx} cy={ty} rx={300 * w} ry={240 * w} fill="url(#wh-sorot)" />
    {Array.from({length: 12}, (_, i) => { const p = md(f / 80 + i / 12, 1); return <circle key={i} cx={tx - 200 * w + ((i * 89) % (400 * w))} cy={ty + 200 - p * 600} r="3" fill={SENTER} opacity={0.6 * Math.sin(p * Math.PI)} />; })}
  </g>;

  if (m === 'mulut_wide' || m === 'mulut_jauh' || m === 'mulut_kosong' || m === 'rel_semak' || m === 'rel_depan') {
    const sore = m === 'mulut_jauh' || m === 'mulut_kosong'; const relDekat = m === 'rel_semak' || m === 'rel_depan';
    const sc = relDekat ? 1.25 : m === 'mulut_jauh' ? 0.55 : 0.85; const by = relDekat ? 1500 : m === 'mulut_jauh' ? 1150 : 1350;
    return svg(<>
      <rect width="1080" height="1920" fill={sore ? '#c89a6a' : LANGIT} />
      {sore && <circle cx="860" cy="300" r="140" fill="#f0c88a" opacity="0.6" />}
      {!sore && [0, 1].map((i) => <ellipse key={i} cx={md(f * 0.5 + i * 600, 1500) - 200} cy={180 + i * 120} rx="220" ry="40" fill="#fff" opacity="0.6" />)}
      <Pohon x={120} y={by - 200 * sc} s={0.9 * sc} f={f} /><Pohon x={960} y={by - 220 * sc} s={0.95 * sc} f={f + 30} />
      <Mulut x={540} y={by} s={sc} f={f} />
      <rect x="0" y={by} width="1080" height={1920 - by} fill="#5a5444" />
      <g transform={`translate(0 0)`}><path d={`M${540 - 160 * sc} ${by} L${540 + 160 * sc} ${by} L1000 1920 L80 1920 Z`} fill={KERIKIL} />
        {Array.from({length: 9}, (_, i) => { const t = Math.pow(i / 9, 1.6); const y = by + t * (1920 - by); const w = 160 * sc + t * 400; return <rect key={i} x={540 - w} y={y} width={w * 2} height={6 + t * 30} fill="#4a3424" stroke={INK} strokeWidth="2" />; })}
        {[-1, 1].map((sd) => <path key={sd} d={`M${540 + sd * 110 * sc} ${by} L${540 + sd * 300} 1920`} stroke={REL} strokeWidth="14" />)}</g>
      <Semak x={160} y={1820} s={1.1} f={f} /><Semak x={940} y={1840} s={1.2} f={f + 20} /><Semak x={360} y={by + 80} s={0.5} f={f + 40} /><Semak x={720} y={by + 90} s={0.55} f={f + 60} />
      {relDekat && <Semak x={540} y={1700} s={0.7} f={f + 10} />}
      <Daun f={f} n={6} />
      {sore && <rect width="1080" height="1920" fill="#1a0e08" opacity={m === 'mulut_kosong' ? 0.45 : 0.3} />}
      {!sore && [0, 1, 2].map((i) => <path key={'h' + i} d={`M0 ${by - 60 - i * 30} Q540 ${by - 80 - i * 30 + Math.sin(f / 6 + i) * 6} 1080 ${by - 60 - i * 30}`} stroke="#fff" strokeWidth="3" opacity="0.12" fill="none" />)}
    </>);
  }

  if (m === 'papan') return svg(<>
    <rect width="1080" height="1920" fill="#5a6a4a" />
    <Pohon x={200} y={1500} s={1.3} f={f} /><Semak x={900} y={1500} s={1.6} f={f} />
    <rect x="510" y="900" width="60" height="1020" fill="#6a4a30" stroke={INK} strokeWidth="6" />
    <g transform={`rotate(${-4 + Math.sin(f / 30) * 0.8} 540 900)`}>
      <rect x="180" y="520" width="720" height="440" rx="12" fill="#d8d0b8" stroke={INK} strokeWidth="10" />
      <rect x="200" y="540" width="680" height="110" fill="#b8382a" />
      <text x="540" y="625" textAnchor="middle" fontFamily="Arial Black, Arial" fontWeight="900" fontSize="74" fill="#f0e8d8">PERINGATAN</text>
      <text x="540" y="760" textAnchor="middle" fontFamily="Arial" fontWeight="700" fontSize="54" fill="#2a2018">DILARANG MASUK</text>
      <text x="540" y="840" textAnchor="middle" fontFamily="Arial" fontWeight="700" fontSize="44" fill="#2a2018">TEROWONGAN</text>
      {Array.from({length: 16}, (_, i) => <circle key={i} cx={200 + (i * 47) % 680} cy={560 + (i * 83) % 380} r={10 + (i % 4) * 8} fill="#8a4a1e" opacity="0.65" />)}
      <path d="M560 520 Q700 560 900 540 L900 960 Q720 900 600 960 Q560 760 560 520 Z" fill={LUMUT} opacity="0.85" />
      {[0, 1, 2].map((i) => <ellipse key={i} cx={640 + i * 90} cy={600 + i * 90} rx="40" ry="24" fill={DAUN_L} opacity="0.7" />)}
    </g>
    <Tetes f={f} xs={[620, 760, 860]} y0={960} h={500} />
    <Daun f={f} n={5} />
  </>);

  if (m === 'lorong_senter' || m === 'lorong_tengah') return svg(<>
    <Lorong f={f} titik={0} />
    <SorotSenter x={480} y={1300} tx={540 + Math.sin(f / 20) * (m === 'lorong_senter' ? 80 : 10)} ty={760} />
    <Tetes f={f} xs={[260, 820, 420, 700]} y0={300} h={700} />
    <rect width="1080" height="1920" fill="#000" opacity="0.15" />
  </>);

  if (m === 'tetes' || m === 'tetes_padam') {
    const padam = m === 'tetes_padam' ? 1 - ease((T - 0.55) / 0.2) : 1; const p = md(f / 40, 1); const ring = md(f / 40 - 0.6, 1);
    return svg(<>
      <rect width="1080" height="1920" fill="#0a0806" />
      <g opacity={padam}>
        <rect width="1080" height="1400" fill="url(#wh-bata)" opacity="0.35" />
        <ellipse cx="540" cy="900" rx="560" ry="700" fill="url(#wh-sorot)" />
        <path d="M0 0 H1080 V260 Q700 360 540 300 Q380 360 0 280 Z" fill="#2a2420" stroke={INK} strokeWidth="6" />
        <path d="M520 280 L540 330 L560 280" fill="#0a0a0a" />
        {p < 0.6 ? <g><ellipse cx="540" cy={330 + Math.pow(p / 0.6, 2) * 1050} rx="22" ry="38" fill="#e8f4fc" stroke="#6a8aa0" strokeWidth="4" /><ellipse cx="534" cy={320 + Math.pow(p / 0.6, 2) * 1050} rx="6" ry="10" fill="#fff" /></g> : <ellipse cx="540" cy="350" rx={10 + (p - 0.6) * 30} ry={14 + (p - 0.6) * 40} fill="#e8f4fc" />}
        <rect x="0" y="1400" width="1080" height="520" fill="#6a665e" />
        {[0, 1].map((i) => <rect key={i} x={-40 + i * 760} y="1360" width="360" height="90" fill="#3a2a1e" stroke={INK} strokeWidth="5" />)}
        <ellipse cx="540" cy="1420" rx="260" ry="50" fill="#3a5a70" stroke="#8aa8c0" strokeWidth="5" />
        <ellipse cx="540" cy="1420" rx={20 + ring * 240} ry={4 + ring * 46} fill="none" stroke="#c8dce8" strokeWidth="5" opacity={0.7 * (1 - ring)} />
        {[0, 1].map((sd) => <path key={'r' + sd} d={`M0 ${1460 + sd * 120} H1080`} stroke={REL} strokeWidth="26" />)}
        <circle cx="540" cy="900" r="500" fill={SENTER} opacity="0.08" />
      </g>
    </>);
  }

  if (m === 'sepatu_kerikil' || m === 'lari') {
    const lari = m === 'lari'; const ph = f / (lari ? 3 : 7); const stop = lari ? 0 : ease((T - 0.35) / 0.2);
    return svg(<>
      <rect width="1080" height="1920" fill="#0c0a08" />
      {lari && <g><ellipse cx="540" cy="500" rx="40" ry="50" fill="#f0f4f0" /><circle cx="540" cy="500" r="160" fill="#f0f4f0" opacity="0.12" /></g>}
      <rect x="0" y="1100" width="1080" height="820" fill={KERIKIL} />
      {Array.from({length: 60}, (_, i) => <ellipse key={i} cx={(i * 131 + (lari ? f * 30 : 0)) % 1080} cy={1120 + (i * 61) % 800} rx={8 + (i % 4) * 4} ry={6 + (i % 3) * 3} fill={['#6a665e', '#5a564e', '#7a766a'][i % 3]} />)}
      <path d="M0 1400 H1080" stroke={REL} strokeWidth="34" /><path d="M0 1384 H1080" stroke="#8a5a3a" strokeWidth="6" />
      {(lari ? [0, 1] : [0]).map((k) => { const sw = Math.sin(ph + k * Math.PI) * (1 - stop); const x = lari ? 380 + k * 300 + sw * 60 : 520 + sw * 40; const lift = Math.max(0, sw) * (lari ? 200 : 90); const y = 1330 - lift; return <g key={k}>
        <path d={`M${x - 50} -20 L${x - 60} ${y - 190} L${x + 70} ${y - 190} L${x + 60} -20 Z`} fill={k ? '#24304a' : '#3a3a34'} stroke={INK} strokeWidth="7" />
        <path d={`M${x - 80} ${y - 170} Q${x - 90} ${y} ${x - 60} ${y + 20} H${x + 180} Q${x + 210} ${y + 10} ${x + 190} ${y - 40} Q${x + 130} ${y - 120} ${x + 70} ${y - 170} Z`} fill={k ? '#c8c4b8' : '#5a3a22'} stroke={INK} strokeWidth="7" />
        <path d={`M${x - 70} ${y + 8} H${x + 190}`} stroke="#1a1410" strokeWidth="12" />
      </g>; })}
      {Array.from({length: 6}, (_, i) => { const q = md(f / 10 + i / 6, 1); return <circle key={'p' + i} cx={420 + i * 50} cy={1330 - q * 80} r="6" fill="#7a766a" opacity={(lari ? 1 : 1 - stop) * (1 - q)} />; })}
      <circle cx="540" cy="1000" r="560" fill={SENTER} opacity="0.07" />
    </>);
  }

  if (m === 'lorong_atas') {
    const kecil = 1 - ease(T) * 0.5;
    return svg(<>
      <rect width="1080" height="1920" fill={HITAM} />
      <path d="M300 0 L780 0 L620 1920 L460 1920 Z" fill="#14100c" />
      <path d="M300 0 L460 1920 M780 0 L620 1920" stroke="#2a2018" strokeWidth="12" />
      {Array.from({length: 14}, (_, i) => <path key={i} d={`M${330 + i * 2.2} ${i * 140} H${750 - i * 2.2}`} stroke="#241c14" strokeWidth="10" />)}
      <ellipse cx="540" cy="1820" rx={50 * kecil} ry={40 * kecil} fill="#f0f4f0" /><circle cx="540" cy="1820" r={160 * kecil} fill="#f0f4f0" opacity="0.15" />
      <g opacity="0.7"><circle cx="520" cy="300" r="10" fill={SENTER} /><circle cx="560" cy="300" r="10" fill={SENTER} /></g>
      <Tetes f={f} xs={[400, 680, 540]} y0={100} h={1700} sp={30} />
    </>);
  }

  if (m === 'hp_mati') {
    const on = 1 - ease((T - 0.15) / 0.35);
    return svg(<>
      <rect width="1080" height="1920" fill="url(#wh-bata-g)" />
      <rect width="1080" height="1920" fill="#000" opacity={0.5 + 0.4 * (1 - on)} />
      <ellipse cx="540" cy="760" rx="380" ry="300" fill="#c8d8f0" opacity={0.12 * on} />
      <g opacity={(1 - on) * 0.5}><ellipse cx="560" cy="700" rx="120" ry="200" fill="#000" /><circle cx="560" cy="520" r="70" fill="#000" /></g>
      <g transform={`translate(540 1250) rotate(${-8 + Math.sin(f / 9) * 2})`}><rect x="-140" y="-290" width="280" height="580" rx="40" fill="#101216" stroke="#4a5060" strokeWidth="8" /><rect x="-120" y="-260" width="240" height="520" rx="16" fill={`rgba(220,230,250,${0.85 * on})`} /><circle cx="0" cy="-240" r="10" fill={`rgba(255,240,180,${on})`} /></g>
      <path d="M380 1480 Q300 1600 340 1920 L760 1920 Q780 1600 700 1480 Z" fill="#3a4a2a" stroke={INK} strokeWidth="8" opacity={0.6 + 0.4 * on} />
      <Tetes f={f} xs={[200, 880]} y0={200} h={1200} />
    </>);
  }

  if (m === 'gelap_wide' || m === 'toleh_kiri') return svg(<>
    <Lorong f={f} terang={0.25} />
    <rect width="1080" height="1920" fill="#000" opacity="0.55" />
    {m === 'gelap_wide' && <g opacity={0.15 + 0.05 * Math.sin(f / 8)}>{Array.from({length: 5}, (_, i) => <path key={i} d={`M${200 + i * 170} 300 Q${210 + i * 170} 900 ${200 + i * 170} 1500`} stroke="#4a5a6a" strokeWidth="3" fill="none" />)}</g>}
    {m === 'toleh_kiri' && <><ellipse cx="200" cy="900" rx="220" ry="520" fill="#000" /><g opacity={ease((T - 0.6) / 0.3) * 0.25}><ellipse cx="200" cy="760" rx="70" ry="90" fill="#2a2a2a" /><ellipse cx="200" cy="1100" rx="110" ry="280" fill="#2a2a2a" /></g><circle cx="560" cy="1000" r="400" fill="#8aa0c0" opacity="0.06" /></>}
    <Tetes f={f} xs={[300, 760]} y0={300} h={900} sp={24} />
  </>);

  if (m === 'langit_lengkung') return svg(<>
    <rect width="1080" height="1920" fill={HITAM} />
    <path d="M-200 1920 L-200 900 A740 820 0 0 1 1280 900 L1280 1920" fill="url(#wh-bata)" /><path d="M-200 1920 L-200 900 A740 820 0 0 1 1280 900 L1280 1920" fill="#000" opacity="0.55" />
    {Array.from({length: 8}, (_, i) => <path key={i} d={`M${-200 + i * 30} ${1920} L${-200 + i * 30} 900 A${740 - i * 30} ${820 - i * 30} 0 0 1 ${1280 - i * 30} 900 L${1280 - i * 30} 1920`} stroke="#0a0706" strokeWidth="6" fill="none" />)}
    <ellipse cx={540 + Math.sin(f / 15) * 200} cy={700} rx="360" ry="260" fill="url(#wh-sorot)" />
    {Array.from({length: 10}, (_, i) => <ellipse key={i} cx={300 + i * 50 + Math.sin(f / 15) * 200} cy={600 + (i % 3) * 60} rx="10" ry="6" fill="#ffe6a0" opacity={0.5 + 0.4 * Math.sin(f / 4 + i)} />)}
    <Tetes f={f} xs={[380, 540, 720]} y0={500} h={1300} />
  </>);

  if (m === 'lorong_kabut') return svg(<>
    <Lorong f={f} terang={0.6} />
    <SorotSenter x={540} y={2000} tx={540} ty={1000} w={1.3} />
    <g filter="url(#wh-bl)">{[0, 1, 2].map((i) => <ellipse key={i} cx={md(f * (0.6 + i * 0.2) + i * 400, 1600) - 260} cy={1300 + i * 160} rx="520" ry="110" fill="#c8ccc4" opacity="0.18" />)}</g>
    <Tetes f={f} xs={[260, 820]} y0={300} h={900} />
  </>);

  if (m === 'wajah_senter') return svg(<>
    <rect width="1080" height="1920" fill={HITAM} />
    <ellipse cx="560" cy="860" rx="640" ry="700" fill="url(#wh-sorot)" opacity={0.7 + 0.1 * Math.sin(f / 3)} />
    <Tetes f={f} xs={[120, 960, 200]} y0={100} h={1700} />
  </>);

  if (m === 'ceruk' || m === 'bata_tepi') return svg(<>
    <rect width="1080" height="1920" fill="url(#wh-bata-g)" />
    <rect width="1080" height="1920" fill="#000" opacity="0.25" />
    <ellipse cx={540 + Math.sin(f / 4) * 120} cy="900" rx="520" ry="480" fill="url(#wh-sorot)" opacity="0.6" />
    {m === 'ceruk' && <path d="M200 1500 L200 700 A340 300 0 0 1 880 700 L880 1500 Z" fill="#050404" />}
    {m === 'bata_tepi' && <><rect x="0" y="1080" width="1080" height="840" fill="#050404" /><rect x="0" y="1040" width="1080" height="60" fill="url(#wh-bata)" stroke={INK} strokeWidth="6" /></>}
    <Tetes f={f} xs={[150, 960]} y0={200} h={1500} />
  </>);

  if (m === 'duduk') return svg(<>
    <rect width="1080" height="1920" fill="#c8a070" />
    <Mulut x={540} y={1100} s={0.45} f={f} />
    <Pohon x={120} y={1100} s={0.6} f={f} /><Pohon x={960} y={1080} s={0.65} f={f + 30} />
    <rect x="0" y="1100" width="1080" height="820" fill="#8a7a54" />
    {Array.from({length: 30}, (_, i) => <path key={i} d={`M${(i * 71) % 1080} ${1180 + (i * 43) % 700} q6 -40 ${10 + Math.sin(f / 10 + i) * 8} -60`} stroke="#5a6a2a" strokeWidth="5" fill="none" />)}
    <Daun f={f} n={5} />
    <rect width="1080" height="1920" fill="#1a0e08" opacity="0.2" />
  </>);

  if (m === 'hp_batu' || m === 'gelombang') {
    const gel = m === 'gelombang';
    return svg(<>
      <rect width="1080" height="1920" fill={gel ? '#0a0a0c' : '#7a6a54'} />
      {!gel && <><ellipse cx="540" cy="1000" rx="520" ry="420" fill="#8a8478" stroke={INK} strokeWidth="8" /><ellipse cx="460" cy="900" rx="200" ry="90" fill="#a8a294" opacity="0.6" />{Array.from({length: 5}, (_, i) => <ellipse key={i} cx={200 + i * 180} cy={1600 + (i % 2) * 80} rx="30" ry="14" fill="#5a6a2a" />)}<circle cx="800" cy="300" r="500" fill="#f0b870" opacity={0.18 - ease(T) * 0.1} /></>}
      <g transform={`translate(540 ${gel ? 960 : 1000}) scale(${gel ? 2 : 1.1}) rotate(${gel ? 0 : -12})`}>
        <rect x="-170" y="-340" width="340" height="680" rx="44" fill="#101216" stroke="#5a6070" strokeWidth="10" />
        <rect x="-150" y="-310" width="300" height="620" rx="16" fill="#101822" />
        <circle cx="0" cy="-200" r="40" fill="#c83a3a" opacity={0.6 + 0.4 * Math.sin(f / 5)} /><text x="0" y="-130" textAnchor="middle" fontFamily="Arial" fontSize="30" fontWeight="700" fill="#c8d0dc">Rekaman 0:14</text>
        {Array.from({length: 40}, (_, i) => { const spike = i >= 34 && i <= 36; const h = spike ? 200 + Math.sin(f / 2) * 20 : 10 + Math.abs(Math.sin(i * 1.7 + f / 8)) * 40; const lit = i / 40 < md(f / 90, 1); return <rect key={i} x={-140 + i * 7} y={40 - h / 2} width="4" height={h} fill={spike ? '#ff3a2a' : lit ? '#e8eef8' : '#4a5466'} />; })}
        <path d={`M${-140 + md(f / 90, 1) * 280} -60 V140`} stroke="#ffe6a0" strokeWidth="3" />
      </g>
    </>);
  }

  if (m === 'mulut_gelap') {
    const muncul = ease((T - 0.2) / 0.15) * (1 - ease((T - 0.7) / 0.15));
    return svg(<>
      <rect width="1080" height="1920" fill="#7a6a4a" />
      <path d="M-200 1920 L-200 800 A740 700 0 0 1 1280 800 L1280 1920 Z" fill="url(#wh-bata)" stroke={INK} strokeWidth="10" />
      <path d="M-60 1920 L-60 820 A600 560 0 0 1 1140 820 L1140 1920 Z" fill={HITAM} />
      <g opacity={muncul}><ellipse cx="560" cy="1000" rx="140" ry="190" fill="#000" /><circle cx="526" cy="980" r="14" fill="#ff2a1a" /><circle cx="594" cy="980" r="14" fill="#ff2a1a" /><circle cx="560" cy="980" r="80" fill="#ff2a1a" opacity="0.12" /></g>
      {Array.from({length: 7}, (_, i) => <path key={i} d={`M${-100 + i * 200} 260 q${Math.sin(f / 18 + i) * 14} 200 ${Math.sin(f / 14 + i) * 20} ${300 + (i % 3) * 120}`} stroke={DAUN_L} strokeWidth="12" fill="none" />)}
      <Tetes f={f} xs={[240, 880]} y0={820} h={1000} />
    </>);
  }

  return svg(<rect width="1080" height="1920" fill="#f0a" />);
};
export default Wilhelmina;
