import React from 'react';
import type {AssetProps} from '../../engine/types';

// Tanjakan Emen (Subang) malam — "Ciri Geometri Utama": jalan aspal pegunungan menanjak curam & berkelok tajam, tebing tanah + hutan pinus gelap di kiri,
// jurang berkabut di kanan, tanpa lampu jalan, hanya sorot lampu depan kendaraan & pantulan merah lampu rem.
// Warna khas: merah gelap lampu rem + hitam pekat kabut pegunungan. SEMUA pose bergerak (kabut, wiper, kedip, garis jalan melaju, embun).
const INK = '#040404';
const ASPAL = '#1c1e22', ASPAL_L = '#2e3036', TEBING = '#3a2e22', TEBING_D = '#241c14', PINUS = '#0e1a12', PINUS_L = '#1a2e1e', KABUT = '#8a929a', LANGIT = '#070b14',
  SOROT = '#ffe6a8', REM = '#ff2418', DASBOR = '#ff9a2a', KAB = '#121418';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const md = (a: number, b: number) => ((a % b) + b) % b;

const Defs = () => <defs>
  <filter id="em-bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="28" /></filter>
  <filter id="em-bl2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" /></filter>
  <radialGradient id="em-sorot" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor={SOROT} stopOpacity="0.55" /><stop offset="1" stopColor={SOROT} stopOpacity="0" /></radialGradient>
  <radialGradient id="em-rem" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor={REM} stopOpacity="0.5" /><stop offset="1" stopColor={REM} stopOpacity="0" /></radialGradient>
</defs>;
const Kabut: React.FC<{y: number; f: number; o?: number; sp?: number}> = ({y, f, o = 0.35, sp = 1}) => <g opacity={o} filter="url(#em-bl)">
  <ellipse cx={md(f * 1.4 * sp, 1700) - 300} cy={y} rx="600" ry="110" fill={KABUT} />
  <ellipse cx={md(f * 0.9 * sp + 800, 1700) - 300} cy={y + 140} rx="520" ry="90" fill={KABUT} />
</g>;
const Pinus: React.FC<{x: number; y: number; s: number; f: number}> = ({x, y, s, f}) => <g transform={`translate(${x} ${y}) scale(${s}) rotate(${Math.sin(f / 26 + x) * 1.5})`}>
  <rect x="-14" y="-700" width="28" height="700" fill="#0a0806" />
  {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M0 ${-800 + i * 120} L${-90 - i * 24} ${-640 + i * 120} L${90 + i * 24} ${-640 + i * 120} Z`} fill={i % 2 ? PINUS : PINUS_L} />)}
</g>;
const Langit: React.FC<{f: number; h?: number}> = ({f, h = 1920}) => <g>
  <rect width="1080" height={h} fill={LANGIT} />
  {Array.from({length: 18}, (_, i) => <circle key={i} cx={(i * 197) % 1080} cy={(i * 131) % 600} r={1.5 + (i % 2)} fill="#dce4f0" opacity={0.15 + 0.35 * Math.abs(Math.sin(f / 15 + i))} />)}
</g>;
// jalan berkelok menanjak dalam perspektif — ruas lurus bawah lalu belok ke kiri ke atas
const Jalan: React.FC<{f: number; sp?: number; garis?: boolean}> = ({f, sp = 0, garis = true}) => <g>
  <path d="M120 1920 Q300 1400 560 1150 Q700 1010 560 900 Q460 830 380 860 L440 860 Q560 840 640 920 Q820 1040 680 1200 Q520 1420 980 1920 Z" fill={ASPAL} />
  {garis && Array.from({length: 9}, (_, i) => { const p = md(i / 9 + f * sp, 1); const t = 1 - p; const x = 560 + (t < 0.5 ? (550 - 560) * t * 2 : -100 * (t - 0.5) * 2); const y = 1920 - Math.pow(p, 0.7) * 1040; return <rect key={i} x={x - 4 - (1 - p) * 12} y={y} width={8 + (1 - p) * 24} height={10 + (1 - p) * 60} fill="#e8e4d0" opacity={0.65} transform={`rotate(${-20 * p} ${x} ${y})`} />; })}
  <path d="M120 1920 Q300 1400 560 1150 Q700 1010 560 900" stroke="#c8c4b0" strokeWidth="6" fill="none" opacity="0.3" />
</g>;

const Emen: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const m = pose ?? 'tanjakan_wide';
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920"><Defs />{c}</svg>;

  if (m === 'tanjakan_wide' || m === 'mobil_tikung' || m === 'tikungan_kosong' || m === 'belakang_kosong') {
    const sorot = m === 'tanjakan_wide';
    return svg(<>
      <Langit f={f} h={1100} />
      <path d="M-40 1920 L-40 400 Q200 500 300 800 Q380 1000 260 1400 L200 1920 Z" fill={TEBING} />
      {[0, 1, 2, 3, 4].map((i) => <Pinus key={i} x={20 + i * 70} y={560 + i * 90} s={0.8 - i * 0.05} f={f + i * 7} />)}
      <path d="M700 1920 L1080 1920 L1080 1000 Q900 1100 780 1400 Z" fill="#05070a" />
      <Jalan f={f} sp={sorot ? 0.004 : 0} />
      <path d="M680 1200 Q520 1420 980 1920" stroke="#5a5a52" strokeWidth="14" fill="none" />
      {Array.from({length: 7}, (_, i) => { const t = i / 7; return <rect key={i} x={700 + t * 260} y={1220 + t * 660} width="12" height={30 + t * 40} fill="#e8e0c8" />; })}
      {sorot && <><path d={`M420 1700 L${640 + Math.sin(f / 30) * 10} 1000 L${760 + Math.sin(f / 30) * 10} 1040 Z`} fill={SOROT} opacity="0.12" /><circle cx="430" cy="1700" r="16" fill="#fff4d0" /><circle cx="500" cy="1690" r="16" fill="#fff4d0" /></>}
      <Kabut y={1000} f={f} o={0.5} /><Kabut y={1350} f={f + 60} o={0.35} />
      <rect width="1080" height="1920" fill="#000" opacity="0.15" />
    </>);
  }

  if (m === 'kaca_wiper' || m === 'pov_tikungan' || m === 'spion_tengah') {
    const wiper = m === 'kaca_wiper'; const sw = Math.sin(f / 9) * 70;
    return svg(<>
      <Langit f={f} h={1200} />
      <path d="M-40 1100 Q300 880 480 860 L520 860 Q620 1000 1120 1100 L1120 1300 L-40 1300 Z" fill={TEBING_D} />
      <path d="M400 1300 Q460 960 520 860 L560 860 Q600 960 760 1300 Z" fill={ASPAL_L} />
      <path d={`M580 1300 L${360 + Math.sin(f / 28) * 30} 860 L${700 + Math.sin(f / 28) * 30} 860 Z`} fill={SOROT} opacity="0.14" />
      {Array.from({length: 6}, (_, i) => { const p = md(i / 6 + f / 50, 1); return <rect key={i} x={538 - p * 20} y={880 + p * 400} width={6 + p * 18} height={10 + p * 40} fill="#e8e4d0" opacity="0.6" />; })}
      <Kabut y={900} f={f} o={0.65} /><Kabut y={1100} f={f + 40} o={0.55} />
      {wiper && <g><rect x="0" y="0" width="1080" height="1300" fill="#c8d0d8" opacity={0.28} filter="url(#em-bl2)" /><g opacity="0.85">{Array.from({length: 40}, (_, i) => <circle key={i} cx={(i * 97) % 1080} cy={(i * 61) % 1200} r={3 + (i % 3) * 2} fill="#e8eef4" opacity="0.5" />)}</g><path d={`M540 1300 L${540 + Math.sin((sw - 90) * Math.PI / 180) * 900} ${1300 - Math.cos((sw - 90) * Math.PI / 180) * 900}`} stroke="#0a0a0a" strokeWidth="22" transform={`rotate(${sw + 90} 540 1300)`} /></g>}
      <path d="M0 0 H1080 V180 Q540 120 0 180 Z" fill={KAB} />
      <path d="M0 180 L120 1300 L0 1300 Z M1080 180 L960 1300 L1080 1300 Z" fill={KAB} />
      <path d="M0 1260 Q540 1200 1080 1260 L1080 1920 L0 1920 Z" fill={KAB} stroke={INK} strokeWidth="8" />
      {!wiper && <g transform={`translate(0 ${Math.sin(f / 14) * 3})`}>
        <path d="M80 1920 Q100 1450 300 1400 Q500 1380 560 1520 L600 1920 Z" fill="#2a3042" stroke={INK} strokeWidth="9" />
        <ellipse cx="330" cy="1220" rx="140" ry="160" fill="#141210" stroke={INK} strokeWidth="8" />
        <path d={m === 'spion_tengah' ? 'M440 1200 Q480 1180 470 1260' : 'M200 1210 Q180 1260 210 1300'} stroke="#8a5a3a" strokeWidth="30" strokeLinecap="round" />
        <g transform={`translate(560 1620)`}><circle r="260" fill="none" stroke="#2a2c32" strokeWidth="44" /><path d="M-240 20 H240" stroke="#2a2c32" strokeWidth="40" /></g>
      </g>}
      {m === 'spion_tengah' && <g><rect x="560" y="190" width="360" height="130" rx="40" fill="#060608" stroke="#3a3c44" strokeWidth="12" /><rect x="580" y="208" width="320" height="94" rx="30" fill="#0a0a0e" /><g opacity={ease((T - 0.5) / 0.2) * (0.3 + 0.2 * Math.sin(f / 4))}><circle cx="720" cy="250" r="6" fill={REM} /><circle cx="746" cy="250" r="6" fill={REM} /></g><path d="M740 120 V190" stroke="#2a2a2a" strokeWidth="14" /></g>}
      <circle cx="900" cy="1500" r="18" fill={DASBOR} opacity={0.6 + 0.3 * Math.sin(f / 5)} />
    </>);
  }

  if (m === 'dasbor' || m === 'tuas_kaca') {
    const tuas = m === 'tuas_kaca';
    return svg(<>
      <rect width="1080" height="1920" fill={KAB} />
      {!tuas && <g>
        <path d="M80 600 Q540 440 1000 600 L1000 1300 Q540 1420 80 1300 Z" fill="#08090c" stroke="#2a2c34" strokeWidth="10" />
        {[[320, 900], [760, 900]].map(([x, y], i) => <g key={i}><circle cx={x} cy={y} r="190" fill="#0c0e14" stroke="#3a3e48" strokeWidth="10" />{Array.from({length: 9}, (_, k) => <rect key={k} x={x - 4} y={y - 170} width="8" height="26" fill="#6a7080" transform={`rotate(${-120 + k * 30} ${x} ${y})`} />)}<path d={`M${x} ${y} L${x} ${y - 140}`} stroke={REM} strokeWidth="8" transform={`rotate(${-60 + i * 30 + Math.sin(f / 9) * 6} ${x} ${y})`} /></g>)}
        {[[440, 1180], [540, 1180], [640, 1180], [540, 700]].map(([x, y], i) => { const on = Math.floor(f / 8 + i) % 3 !== 0 ? 1 : 0.2; return <g key={'i' + i} opacity={on}><rect x={x - 34} y={y - 24} width="68" height="48" rx="10" fill={DASBOR} /><circle cx={x} cy={y} r="70" fill={DASBOR} opacity="0.2" /></g>; })}
        <text x="540" y="1060" textAnchor="middle" fontFamily="Arial" fontWeight="700" fontSize="44" fill={DASBOR} opacity={Math.floor(f / 6) % 2 ? 1 : 0.3}>! LOW</text>
      </g>}
      {tuas && <g>
        <rect x="0" y="0" width="1080" height="900" fill="#0a0e16" />
        <rect x="0" y="0" width="1080" height="900" fill="#c8d0d8" opacity={0.05 + ease(T) * 0.25} />
        {Array.from({length: 60}, (_, i) => <circle key={i} cx={(i * 97) % 1080} cy={(i * 53) % 880} r={2 + (i % 3) * 2} fill="#e8eef4" opacity={ease(T * 1.5 - (i % 6) * 0.1) * 0.6} />)}
        <rect x="0" y="900" width="1080" height="1020" fill="#1a1c22" stroke={INK} strokeWidth="8" />
        <rect x="360" y="1140" width="360" height="200" rx="30" fill="#2a2c34" stroke={INK} strokeWidth="6" />
        <rect x="420" y="1180" width="110" height="120" rx="16" fill="#3a3e48" /><rect x="550" y="1180" width="110" height="120" rx="16" fill="#3a3e48" />
        <path d="M475 1270 V1210 M455 1230 L475 1210 L495 1230 M605 1270 V1210 M585 1230 L605 1210 L625 1230" stroke="#c8ccd4" strokeWidth="6" fill="none" />
        <circle cx="690" cy="1160" r="10" fill={REM} opacity={0.7 + 0.3 * Math.sin(f / 4)} />
        {[0, 1, 2].map((i) => { const p = md(f / 30 + i / 3, 1); return <path key={i} d={`M${200 + i * 300} ${200 + p * 700} v30`} stroke="#e8eef4" strokeWidth="4" opacity={0.6 * (1 - p)} />; })}
      </g>}
    </>);
  }

  if (m === 'roda') return svg(<>
    <rect width="1080" height="1920" fill="#0a0c0e" />
    <path d="M-40 0 L520 0 L340 1920 L-40 1920 Z" fill={TEBING} />
    {Array.from({length: 10}, (_, i) => <circle key={i} cx={md(80 + i * 80 - f * 6, 520)} cy={200 + i * 150} r={20 + (i % 3) * 10} fill={TEBING_D} />)}
    <rect x="300" y="1300" width="780" height="620" fill={ASPAL} />
    {Array.from({length: 6}, (_, i) => <ellipse key={'g' + i} cx={md(400 + i * 160 - f * 10, 900) + 300} cy={1500 + (i % 2) * 120} rx="60" ry="10" fill="#8a9aaa" opacity="0.25" />)}
    <path d="M300 640 L1080 560 L1080 1300 L300 1300 Z" fill="#cfd0cc" stroke={INK} strokeWidth="9" />
    <path d="M300 640 L1080 560 L1080 700 L300 760 Z" fill="#a8aaa6" />
    <g transform={`translate(700 1300) rotate(${f * 8})`}><circle r="220" fill="#111" stroke="#2e2e2e" strokeWidth="20" /><circle r="120" fill="#7a7a80" stroke={INK} strokeWidth="6" />{[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M0 0 L${Math.cos(i * 1.256) * 120} ${Math.sin(i * 1.256) * 120}`} stroke="#3a3a3e" strokeWidth="18" />)}</g>
    {Array.from({length: 6}, (_, i) => { const p = md(f / 12 + i / 6, 1); return <circle key={'c' + i} cx={460 - p * 200} cy={1500 - Math.sin(p * Math.PI) * 120} r="7" fill="#8a9aaa" opacity={0.6 * (1 - p)} />; })}
    <Kabut y={400} f={f} o={0.35} />
  </>);

  if (m === 'setir' || m === 'klakson') {
    const kl = m === 'klakson'; const sh = kl ? Math.sin(f * 2.6) * 8 : Math.sin(f * 1.3) * 2;
    return svg(<>
      <rect width="1080" height="1920" fill={KAB} />
      <rect x="0" y="0" width="1080" height="700" fill="#0a1018" /><g filter="url(#em-bl)"><ellipse cx={md(f * 2, 1600) - 260} cy="400" rx="600" ry="160" fill={KABUT} opacity="0.4" /></g>
      <g transform={`translate(${540 + sh} 1200)`}>
        <circle r="420" fill="none" stroke="#9aa0ac" strokeWidth="80" /><circle r="420" fill="none" stroke="#2a2c34" strokeWidth="64" />
        <path d="M-400 40 H400 M0 40 V400" stroke="#2a2c34" strokeWidth="80" /><circle r="130" fill="#3a3e48" stroke={INK} strokeWidth="8" />
        <text x="0" y="16" textAnchor="middle" fontFamily="Arial" fontWeight="900" fontSize="50" fill="#6a7080">♪</text>
        {kl && [0, 1, 2].map((i) => { const p = md(f / 10 + i / 3, 1); return <circle key={i} r={140 + p * 300} fill="none" stroke="#e8e4d0" strokeWidth="6" opacity={0.5 * (1 - p)} />; })}
      </g>
      {[-1, 1].map((sd) => <g key={sd} transform={`translate(${540 + sh + sd * (kl ? 60 : 400)} ${kl ? 1180 : 1120}) rotate(${sd * (kl ? 10 : 30)})`}>
        <path d="M0 0 L-80 700 L100 720 L130 20 Z" fill="#2a3042" stroke={INK} strokeWidth="8" />
        <path d="M-30 -20 Q-60 -150 20 -190 Q110 -210 150 -130 Q160 -50 120 10 Z" fill="#b07a54" stroke={INK} strokeWidth="7" />
        {[0, 1, 2, 3].map((i) => <path key={i} d={`M${-10 + i * 36} -180 q-8 -50 12 -54 q20 4 14 54`} fill="#b07a54" stroke={INK} strokeWidth="5" />)}
      </g>)}
      {!kl && <circle cx="240" cy="700" r="30" fill={Math.floor(f / 10) % 2 ? '#3ac85a' : '#1a3a20'} />}
    </>);
  }

  if (m === 'atas_mobil') return svg(<>
    <rect width="1080" height="1920" fill="#0a120c" />
    {Array.from({length: 40}, (_, i) => <circle key={i} cx={(i * 131) % 1080} cy={(i * 97) % 1920} r={70 + (i % 3) * 20} fill={i % 2 ? PINUS : PINUS_L} transform={`rotate(${Math.sin(f / 20 + i) * 2} ${(i * 131) % 1080} ${(i * 97) % 1920})`} />)}
    <path d="M300 1960 Q300 1500 600 1300 Q900 1100 700 800 Q500 500 760 200 Q900 40 800 -40" stroke={ASPAL} strokeWidth="200" fill="none" />
    <path d="M300 1960 Q300 1500 600 1300 Q900 1100 700 800 Q500 500 760 200 Q900 40 800 -40" stroke="#c8c4b0" strokeWidth="6" strokeDasharray="40 40" fill="none" opacity="0.6" />
    <g transform="translate(640 1260) rotate(-50)"><path d="M0 -40 L-260 -240 L260 -240 Z" fill={SOROT} opacity="0.15" transform="rotate(0)" /><rect x="-60" y="-110" width="120" height="220" rx="30" fill="#c8c8c0" stroke={INK} strokeWidth="6" /><rect x="-50" y="-80" width="100" height="60" rx="10" fill="#1a2030" /><rect x="-50" y="40" width="100" height="40" rx="8" fill="#1a2030" />{[-1, 1].map((sd) => <circle key={sd} cx={sd * 36} cy="104" r="10" fill={REM} />)}</g>
    <Kabut y={700} f={f} o={0.45} /><Kabut y={1500} f={f + 60} o={0.35} />
  </>);

  if (m === 'tebing_bawah') return svg(<>
    <Langit f={f} />
    <path d="M-40 1920 L-40 200 Q300 300 500 700 Q620 1000 560 1920 Z" fill={TEBING} />
    {[0, 1, 2, 3, 4, 5].map((i) => <Pinus key={i} x={60 + i * 90} y={500 + i * 60} s={1.3 - i * 0.1} f={f + i * 9} />)}
    <rect x="0" y="0" width="1080" height="1920" fill={REM} opacity={0.05 + 0.02 * Math.sin(f / 5)} />
    <Kabut y={1400} f={f} o={0.4} />
  </>);

  if (m === 'spion_kiri' || m === 'pocong_wajah' || m === 'pohon_seberang') return svg(<>
    <rect width="1080" height="1920" fill="#08060a" />
    {m !== 'pocong_wajah' && <><path d="M-40 1920 L-40 600 Q300 700 420 1000 Q480 1300 400 1920 Z" fill={TEBING_D} /><rect x="0" y="1500" width="1080" height="420" fill={ASPAL} />{[0, 1, 2, 3].map((i) => <Pinus key={i} x={100 + i * 260} y={1200} s={0.9} f={f + i * 9} />)}</>}
    <ellipse cx="540" cy="1100" rx="700" ry="800" fill="url(#em-rem)" opacity={m === 'pohon_seberang' ? 0.15 : 0.75} />
    {m === 'pohon_seberang' && (() => { const mu = ease((T - 0.2) / 0.15) * (1 - ease((T - 0.7) / 0.15)); return <><rect width="1080" height="1920" fill="#f4e0a0" opacity="0.04" /><g opacity={mu}><ellipse cx="560" cy="1000" rx="120" ry="160" fill="#000" opacity="0.6" /><circle cx="530" cy="990" r="13" fill={REM} /><circle cx="590" cy="990" r="13" fill={REM} /><circle cx="560" cy="990" r="70" fill={REM} opacity="0.12" /></g>{[0, 1].map((i) => <Pinus key={'f' + i} x={i ? 980 : 120} y={1950} s={1.8} f={f + i * 20} />)}</>; })()}
    <Kabut y={1450} f={f} o={0.4} />
  </>);

  if (m === 'depan_sorot' || m === 'kunti_wajah') return svg(<>
    <rect width="1080" height="1920" fill="#06070a" />
    {m === 'depan_sorot' && <><path d="M-200 1920 L460 900 L620 900 L1280 1920 Z" fill={ASPAL_L} /><path d="M540 900 L540 1920" stroke="#e8e4d0" strokeWidth="14" strokeDasharray="80 60" strokeDashoffset={-f * 30} /><path d="M-100 1920 L470 900 L610 900 L1180 1920 Z" fill={SOROT} opacity={0.14 + 0.03 * Math.sin(f / 2)} /></>}
    <ellipse cx="540" cy={m === 'depan_sorot' ? 1100 : 860} rx="640" ry="700" fill="url(#em-sorot)" opacity={m === 'kunti_wajah' ? 0.5 + 0.2 * Math.sin(f) : 0.8} />
    {m === 'kunti_wajah' && Array.from({length: 10}, (_, i) => <rect key={i} x={md(i * 137 + f * 80, 1300) - 200} y={200 + i * 170} width="300" height="6" fill="#e8e4d0" opacity="0.18" />)}
    <Kabut y={1000} f={f * 2} o={0.35} />
  </>);

  if (m === 'kota_jauh' || m === 'jurang') {
    const kota = m === 'kota_jauh';
    return svg(<>
      <Langit f={f} h={1200} />
      {kota && Array.from({length: 40}, (_, i) => <circle key={i} cx={340 + (i * 37) % 420} cy={1010 + (i % 4) * 10} r="4" fill={['#ffd28a', '#fff4d8', '#ff9a5a'][i % 3]} opacity={0.5 + 0.4 * Math.sin(f / 5 + i)} />)}
      {kota && <path d="M-40 1100 L1120 1100 L1120 1920 L-40 1920 Z" fill="#0a0c0e" />}
      {kota && <path d="M500 1060 L580 1060 L1000 1920 L80 1920 Z" fill={ASPAL} />}
      {!kota && <><path d="M-40 1920 L-40 700 Q300 760 460 1100 Q520 1400 420 1920 Z" fill={TEBING} />{[0, 1, 2, 3].map((i) => <Pinus key={i} x={40 + i * 100} y={820 + i * 60} s={1 - i * 0.1} f={f + i * 7} />)}<g filter="url(#em-bl)">{[0, 1, 2].map((i) => <ellipse key={i} cx={md(f * (0.5 + i * 0.3) + i * 300, 1500) - 200} cy={1300 + i * 200} rx="600" ry="150" fill={KABUT} opacity="0.35" />)}</g><circle cx="820" cy="300" r="70" fill="#d8e0e8" opacity="0.7" /></>}
      <Kabut y={1150} f={f} o={0.4} />
    </>);
  }

  if (m === 'minimarket' || m === 'bagasi_atas') {
    const atas = m === 'bagasi_atas';
    return svg(<>
      <rect width="1080" height="1920" fill="#0e1014" />
      {!atas && <><rect x="0" y="500" width="1080" height="900" fill="#e8f0f4" /><rect x="0" y="420" width="1080" height="120" fill="#c8282a" /><text x="540" y="505" textAnchor="middle" fontFamily="Arial Black, Arial" fontWeight="900" fontSize="80" fill="#fff">MINIMARKET 24</text>{Array.from({length: 4}, (_, i) => <rect key={i} x={60 + i * 250} y="620" width="200" height="560" fill="#cfe4ee" stroke="#8a9aa4" strokeWidth="6" />)}{Array.from({length: 4}, (_, i) => Array.from({length: 4}, (_, j) => <rect key={i + '-' + j} x={80 + i * 250} y={660 + j * 120} width="160" height="70" fill={['#e85a3a', '#3a8ae8', '#e8c83a', '#5ac87a'][(i + j) % 4]} opacity="0.7" />))}<rect x="0" y="1400" width="1080" height="520" fill="#3a3c40" />{Array.from({length: 3}, (_, i) => <path key={'l' + i} d={`M${200 + i * 340} 1400 L${120 + i * 380} 1920`} stroke="#e8e4d0" strokeWidth="10" opacity="0.5" />)}<circle cx="540" cy="900" r="900" fill="#fff8e8" opacity={0.08 + 0.02 * Math.sin(f / 9)} /></>}
      {atas && <><rect width="1080" height="1920" fill="#3a3c40" />{Array.from({length: 4}, (_, i) => <path key={i} d={`M${120 + i * 280} 0 V1920`} stroke="#e8e4d0" strokeWidth="10" opacity="0.45" />)}<ellipse cx="540" cy="700" rx="700" ry="700" fill="#ffd28a" opacity={0.18 + 0.03 * Math.sin(f / 6)} /><g transform="translate(540 1200)"><rect x="-300" y="-700" width="600" height="900" rx="80" fill="#cfcfc6" stroke={INK} strokeWidth="10" /><rect x="-240" y="-640" width="480" height="300" rx="40" fill="#1a2232" /><rect x="-240" y="-640" width="480" height="300" rx="40" fill="#c8d4dc" opacity="0.35" /><rect x="-250" y="60" width="500" height="160" rx="30" fill="#bcbcb4" stroke={INK} strokeWidth="6" />{[-1, 1].map((sd) => <rect key={sd} x={sd * 260 - 30} y="80" width="60" height="100" rx="12" fill="#5a1410" />)}<path d="M-120 -500 q20 -30 40 0 q0 40 -20 60 q-20 -20 -20 -60 Z" fill="#e8eef4" opacity="0.5" /></g></>}
    </>);
  }

  if (m === 'telapak') {
    const muncul = ease((T - 0.1) / 0.4);
    return svg(<>
      <rect width="1080" height="1920" fill="#14161a" />
      <rect x="40" y="300" width="1000" height="1300" rx="60" fill="#1a2232" stroke="#9a9a92" strokeWidth="24" />
      <rect x="64" y="324" width="952" height="1252" rx="40" fill="#c8d4dc" opacity="0.5" />
      {Array.from({length: 80}, (_, i) => <circle key={i} cx={80 + (i * 97) % 920} cy={340 + (i * 61) % 1220} r={3 + (i % 3) * 2} fill="#e8eef4" opacity="0.55" />)}
      <g opacity={muncul} transform={`translate(560 960) rotate(-8) scale(${0.9 + muncul * 0.1})`}>
        <ellipse cx="0" cy="40" rx="90" ry="110" fill="#1a2232" opacity="0.85" />
        {[[-80, -90, 22, 70], [-30, -140, 20, 90], [20, -150, 20, 96], [70, -120, 18, 80], [110, -20, 18, 60]].map(([x, y, w, h], i) => <rect key={i} x={x - w / 2} y={y - h / 2} width={w} height={h} rx={w / 2} fill="#1a2232" opacity="0.85" transform={`rotate(${-20 + i * 12} ${x} ${y})`} />)}
        {Array.from({length: 4}, (_, i) => { const p = md(f / 40 + i / 4, 1); return <path key={i} d={`M${-60 + i * 40} ${140} v${p * 200}`} stroke="#1a2232" strokeWidth="6" opacity={0.6 * muncul} />; })}
      </g>
      <ellipse cx="540" cy="700" rx="600" ry="400" fill="#ffd28a" opacity="0.08" />
    </>);
  }

  if (m === 'rem_padam') {
    const on = 1 - ease((T - 0.4) / 0.4); const fl = T > 0.3 && T < 0.8 && Math.floor(f / 3) % 4 === 0 ? 0.3 : 1;
    return svg(<>
      <rect width="1080" height="1920" fill="#08080a" />
      <path d="M-40 400 Q540 300 1120 400 L1120 1600 Q540 1700 -40 1600 Z" fill="#2a2c30" stroke={INK} strokeWidth="10" />
      <path d="M200 700 L880 700 L940 1100 L140 1100 Z" fill="#3a0a08" stroke={INK} strokeWidth="10" />
      <g opacity={on * fl}><path d="M200 700 L880 700 L940 1100 L140 1100 Z" fill={REM} /><ellipse cx="540" cy="900" rx="700" ry="500" fill="url(#em-rem)" /></g>
      {Array.from({length: 8}, (_, i) => <path key={i} d={`M${200 + i * 90} 710 V1090`} stroke="#1a0404" strokeWidth="6" opacity="0.5" />)}
      <Kabut y={1500} f={f} o={0.3} />
    </>);
  }

  return svg(<rect width="1080" height="1920" fill="#f0a" />);
};
export default Emen;
