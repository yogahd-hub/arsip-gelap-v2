import React from 'react';
import type {AssetProps} from '../../engine/types';

// Saranjana / pesisir Kotabaru (Kalsel) malam — "Ciri Geometri Utama": jalan aspal pesisir sepi di pinggir bukit kecil berkabut tipis,
// satu monumen gerbang batu besar menghadap laut dengan tulisan kabur, pepohonan rimbun kiri-kanan, sorot lampu depan mobil menembus gelap.
// Warna khas: biru gelap kabut pesisir + kuning redup lampu sorot mobil. SEMUA pose bergerak.
const INK = '#04060a';
const LANGIT = '#081426', KABUT = '#7f97b0', LAUT = '#0a1a2c', ASPAL = '#1c2026', ASPAL_L = '#2c323a', BATU = '#5a5c58', BATU_D = '#34362f', BATU_L = '#7e7f78',
  DAUN = '#0c1a14', DAUN_L = '#183026', SOROT = '#ffe6a0', EMAS = '#f0c060', MERAH = '#ff2a1a', JAKET = '#1e2c48';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;

const Defs = () => <defs>
  <filter id="sj-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="26" /></filter>
  <filter id="sj-bl2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9" /></filter>
  <pattern id="sj-batu" width="80" height="60" patternUnits="userSpaceOnUse"><rect width="80" height="60" fill={BATU} /><path d="M0 30 H80 M40 0 V30 M0 0 V0 M20 30 V60 M60 30 V60" stroke={BATU_D} strokeWidth="4" /><circle cx="60" cy="12" r="5" fill={BATU_L} opacity="0.4" /></pattern>
</defs>;
const Kabut: React.FC<{y: number; f: number; o?: number; sp?: number}> = ({y, f, o = 0.3, sp = 1}) => <g opacity={o} filter="url(#sj-bl)">
  <ellipse cx={md(f * 1.3 * sp, 1700) - 300} cy={y} rx="580" ry="95" fill={KABUT} />
  <ellipse cx={md(f * 0.8 * sp + 800, 1700) - 300} cy={y + 130} rx="500" ry="75" fill={KABUT} />
</g>;
const Langit: React.FC<{f: number; h?: number}> = ({f, h = 1920}) => <g>
  <rect width="1080" height={h} fill={LANGIT} />
  {Array.from({length: 24}, (_, i) => <circle key={i} cx={(i * 197) % 1080} cy={(i * 131) % 700} r={1.5 + (i % 3)} fill="#dce8ff" opacity={0.15 + 0.4 * Math.abs(Math.sin(f / 15 + i))} />)}
</g>;
const Pohon: React.FC<{x: number; y: number; s: number; f: number}> = ({x, y, s, f}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(f / 24 + x) * 1.5})`}>
  <path d="M-26 0 Q-20 -380 -12 -560 L12 -560 Q20 -380 26 0 Z" fill="#0e0c0a" />
  {[0, 1, 2, 3, 4, 5].map((i) => <circle key={i} cx={Math.cos(i * 1.05) * 160} cy={-620 + Math.sin(i * 1.7) * 110} r={150 - (i % 3) * 24} fill={i % 2 ? DAUN : DAUN_L} />)}
</g>;
const Kelapa: React.FC<{x: number; y: number; s: number; f: number; lean?: number}> = ({x, y, s, f, lean = 12}) => { const tx = Math.sin(lean * Math.PI / 180) * 700; return <g transform={`translate(${x} ${y}) scale(${s})`}>
  <path d={`M-16 0 Q${tx * 0.4} -380 ${tx} -700 L${tx + 22} -696 Q${tx * 0.4 + 30} -380 18 0 Z`} fill="#141210" />
  <g transform={`translate(${tx + 10} -700) rotate(${Math.sin(f / 14 + x) * 5})`}>{Array.from({length: 7}, (_, i) => { const a = -170 + i * 50; const r = 260; const ex = Math.cos(a * Math.PI / 180) * r, ey = Math.sin(a * Math.PI / 180) * r * 0.6 + 80; return <path key={i} d={`M0 0 Q${ex * 0.5} ${ey * 0.4 - 70} ${ex} ${ey}`} stroke="#0e1612" strokeWidth="24" fill="none" strokeLinecap="round" />; })}</g>
</g>; };
const Laut: React.FC<{y: number; f: number; h?: number}> = ({y, f, h = 400}) => <g>
  <rect x="0" y={y} width="1080" height={h} fill={LAUT} />
  {Array.from({length: 6}, (_, i) => { const yy = y + 20 + i * (h / 6); return <path key={i} d={`M-60 ${yy} Q270 ${yy - 10} 540 ${yy} T1140 ${yy}`} stroke="#1c3450" strokeWidth={4 + i} fill="none" transform={`translate(${md(f * (1.5 + i * 0.3), 300) - 150} 0)`} />; })}
</g>;
// monumen gerbang batu besar: dua tiang + balok atas + tulisan kabur
const Gerbang: React.FC<{x: number; y: number; s: number; f: number}> = ({x, y, s, f}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  {[-300, 300].map((px) => <g key={px}><rect x={px - 80} y="-900" width="160" height="900" fill="url(#sj-batu)" stroke={INK} strokeWidth="8" /><rect x={px - 110} y="-960" width="220" height="70" fill={BATU_L} stroke={INK} strokeWidth="7" /><path d={`M${px - 100} -960 L${px} -1040 L${px + 100} -960 Z`} fill={BATU} stroke={INK} strokeWidth="6" /></g>)}
  <rect x="-420" y="-860" width="840" height="140" fill={BATU} stroke={INK} strokeWidth="8" />
  <g filter="url(#sj-bl2)" opacity={0.55 + 0.15 * Math.sin(f / 9)}>{Array.from({length: 9}, (_, i) => <rect key={i} x={-330 + i * 76} y={-820 + (i % 2) * 6} width={46} height={58} rx="6" fill="#c8c4b0" />)}</g>
  {[-300, 300].map((px) => <rect key={'l' + px} x={px - 60} y="-700" width="120" height="700" fill="#2e4a2a" opacity="0.25" />)}
</g>;
const Sorot: React.FC<{x: number; y: number; ang?: number; len?: number; f: number; o?: number}> = ({x, y, ang = 0, len = 1100, f, o = 0.12}) => <g transform={`translate(${x} ${y}) rotate(${ang})`} opacity={o * (0.92 + 0.08 * Math.sin(f / 3))}>
  <path d={`M0 -20 L${len} -${len * 0.32} L${len} ${len * 0.32} L0 20 Z`} fill={SOROT} />
  <path d={`M0 -10 L${len * 0.7} -${len * 0.12} L${len * 0.7} ${len * 0.12} L0 10 Z`} fill={SOROT} />
</g>;
const HP: React.FC<{x: number; y: number; s: number; children?: React.ReactNode; on?: number}> = ({x, y, s, children, on = 1}) => <g transform={`translate(${x} ${y}) scale(${s})`}>
  <rect x="-200" y="-400" width="400" height="800" rx="50" fill="#101216" stroke="#5a6070" strokeWidth="10" />
  <rect x="-176" y="-360" width="352" height="720" rx="20" fill="#0a0e16" />
  <g opacity={on}>{children}</g>
  <circle cx="0" cy="-380" r="8" fill="#2a2e36" />
</g>;
const Peta: React.FC<{f: number; laut?: boolean; t?: number}> = ({f, laut, t = 1}) => <g>
  <rect x="-176" y="-360" width="352" height="720" fill={laut ? '#0c2238' : '#e8e4d8'} />
  {!laut && <>{[-100, 20, 140].map((y) => <path key={y} d={`M-176 ${y} Q0 ${y - 40} 176 ${y + 20}`} stroke="#fff" strokeWidth="18" fill="none" />)}<path d="M-60 -360 Q-20 0 40 360" stroke="#f0c860" strokeWidth="22" fill="none" /><rect x="-176" y="200" width="352" height="160" fill="#a8c8e8" /></>}
  {laut && <><path d={`M-176 300 Q-100 200 -40 ${120 - t * 40} Q20 ${40 - t * 100} 60 ${-60 - t * 120}`} stroke="#ff3a3a" strokeWidth="10" fill="none" strokeDasharray="20 10" /><rect x="-176" y="280" width="352" height="80" fill="#5a8a4a" /></>}
</g>;
const Tangan: React.FC<{x: number; y: number; r: number; s?: number}> = ({x, y, r, s = 1}) => <g transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`}>
  <path d="M0 0 L-60 360 L80 380 L120 20 Z" fill={JAKET} stroke={INK} strokeWidth="8" />
  <path d="M-10 -10 Q-40 -110 20 -150 Q90 -170 130 -110 Q140 -40 110 10 Z" fill="#b8805a" stroke={INK} strokeWidth="7" />
  {[0, 1, 2, 3].map((i) => <path key={i} d={`M${10 + i * 30} -140 q-8 -40 10 -44 q16 4 12 44`} fill="#b8805a" stroke={INK} strokeWidth="5" />)}
</g>;

const Saranjana: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const m = pose ?? 'jalan_wide';
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920"><Defs />{c}</svg>;
  const Jalan = ({top = 1050, sp = 0}: {top?: number; sp?: number}) => <g>
    <path d={`M440 ${top} L640 ${top} L1180 1920 L-100 1920 Z`} fill={ASPAL} />
    {Array.from({length: 8}, (_, i) => { const p = md(i / 8 + f * sp, 1); const y = top + Math.pow(p, 2) * (1920 - top); return <rect key={i} x={540 - 4 - p * 16} y={y} width={8 + p * 32} height={16 + p * 110} fill="#d8d0a8" opacity="0.65" />; })}
    {Array.from({length: 7}, (_, i) => <ellipse key={'g' + i} cx={300 + i * 90} cy={1500 + (i % 2) * 150} rx="40" ry="8" fill="#9ab0c8" opacity={0.12 + 0.1 * Math.sin(f / 7 + i)} />)}
  </g>;

  if (m === 'jalan_wide' || m === 'gerbang_sepi') return svg(<>
    <Langit f={f} h={1100} />
    <path d="M500 1060 Q700 760 900 740 Q1040 760 1120 860 L1120 1100 Z" fill="#0e1612" />
    <Pohon x={760} y={1000} s={0.5} f={f} /><Pohon x={940} y={1010} s={0.55} f={f + 20} />
    <Laut y={1000} f={f} h={140} />
    <Gerbang x={m === 'gerbang_sepi' ? 560 : 700} y={1180} s={m === 'gerbang_sepi' ? 0.62 : 0.42} f={f} />
    <rect x="0" y="1060" width="1080" height="860" fill="#0c120e" />
    <Jalan top={1080} sp={m === 'jalan_wide' ? 0.02 : 0} />
    {m === 'jalan_wide' && <Sorot x={420} y={1500} ang={-28} f={f} o={0.14} />}
    <Pohon x={60} y={1500} s={0.9} f={f} />
    <Kabut y={1060} f={f} o={0.35} /><Kabut y={1400} f={f + 70} o={0.25} />
  </>);

  if (m === 'dashboard' || m === 'kabin_tangan') {
    const tangan = m === 'kabin_tangan'; const sh = tangan ? Math.sin(f * 2.4) * 6 : 0; const steer = tangan ? -ease((T - 0.35) / 0.4) * 90 : Math.sin(f / 30) * 4;
    return svg(<>
      <rect width="1080" height="1920" fill="#06080c" />
      <path d="M0 160 Q540 80 1080 160 L1080 900 L0 900 Z" fill="#0a1220" />
      <path d="M380 900 L520 380 L560 380 L700 900 Z" fill={ASPAL_L} opacity="0.7" />
      <path d={`M540 900 L${330} 360 L${750} 360 Z`} fill={SOROT} opacity={0.08 + 0.02 * Math.sin(f / 3)} />
      {Array.from({length: 5}, (_, i) => { const p = md(i / 5 + f / 60, 1); return <rect key={i} x={536 - p * 10} y={380 + p * 500} width={8 + p * 20} height={10 + p * 50} fill="#d8d0a8" opacity="0.5" />; })}
      <Kabut y={500} f={f} o={0.3} />
      <path d="M0 900 Q540 820 1080 900 L1080 1920 L0 1920 Z" fill="#14161c" stroke={INK} strokeWidth="8" />
      <rect x="0" y="0" width="1080" height="160" fill="#101218" /><path d="M0 160 L80 900 M1080 160 L1000 900" stroke="#14161c" strokeWidth="80" />
      {!tangan && <HP x={800} y={1080} s={0.42}><Peta f={f} /><g transform={`translate(${Math.sin(f / 20) * 6} ${-20})`}><circle r={18 + 6 * Math.sin(f / 4)} fill={MERAH} opacity="0.35" /><circle r="12" fill={MERAH} stroke="#fff" strokeWidth="4" /></g></HP>}
      {!tangan && <circle cx="800" cy="1080" r="200" fill="#e8f0ff" opacity="0.05" />}
      {tangan && <g transform={`translate(${sh} 0)`}><rect x="40" y="700" width="200" height="560" fill="#1a1e26" stroke={INK} strokeWidth="6" /><rect x="120" y="880" width="60" height="30" rx="8" fill={ease(T * 4) > 0.5 ? '#3ac85a' : '#c83a3a'} /><Tangan x={150} y={1080} r={-10} s={0.8} /></g>}
      <g transform={`translate(540 1500) rotate(${steer})`}><circle r="330" fill="none" stroke="#9aa4b4" strokeWidth="72" /><circle r="330" fill="none" stroke="#3a4050" strokeWidth="60" /><path d="M-300 40 H300 M0 40 V300" stroke="#3a4050" strokeWidth="60" /><circle r="70" fill="#2a2e38" stroke={INK} strokeWidth="6" /></g>
      <g transform={`translate(${sh} 0)`}><Tangan x={250} y={1330} r={-30} /><Tangan x={830} y={1330} r={30} /></g>
    </>);
  }

  if (m === 'papan') return svg(<>
    <rect width="1080" height="1920" fill="#060a10" />
    <Pohon x={200} y={1300} s={1.2} f={f} /><Pohon x={900} y={1280} s={1.1} f={f + 40} />
    <circle cx="540" cy="800" r={520 + Math.sin(f / 4) * 10} fill={SOROT} opacity="0.12" />
    <rect x="510" y="800" width="60" height="1120" fill="#5a4a3a" stroke={INK} strokeWidth="6" />
    <g transform={`rotate(${Math.sin(f / 26) * 1.5} 540 800)`}>
      <path d="M180 520 H820 L900 680 L820 840 H180 Z" fill="#c8b87a" stroke={INK} strokeWidth="10" />
      {Array.from({length: 14}, (_, i) => <circle key={i} cx={200 + (i * 53) % 640} cy={540 + (i * 71) % 280} r={10 + (i % 4) * 8} fill="#8a4a20" opacity="0.7" />)}
      <text x="510" y="720" textAnchor="middle" fontFamily="Arial Black, Arial" fontWeight="900" fontSize="110" fill="#1e1a10" opacity="0.85">KOTABARU</text>
    </g>
    <Kabut y={1300} f={f} o={0.3} />
  </>);

  if (m === 'hp_sinyal' || m === 'titik_hp' || m === 'hp_padam') {
    const padam = m === 'hp_padam' ? 1 - ease((T - 0.25) / 0.5) : 1;
    return svg(<>
      <rect width="1080" height="1920" fill="#05070a" />
      <circle cx="540" cy="900" r="700" fill="#4a7ab0" opacity={0.08 * padam} />
      <HP x={540} y={960} s={2} on={padam}>
        {m === 'hp_sinyal' && (() => { const lv = Math.max(0, 4 - Math.floor(ease(T / 0.75) * 5)); return <g><rect x="-176" y="-360" width="352" height="720" fill="#101828" />
          {[0, 1, 2, 3].map((i) => <rect key={i} x={-90 + i * 50} y={40 - i * 50} width="34" height={60 + i * 50} rx="6" fill={i < lv ? '#e8eef8' : '#3a4250'} />)}
          {lv === 0 && <path d="M-60 -140 L60 -20 M60 -140 L-60 -20" stroke={MERAH} strokeWidth="24" strokeLinecap="round" opacity={0.6 + 0.4 * Math.sin(f / 3)} />}
          <text x="0" y="200" textAnchor="middle" fontFamily="Arial" fontWeight="700" fontSize="40" fill="#8a96a8">{lv === 0 ? 'Tidak ada sinyal' : 'Mencari...'}</text></g>; })()}
        {m === 'titik_hp' && <g><rect x="-176" y="-360" width="352" height="720" fill="#081626" />{Array.from({length: 8}, (_, i) => <path key={i} d={`M-176 ${-300 + i * 80} Q0 ${-320 + i * 80 + Math.sin(f / 20 + i) * 10} 176 ${-300 + i * 80}`} stroke="#10243a" strokeWidth="6" fill="none" />)}<circle cx="0" cy="0" r={30 + 30 * md(f / 30, 1)} fill={MERAH} opacity={0.5 * (1 - md(f / 30, 1))} /><circle cx="0" cy="0" r="18" fill={MERAH} stroke="#fff" strokeWidth="6" opacity={Math.floor(f / 12) % 2 ? 1 : 0.4} /></g>}
        {m === 'hp_padam' && <g><rect x="-176" y="-360" width="352" height="720" fill="#0e1a2a" /><text x="0" y="-200" textAnchor="middle" fontFamily="Arial" fontSize="80" fontWeight="700" fill="#d8e0ea">23:47</text><rect x="-150" y="-60" width="300" height="80" rx="20" fill="#2a3446" /><text x="-120" y="-10" fontFamily="Arial" fontSize="28" fill="#c8d0dc">Peta: Anda telah tiba</text></g>}
      </HP>
      {m === 'hp_padam' && <g opacity={ease((T - 0.6) / 0.25) * 0.35}><ellipse cx="540" cy="900" rx="170" ry="220" fill="#3a4250" /><circle cx="490" cy="860" r="16" fill="#0a0c10" /><circle cx="590" cy="860" r="16" fill="#0a0c10" /><path d="M500 980 Q540 1000 580 980" stroke="#0a0c10" strokeWidth="10" fill="none" /></g>}
    </>);
  }

  if (m === 'jendela_mobil') return svg(<>
    <Langit f={f} h={1200} />
    <path d="M-40 1200 Q200 620 520 560 Q800 600 1120 1100 L1120 1300 L-40 1300 Z" fill="#0e1612" />
    {Array.from({length: 7}, (_, i) => <Pohon key={i} x={120 + i * 150} y={900 + Math.abs(i - 3) * 60} s={0.55 + (i % 2) * 0.1} f={f + i * 10} />)}
    {/* cahaya keemasan samar & denyut "suara kota" dari balik bukit */}
    <g filter="url(#sj-bl)" opacity={0.3 + 0.15 * Math.sin(f / 7)}><ellipse cx="560" cy="560" rx="420" ry="90" fill={EMAS} /></g>
    {[0, 1, 2].map((i) => { const p = md(f / 40 + i / 3, 1); return <ellipse key={i} cx="560" cy="600" rx={100 + p * 600} ry={20 + p * 120} fill="none" stroke={EMAS} strokeWidth="4" opacity={0.3 * (1 - p)} />; })}
    <Kabut y={1000} f={f} o={0.3} />
    {/* bingkai jendela & bahu sopir dari belakang (orang ketiga) */}
    <path d="M0 0 H1080 V260 Q600 200 120 300 L120 1500 L1080 1500 V1920 H0 Z" fill="#101218" stroke={INK} strokeWidth="8" />
    <path d="M120 1460 H1080" stroke="#2a2e38" strokeWidth="30" />
    <g transform={`translate(0 ${Math.sin(f / 12) * 4})`}>
      <path d="M-80 1920 Q-60 1360 200 1300 Q420 1290 520 1420 L560 1920 Z" fill={JAKET} stroke={INK} strokeWidth="9" />
      <path d="M140 1300 L190 1420 L250 1300" fill="#f0b030" stroke={INK} strokeWidth="5" />
      <ellipse cx="300" cy="1120" rx="150" ry="170" fill="#141210" stroke={INK} strokeWidth="8" />
      <path d="M420 1100 Q460 1140 440 1200" stroke="#8a5a3a" strokeWidth="30" strokeLinecap="round" />
      <path d="M160 1000 Q300 920 440 1000 L440 1060 L160 1060 Z" fill="#2a3a5a" stroke={INK} strokeWidth="6" />
    </g>
  </>);

  if (m === 'kelapa') return svg(<>
    <Langit f={f} h={1300} />
    <g filter="url(#sj-bl)" opacity={0.35 + 0.15 * Math.sin(f / 9)}>{Array.from({length: 6}, (_, i) => <rect key={i} x={140 + i * 80 + Math.sin(f / 40 + i) * 20} y={620 - (i % 3) * 110} width="50" height={300 + (i % 3) * 110} fill={EMAS} />)}</g>
    <Kabut y={760} f={f} o={0.55} /><Kabut y={900} f={f + 50} o={0.45} />
    <Laut y={1100} f={f} h={300} />
    <rect x="0" y="1380" width="1080" height="540" fill="#151a16" />
    {[0, 1, 2, 3].map((i) => <Kelapa key={i} x={560 + i * 140} y={1500 + (i % 2) * 40} s={1 - i * 0.1} f={f + i * 7} lean={-14 - i * 4} />)}
    <Kabut y={1500} f={f} o={0.3} />
  </>);

  if (m === 'spion') return svg(<>
    <rect width="1080" height="1920" fill="#06080c" />
    {Array.from({length: 8}, (_, i) => { const p = md(f / 60 + i / 8, 1); return <rect key={i} x={0} y={300 + i * 200} width="1080" height="4" fill="#1a2030" opacity={0.6 * (1 - p)} />; })}
    <path d="M1080 600 L1080 1500 L860 1400 L860 700 Z" fill="#14161c" stroke={INK} strokeWidth="8" />
    <g transform="translate(470 960) rotate(-6)">
      <ellipse rx="420" ry="300" fill="#1e2028" stroke={INK} strokeWidth="10" />
      <ellipse rx="380" ry="262" fill="#0a1020" />
      <g filter="url(#sj-bl2)">{Array.from({length: 7}, (_, i) => <rect key={i} x={-260 + i * 70} y={-70 + Math.sin(f / 12 + i) * 10} width={8 + (i % 2) * 6} height={130 - (i % 3) * 30} fill={EMAS} opacity={0.35 + 0.25 * Math.sin(f / 8 + i)} />)}</g>
      <path d="M-380 60 H380" stroke="#2a3040" strokeWidth="8" />
      <path d="M-200 -240 Q0 -270 200 -240" stroke="#8a9ab0" strokeWidth="6" fill="none" opacity="0.35" />
      <text x="0" y="230" textAnchor="middle" fontFamily="Arial" fontSize="22" fill="#4a5466">OBJECTS IN MIRROR ARE CLOSER THAN THEY APPEAR</text>
    </g>
  </>);

  if (m === 'atas') return svg(<>
    <rect width="1080" height="1920" fill="#0a1410" />
    <rect x="0" y="0" width="400" height="1920" fill={LAUT} />
    {Array.from({length: 7}, (_, i) => <path key={i} d={`M${330 - i * 40} 0 Q${300 - i * 40 + Math.sin(f / 15 + i) * 20} 960 ${330 - i * 40} 1920`} stroke="#1c3450" strokeWidth="6" fill="none" />)}
    <path d={`M400 0 Q${380 + Math.sin(f / 18) * 10} 960 400 1920`} stroke="#c8d8e8" strokeWidth="12" opacity="0.4" fill="none" />
    <rect x="420" y="0" width="80" height="1920" fill="#2a2a20" />
    <rect x="500" y="0" width="300" height="1920" fill={ASPAL} />
    {Array.from({length: 10}, (_, i) => <rect key={i} x="645" y={i * 200 + 40} width="10" height="100" fill="#d8d0a8" opacity="0.6" />)}
    {Array.from({length: 14}, (_, i) => <circle key={i} cx={880 + (i % 3) * 70} cy={i * 140 + 40} r={80 + (i % 3) * 20} fill={i % 2 ? DAUN : DAUN_L} transform={`rotate(${Math.sin(f / 20 + i) * 2} ${880 + (i % 3) * 70} ${i * 140 + 40})`} />)}
    <g transform="translate(650 960)"><path d="M0 -40 L-260 -200 L260 -200 Z" fill={SOROT} opacity="0.15" transform="rotate(180)" /><rect x="-70" y="-150" width="140" height="300" rx="20" fill="#d8d8d0" stroke={INK} strokeWidth="6" /><rect x="-60" y="-120" width="120" height="70" rx="10" fill="#1a2030" /><rect x="-64" y="-20" width="128" height="160" fill="#c8c8c0" stroke={INK} strokeWidth="4" />{[-1, 1].map((sd) => <circle key={sd} cx={sd * 44} cy="-160" r="12" fill="#fff4c8" />)}</g>
    <Kabut y={700} f={f} o={0.35} /><Kabut y={1300} f={f + 60} o={0.3} />
  </>);

  if (m === 'depan_gerbang') return svg(<>
    <Langit f={f} h={1100} />
    <Pohon x={100} y={1100} s={0.8} f={f} /><Pohon x={1000} y={1100} s={0.85} f={f + 30} />
    <Gerbang x={600} y={1200} s={0.75} f={f} />
    <rect x="0" y="1150" width="1080" height="770" fill="#0c120e" />
    <Jalan top={1160} />
    <Sorot x={200} y={1560} ang={-14} len={1200} f={f} o={0.16} />
    <Kabut y={1150} f={f} o={0.4} /><Kabut y={1500} f={f + 50} o={0.25} />
  </>);

  if (m === 'kaki_aspal') {
    const step = ease(T * 1.6);
    return svg(<>
      <rect width="1080" height="1920" fill={ASPAL} />
      {Array.from({length: 60}, (_, i) => <circle key={i} cx={(i * 197) % 1080} cy={(i * 113) % 1920} r={2 + (i % 3)} fill="#3a404a" />)}
      <ellipse cx="540" cy="1300" rx="520" ry="300" fill="#4a6a8a" opacity={0.18 + 0.05 * Math.sin(f / 6)} />
      <circle cx="560" cy="1260" r="600" fill={SOROT} opacity="0.08" />
      {[[240, 1100, 20], [760, 1220, -40], [330, 1450, 70], [820, 1500, 10], [600, 1640, -60]].map(([x, y, r], i) => <g key={i} transform={`translate(${x} ${y}) rotate(${r})`}><path d="M-60 0 Q0 -40 60 0 Q0 40 -60 0 Z" fill={['#7a5a2a', '#8a6a30', '#5a4a24'][i % 3]} stroke={INK} strokeWidth="3" /><path d="M-60 0 H60" stroke="#3a2a14" strokeWidth="3" /></g>)}
      <g transform={`translate(0 ${(1 - step) * -260})`}>
        <path d="M430 -20 L420 1000 L640 1000 L650 -20 Z" fill="#2a2e36" stroke={INK} strokeWidth="8" />
        <path d="M400 960 Q380 1180 420 1220 H780 Q830 1200 810 1120 Q740 1020 640 960 Z" fill="#2a1e16" stroke={INK} strokeWidth="9" />
        <path d="M410 1210 H800" stroke="#0e0a08" strokeWidth="18" />
        {[0, 1, 2].map((j) => <path key={j} d={`M${560 + j * 40} ${1010 + j * 26} l50 -14`} stroke="#c8a86a" strokeWidth="6" />)}
      </g>
      {step > 0.95 && [0, 1, 2, 3].map((i) => <circle key={'p' + i} cx={420 + i * 120} cy={1230 - ((f % 20) / 20) * 40} r="6" fill="#9ab0c8" opacity={0.5 * (1 - (f % 20) / 20)} />)}
    </>);
  }

  if (m === 'lorong_kabut') return svg(<>
    <rect width="1080" height="1920" fill="#060a12" />
    <path d="M540 820 L1080 1920 L0 1920 Z" fill="#141820" />
    {Array.from({length: 12}, (_, i) => { const p = md(i / 12 + f / 160, 1); const y = 820 + Math.pow(p, 2) * 1100; return <g key={i}><rect x={540 - 6 - p * 20} y={y} width={12 + p * 40} height={10 + p * 80} fill="#c8d0d8" opacity={0.4 * p} /><circle cx={540 - 80 - p * 600} cy={y - 120 - p * 500} r={4 + p * 14} fill={EMAS} opacity={0.5 * p} /><circle cx={540 + 80 + p * 600} cy={y - 120 - p * 500} r={4 + p * 14} fill={EMAS} opacity={0.5 * p} /></g>; })}
    <g filter="url(#sj-bl)">{[0, 1, 2, 3].map((i) => <ellipse key={i} cx={540} cy={820 + i * 180} rx={160 + i * 180} ry={110 + i * 50} fill="#e6ecf2" opacity={0.28 - i * 0.05 + 0.05 * Math.sin(f / 10 + i)} />)}</g>
    {Array.from({length: 8}, (_, i) => <Pohon key={i} x={i < 4 ? 60 + i * 80 : 760 + (i - 4) * 80} y={1100 + (i % 4) * 140} s={0.9 - (i % 4) * 0.1} f={f + i * 9} />)}
    <rect x="-40" y="0" width="300" height="1920" fill="url(#sj-batu)" stroke={INK} strokeWidth="9" />
    <rect x="-40" y="0" width="300" height="1920" fill="#000" opacity="0.4" />
  </>);

  if (m === 'monumen_bawah') return svg(<>
    <Langit f={f} />
    {[0, 1].map((i) => <ellipse key={i} cx={md(f * 0.7 + i * 700, 1600) - 260} cy={300 + i * 260} rx="300" ry="40" fill="#18283e" opacity="0.8" />)}
    <path d="M320 1920 L420 300 L660 300 L760 1920 Z" fill="url(#sj-batu)" stroke={INK} strokeWidth="10" />
    <path d="M320 1920 L420 300 L660 300 L760 1920 Z" fill="#000" opacity="0.35" />
    <path d="M360 300 L540 120 L720 300 Z" fill={BATU} stroke={INK} strokeWidth="9" />
    <path d="M380 1920 L470 700" stroke={BATU_L} strokeWidth="8" opacity="0.35" />
    <Kabut y={1600} f={f} o={0.35} />
  </>);

  if (m === 'gerbang_samping') return svg(<>
    <Langit f={f} h={1200} />
    <Pohon x={760} y={1150} s={0.9} f={f} /><Pohon x={1000} y={1180} s={0.8} f={f + 30} />
    <rect x="0" y="1200" width="1080" height="720" fill="#0e140f" />
    <path d="M0 1500 L1080 1300 L1080 1920 L0 1920 Z" fill={ASPAL} />
    <Sorot x={-60} y={1700} ang={-18} len={1300} f={f} o={0.14} />
    <ellipse cx="620" cy="1650" rx="260" ry="40" fill={SOROT} opacity={0.12 + 0.03 * Math.sin(f / 3)} />
    <Kabut y={1300} f={f} o={0.35} />
  </>);

  if (m === 'batu_wajah') return svg(<>
    <rect width="1080" height="1920" fill="url(#sj-batu)" />
    <rect width="1080" height="1920" fill="#050608" opacity="0.72" />
    <circle cx="540" cy="820" r="560" fill={SOROT} opacity={0.06 + 0.02 * Math.sin(f / 5)} />
    {Array.from({length: 10}, (_, i) => { const p = md(f / 26 + i / 10, 1); return <circle key={i} cx={100 + (i * 101) % 880} cy={200 + p * 1600} r="5" fill="#b8c8d8" opacity={0.4 * (1 - p)} />; })}
  </>);

  if (m === 'semak' || m === 'kelapa_batang') return svg(<>
    <Langit f={f} h={1200} />
    {m === 'semak' && <><Kelapa x={200} y={1300} s={0.9} f={f} lean={8} /><Kelapa x={880} y={1300} s={0.85} f={f + 20} lean={-10} /><rect x="0" y="1200" width="1080" height="720" fill="#0c120e" /><path d="M0 1500 L1080 1450 L1080 1920 L0 1920 Z" fill={ASPAL} /><g opacity={0.6 + 0.4 * Math.sin(f / 4)}><path d="M1080 1700 L200 1300 L200 1500 Z" fill="#ff4a3a" opacity="0.08" /></g><path d={`M1080 1650 L${300 + Math.sin(f / 10) * 40} 1200 L${300 + Math.sin(f / 10) * 40} 1600 Z`} fill={SOROT} opacity="0.1" /></>}
    {m === 'kelapa_batang' && <><rect width="1080" height="1920" fill="#060a10" /><path d="M320 -40 Q300 960 360 1960 L760 1960 Q720 960 740 -40 Z" fill="#4a3a2c" stroke={INK} strokeWidth="10" />{Array.from({length: 18}, (_, i) => <path key={i} d={`M${310 + (i % 2) * 6} ${i * 110} Q540 ${i * 110 + 30} ${750 - (i % 2) * 6} ${i * 110 - 10}`} stroke="#2a1e14" strokeWidth="10" fill="none" />)}{Array.from({length: 6}, (_, i) => <path key={'c' + i} d={`M${360 + i * 60} ${1100 + Math.sin(i) * 40} l${10 - i * 4} ${60 + ease(T * 1.5) * 60}`} stroke="#d8c8a8" strokeWidth="4" opacity={ease(T * 1.5)} />)}</>}
    <Kabut y={1350} f={f} o={0.3} />
  </>);

  if (m === 'jalan_jauh') return svg(<>
    <Langit f={f} h={1100} />
    <Laut y={1000} f={f} h={120} />
    {Array.from({length: 14}, (_, i) => <circle key={i} cx={460 + (i * 23) % 160} cy={1030 + (i % 3) * 6} r="3" fill={EMAS} opacity={0.4 + 0.4 * Math.sin(f / 5 + i)} />)}
    <rect x="0" y="1060" width="1080" height="860" fill="#0c120e" />
    <Jalan top={1070} />
    <Pohon x={80} y={1600} s={1} f={f} /><Pohon x={1000} y={1620} s={1.05} f={f + 30} />
    <Kabut y={1100} f={f} o={0.35} />
  </>);

  if (m === 'jendela_lintas') return svg(<>
    <rect width="1080" height="1920" fill="#06080c" />
    <rect x="100" y="300" width="880" height="1000" rx="60" fill="#2a4262" /><circle cx="700" cy="560" r="300" fill="#8aa4c8" opacity="0.3" />
    {Array.from({length: 7}, (_, i) => { const x = md(-f * 40 + i * 300, 2100) - 500; return <g key={i}><rect x={x} y="380" width="60" height="760" fill="#020304" />{[-80, 0, 80].map((d) => <circle key={d} cx={x + 30 + d} cy={400 + Math.abs(d) * 0.6} r="110" fill="#030605" />)}</g>; })}
    <rect x="100" y="1120" width="880" height="180" fill="#0a1410" />{Array.from({length: 10}, (_, i) => { const x = md(-f * 90 + i * 170, 1700) - 300; return <rect key={'m' + i} x={x} y="1140" width="90" height="10" fill="#c8d0a8" opacity="0.3" />; })}
    <path d="M140 340 L400 340" stroke="#8a9ab0" strokeWidth="6" opacity="0.25" />
    <path d="M0 0 H1080 V300 H100 V1300 H980 V300 H1080 V1920 H0 Z" fill="#14161c" stroke={INK} strokeWidth="10" />
    <rect x="160" y="1400" width="760" height="120" rx="20" fill="#1e2028" />
    <rect x="200" y="1430" width="120" height="60" rx="10" fill="#c83a3a" opacity="0.8" />
  </>);

  if (m === 'hp_meja') return svg(<>
    <rect width="1080" height="1920" fill="#5a3e28" />
    {Array.from({length: 14}, (_, i) => <path key={i} d={`M0 ${i * 150 + 40} Q540 ${i * 150 + Math.sin(i) * 30} 1080 ${i * 150 + 60}`} stroke="#4a3220" strokeWidth="10" fill="none" />)}
    <circle cx="540" cy="700" r="800" fill="#fff4d8" opacity={0.12 + 0.02 * Math.sin(f / 8)} />
    <rect x="700" y="200" width="260" height="260" rx="130" fill="#e8e4d8" stroke={INK} strokeWidth="8" /><circle cx="830" cy="330" r="90" fill="#3a2a1a" />
    <HP x={500} y={1000} s={1.3}><Peta f={f} laut t={ease(T)} /><circle cx="60" cy={-60 - 120} r={14 + 4 * Math.sin(f / 4)} fill={MERAH} stroke="#fff" strokeWidth="4" /></HP>
  </>);

  if (m === 'jendela_kamar') {
    const muncul = ease((T - 0.2) / 0.15) * (1 - ease((T - 0.7) / 0.15));
    return svg(<>
      <rect width="1080" height="1920" fill="#0e0c0a" />
      <rect x="200" y="380" width="680" height="1020" fill="#06090f" stroke="#e8e4d8" strokeWidth="26" />
      <path d="M540 380 V1400 M200 890 H880" stroke="#e8e4d8" strokeWidth="18" />
      <g opacity={0.5 + 0.2 * Math.sin(f / 9)}>{Array.from({length: 4}, (_, i) => <path key={i} d={`M${220 + i * 160} 1380 Q${260 + i * 160} 900 ${230 + i * 160} 400`} stroke="#18283e" strokeWidth="40" fill="none" />)}</g>
      <g opacity={muncul}><ellipse cx="380" cy="660" rx="120" ry="170" fill="#000" opacity="0.6" /><circle cx="350" cy="650" r="13" fill={MERAH} /><circle cx="412" cy="650" r="13" fill={MERAH} /><circle cx="380" cy="650" r="70" fill={MERAH} opacity="0.12" /></g>
      <path d={`M150 330 Q${300 + Math.sin(f / 12) * 20} 900 ${180 + Math.sin(f / 10) * 30} 1460 L120 1460 L120 330 Z`} fill="#3a4a6a" opacity="0.85" />
      <rect x="150" y="1400" width="780" height="50" fill="#d8d4c8" />
    </>);
  }

  if (m === 'ombak') return svg(<>
    <Langit f={f} h={1000} />
    <Laut y={900} f={f} h={700} />
    <path d="M0 1500 Q540 1460 1080 1520 L1080 1920 L0 1920 Z" fill="#1c1e1a" />
    {[0, 1, 2].map((i) => { const p = md(f / 45 + i / 3, 1); const y = 1480 - p * 120; return <path key={i} d={`M-60 ${y} Q270 ${y - 50 * (1 - p)} 540 ${y} T1140 ${y}`} stroke="#d8e4ec" strokeWidth={22 * (1 - p)} fill="none" opacity={0.7 * (1 - p)} />; })}
    {(() => { const p = md(f / 45, 1); return <g opacity={Math.sin(p * Math.PI)}>{Array.from({length: 18}, (_, i) => <circle key={i} cx={80 + i * 55} cy={1480 - Math.sin(p * Math.PI) * (60 + (i % 4) * 30)} r={10 + (i % 3) * 8} fill="#d8e4ec" opacity="0.5" />)}</g>; })()}
    <Kabut y={1000} f={f} o={0.25} />
  </>);

  return svg(<rect width="1080" height="1920" fill="#f0a" />);
};
export default Saranjana;
