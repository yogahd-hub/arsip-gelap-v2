import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#050605';
const JATI = '#1e3a1e', JATI_L = '#3e6a2e', BATANG = '#4a4036', BATANG_D = '#2a241e', REM = '#ff2a1a', ASPAL = '#1c1d1f', KABUT = '#6a8a6a', TRUK = '#2a5a8a', SEIN = '#ffa020';

// Alas Roban: jalan aspal Pantura membelah hutan jati tinggi (batang lurus abu-cokelat, daun lebar hijau gelap), malam,
// kabut hijau tipis, lampu rem merah. pose: wide | kanopi | spion_truk | pov_kabin | ban | pintu_kabin | jendela_embun | tanjakan
// | tikungan_atas | sisi_kiri | balik_jati | kaca_jendela | spion_kanan | belakang_truk | gelap | hutan_bulan | daun_jatuh
// | atas_truk | embun_kaca | mata_bak | keluar | kunci_roda | spion_kuku

const Kabut: React.FC<{y: number; f: number; o?: number}> = ({y, f, o = 0.3}) => (
  <g opacity={o} filter="url(#rb-blur)">
    <defs><filter id="rb-blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40" /></filter></defs>
    <ellipse cx={540 + Math.sin(f / 45) * 70} cy={y} rx="760" ry="110" fill={KABUT} />
    <ellipse cx={380 - Math.sin(f / 33) * 60} cy={y + 150} rx="640" ry="90" fill={KABUT} opacity="0.8" />
  </g>
);
const Jati: React.FC<{x: number; y: number; h: number; w: number; f: number}> = ({x, y, h, w, f}) => (
  <g>
    <rect x={x - w / 2} y={y - h} width={w} height={h} fill={BATANG} stroke={INK} strokeWidth="6" />
    <rect x={x - w / 2 + w * 0.6} y={y - h} width={w * 0.4} height={h} fill={BATANG_D} />
    {Array.from({length: Math.floor(h / 120)}, (_, i) => <path key={i} d={`M${x - w / 2 + 4} ${y - i * 120 - 40} q${w / 2} -10 ${w - 8} 0`} stroke={BATANG_D} strokeWidth="4" fill="none" />)}
    {[0.3, 0.55].map((k, i) => <g key={i} transform={`rotate(${Math.sin(f / 30 + x) * 3} ${x} ${y - h * k})`}><ellipse cx={x + (i ? -1 : 1) * w * 2} cy={y - h * k} rx={w * 1.6} ry={w * 0.9} fill={JATI} stroke={INK} strokeWidth="4" /></g>)}
  </g>
);
const Langit = ({f, moon}: {f: number; moon?: boolean}) => (
  <g>
    <defs><linearGradient id="rb-l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#020403" /><stop offset="1" stopColor="#0e1a10" /></linearGradient></defs>
    <rect width="1080" height="1920" fill="url(#rb-l)" />
    {moon && <><circle cx="760" cy="320" r="70" fill="#e0e4d0" opacity="0.85" /><circle cx="760" cy="320" r="180" fill="#c8d0b8" opacity="0.1" /></>}
  </g>
);
// jalan hutan perspektif (titik hilang 540,900) dengan barisan jati kiri-kanan
const JalanHutan: React.FC<{f: number; rem?: number; fog?: number}> = ({f, rem = 0, fog = 0.35}) => (
  <g>
    <Langit f={f} />
    <path d="M0 0 H1080 V900 H0 Z" fill="#061008" />
    {[0.1, 0.25, 0.4, 0.55, 0.7, 0.85].map((k, i) => {
      const s = 1 - k;
      return <g key={i}>
        <Jati x={460 - 480 * s * 1.1} y={900 + 900 * s} h={1100 * s + 200} w={30 + 80 * s} f={f} />
        <Jati x={620 + 480 * s * 1.1} y={900 + 900 * s} h={1100 * s + 200} w={30 + 80 * s} f={f + 20} />
      </g>;
    })}
    <path d="M0 1920 L470 900 H610 L1080 1920 Z" fill={ASPAL} stroke={INK} strokeWidth="8" />
    <path d="M540 1920 L540 900" stroke="#d8d4c0" strokeWidth="10" strokeDasharray="70 70" opacity="0.4" />
    <path d="M60 1920 L480 900 M1020 1920 L600 900" stroke="#d8d4c0" strokeWidth="7" opacity="0.3" />
    {rem > 0 && <g opacity={rem}>
      <circle cx="520" cy="930" r="7" fill={REM} /><circle cx="560" cy="930" r="7" fill={REM} />
      <circle cx="540" cy="930" r="60" fill={REM} opacity="0.2" />
    </g>}
    <Kabut y={960} f={f} o={fog} />
  </g>
);
// cermin spion (persegi panjang membulat) dengan isi
const Spion: React.FC<{children?: React.ReactNode; shake?: number}> = ({children, shake = 0}) => (
  <g transform={`translate(${shake} ${shake * 0.6})`}>
    <path d="M540 1920 L600 1400" stroke="#1a1a1c" strokeWidth="50" />
    <rect x="200" y="520" width="680" height="900" rx="70" fill="#3a3c42" stroke="#8a8e96" strokeWidth="16" />
    <clipPath id="rb-sp"><rect x="230" y="550" width="620" height="840" rx="50" /></clipPath>
    <rect x="230" y="550" width="620" height="840" rx="50" fill="#060807" />
    <g clipPath="url(#rb-sp)">{children}</g>
    <path d="M260 600 Q400 560 520 580" stroke="#fff" strokeWidth="14" opacity="0.12" fill="none" />
  </g>
);
const Truk = ({x, y, s = 1}: {x: number; y: number; s?: number}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x="-150" y="-260" width="300" height="200" fill="#3a3020" stroke={INK} strokeWidth="8" />
    {[0, 1, 2, 3].map((i) => <line key={i} x1={-150 + i * 75} y1="-260" x2={-150 + i * 75} y2="-60" stroke="#2a2016" strokeWidth="6" />)}
    <rect x="-160" y="-60" width="320" height="40" fill="#1a1a1a" stroke={INK} strokeWidth="6" />
    <rect x="-150" y="-52" width="40" height="22" fill={REM} /><rect x="110" y="-52" width="40" height="22" fill={REM} />
    <rect x="-130" y="-20" width="70" height="40" rx="8" fill="#0e0e0e" /><rect x="60" y="-20" width="70" height="40" rx="8" fill="#0e0e0e" />
  </g>
);

const Roban: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const m = pose ?? 'wide';
  const T = f / Math.max(1, D);
  const svg = (c: React.ReactNode) => <svg width={1080} height={1920} viewBox="0 0 1080 1920">{c}</svg>;
  const sein = Math.floor(f / 12) % 2 === 0;

  if (m === 'wide' || m === 'keluar') return svg(<>
    <JalanHutan f={f} rem={m === 'keluar' ? 1 : 0.9} fog={0.35} />
    {m === 'keluar' && <rect x="500" y="850" width="80" height="60" fill="#c8d0a0" opacity="0.15" />}
  </>);

  if (m === 'pov_kabin' || m === 'embun_kaca') return svg(<>
    <JalanHutan f={f} fog={0.45} />
    <path d="M540 1920 L380 1300 H700 Z" fill="#fff6c8" opacity="0.1" />
    {m === 'embun_kaca' && <rect x="60" y="180" width="960" height="1160" fill="#c8d4c8" opacity={Math.min(0.75, 0.25 + T * 0.6)} />}
    {m === 'embun_kaca' && Array.from({length: 30}, (_, i) => <circle key={i} cx={80 + ((i * 197) % 920)} cy={200 + ((i * 271) % 1120)} r={4 + (i % 3) * 3} fill="#e8f0e8" opacity="0.6" />)}
    {/* bingkai kabin truk */}
    <path d="M0 0 H1080 V180 H0 Z M0 1340 H1080 V1920 H0 Z" fill="#141414" />
    <path d="M0 0 L80 0 L60 1340 L0 1340 Z M1080 0 L1000 0 L1020 1340 L1080 1340 Z" fill="#141414" stroke={INK} strokeWidth="8" />
    <rect x="0" y="1340" width="1080" height="80" fill="#2a2a2c" stroke={INK} strokeWidth="8" />
    <rect x="380" y="1440" width="320" height="110" rx="14" fill="#1a0a0a" stroke={INK} strokeWidth="6" />
    <circle cx="470" cy="1495" r="16" fill={REM} opacity="0.7" /><circle cx="610" cy="1495" r="16" fill={SEIN} opacity="0.5" />
    <path d="M200 1920 Q200 1600 400 1580 Q540 1570 680 1580 Q880 1600 880 1920" stroke="#1e1e20" strokeWidth="60" fill="none" />
  </>);

  if (m === 'kanopi' || m === 'hutan_bulan') {
    const bulan = m === 'hutan_bulan';
    return svg(<>
      <Langit f={f} moon={bulan} />
      {bulan ? <>
        {Array.from({length: 16}, (_, i) => <Jati key={i} x={30 + i * 70} y={1500 + (i % 3) * 40} h={800 + (i % 4) * 120} w={30 + (i % 3) * 8} f={f + i} />)}
        <rect y="1480" width="1080" height="440" fill="#06100a" />
        <Kabut y={1300} f={f} o={0.5} />
      </> : <>
        {Array.from({length: 9}, (_, i) => { const a = (i / 9) * Math.PI * 2; return <path key={i} d={`M540 960 L${540 + Math.cos(a) * 1300} ${960 + Math.sin(a) * 1300}`} stroke={BATANG} strokeWidth={60} />; })}
        {Array.from({length: 26}, (_, i) => { const a = i * 0.9, r = 200 + (i * 37) % 700; return <ellipse key={'d' + i} cx={540 + Math.cos(a) * r} cy={960 + Math.sin(a) * r} rx={150 + (i % 3) * 40} ry={90} transform={`rotate(${i * 30} ${540 + Math.cos(a) * r} ${960 + Math.sin(a) * r})`} fill={i % 2 ? JATI : '#2a4a22'} stroke={INK} strokeWidth="5" />; })}
        <circle cx="540" cy="960" r="40" fill="#0a140c" />
      </>}
      <rect width="1080" height="1920" fill="#000" opacity="0.2" />
    </>);
  }

  if (m === 'spion_truk' || m === 'spion_kanan' || m === 'spion_kuku') {
    const fade = m === 'spion_truk' ? Math.max(0.2, 1 - T * 0.8) : m === 'spion_kuku' ? (T < 0.3 ? 1 : 0) : 0;
    return svg(<>
      <Langit f={f} />
      <rect width="1080" height="1920" fill="#060a07" />
      <Spion shake={m === 'spion_kuku' ? 0 : Math.sin(f * 1.5) * 3}>
        <rect x="230" y="550" width="620" height="840" fill="#2a3a2c" />
        <path d="M300 1390 L520 900 H600 L800 1390 Z" fill={ASPAL} />
        {[0, 1, 2].map((i) => <rect key={i} x={260 + i * 30} y={600 + i * 40} width="40" height="700" fill={BATANG} />)}
        {[0, 1, 2].map((i) => <rect key={'r' + i} x={760 - i * 30} y={600 + i * 40} width="40" height="700" fill={BATANG} />)}
        {fade > 0 && <g opacity={fade}><circle cx="530" cy="920" r="10" fill={REM} /><circle cx="570" cy="920" r="10" fill={REM} /><circle cx="550" cy="920" r="80" fill={REM} opacity="0.25" /></g>}
        {m === 'spion_kuku' && T > 0.3 && <g opacity={Math.min(1, (T - 0.3) * 4)}>
          {[0, 1, 2, 3].map((i) => <path key={i} d={`M${420 + i * 70} 560 Q${410 + i * 70} 760 ${440 + i * 70} 980`} stroke="#000" strokeWidth="26" strokeLinecap="round" opacity="0.85" />)}
          {[0, 1, 2, 3].map((i) => <path key={'n' + i} d={`M${440 + i * 70} 980 L${450 + i * 70} 1080`} stroke="#000" strokeWidth="14" strokeLinecap="round" />)}
        </g>}
        <Kabut y={950} f={f} o={0.3} />
      </Spion>
    </>);
  }

  if (m === 'ban' || m === 'daun_jatuh' || m === 'kunci_roda') {
    const wheel = m !== 'kunci_roda';
    return svg(<>
      <rect width="1080" height="1920" fill="#060806" />
      <rect y="1100" width="1080" height="820" fill={ASPAL} />
      {Array.from({length: 20}, (_, i) => <ellipse key={i} cx={(i * 197) % 1080} cy={1200 + ((i * 113) % 700)} rx="40" ry="16" fill="#8a6a2a" opacity="0.8" transform={`rotate(${i * 37} ${(i * 197) % 1080} ${1200 + ((i * 113) % 700)})`} />)}
      {Array.from({length: 6}, (_, i) => <ellipse key={'w' + i} cx={(i * 211) % 1080} cy={1300 + ((i * 177) % 500)} rx="120" ry="20" fill="#3a4a40" opacity="0.4" />)}
      {wheel && <g>
        <rect x="0" y="300" width="1080" height="420" fill="#2a2618" stroke={INK} strokeWidth="10" />
        <rect x="0" y="700" width="1080" height="60" fill="#1a1a1a" />
        <path d="M200 1300 Q200 820 540 780 Q880 820 880 1300 Z" fill="#141414" stroke={INK} strokeWidth="12" />
        <ellipse cx="540" cy="1230" rx="300" ry="90" fill="#181818" stroke={INK} strokeWidth="10" />
        <circle cx="540" cy="1030" r="160" fill="#3a3a3e" stroke={INK} strokeWidth="10" />
        {Array.from({length: 8}, (_, i) => <circle key={i} cx={540 + Math.cos(i * 0.785) * 100} cy={1030 + Math.sin(i * 0.785) * 100} r="16" fill="#5a5a5e" />)}
      </g>}
      {m === 'daun_jatuh' && Array.from({length: 7}, (_, i) => { const y = ((f * (3 + i % 3) + i * 260) % 1500) + 100; return <ellipse key={i} cx={200 + i * 120 + Math.sin(f / 15 + i) * 40} cy={y} rx="44" ry="20" fill="#8a6a2a" stroke={INK} strokeWidth="3" transform={`rotate(${f * 3 + i * 40} ${200 + i * 120} ${y})`} />; })}
      {m === 'kunci_roda' && <>
        <rect x="0" y="0" width="1080" height="1100" fill="#061008" />
        {Array.from({length: 8}, (_, i) => <Jati key={i} x={60 + i * 140} y={1120} h={1100} w={50} f={f + i} />)}
        <g transform="translate(540 1400) rotate(-20)">
          <rect x="-280" y="-16" width="560" height="32" rx="12" fill="#6a6e72" stroke={INK} strokeWidth="7" />
          <rect x="-14" y="-200" width="28" height="400" rx="12" fill="#6a6e72" stroke={INK} strokeWidth="7" />
          <circle cx="-280" cy="0" r="30" fill="#4a4e52" stroke={INK} strokeWidth="6" />
        </g>
        <Kabut y={1000} f={f} o={0.4} />
      </>}
      <rect width="1080" height="1920" fill="#000" opacity="0.2" />
    </>);
  }

  if (m === 'pintu_kabin') return svg(<>
    <rect width="1080" height="1920" fill="#0a0606" />
    {/* pintu dari dalam kabin, cahaya merah dasbor */}
    <rect x="120" y="300" width="840" height="1300" rx="30" fill="#2a2426" stroke={INK} strokeWidth="12" />
    <rect x="180" y="360" width="720" height="460" rx="20" fill="#060a07" stroke={INK} strokeWidth="10" />
    {[0, 1, 2].map((i) => <rect key={i} x={230 + i * 220} y="380" width="40" height="440" fill={BATANG_D} opacity="0.8" />)}
    <rect x="180" y="880" width="720" height="40" fill="#1a1618" />
    <rect x="520" y="980" width="200" height="60" rx="20" fill="#4a4448" stroke={INK} strokeWidth="8" />
    <rect x="200" y="1200" width="680" height="300" rx="20" fill="#1e1a1c" stroke={INK} strokeWidth="6" />
    <ellipse cx="200" cy="1400" rx="600" ry="700" fill={REM} opacity="0.14" />
  </>);

  if (m === 'jendela_embun' || m === 'kaca_jendela') return svg(<>
    <rect width="1080" height="1920" fill="#040604" />
    {Array.from({length: 9}, (_, i) => <rect key={i} x={i * 130 - 20} y="0" width={70 + (i % 3) * 20} height="1920" fill={i % 2 ? BATANG : BATANG_D} stroke={INK} strokeWidth="6" />)}
    <Kabut y={1000} f={f} o={0.4} />
    <rect width="1080" height="1920" fill="#c8d4c8" opacity={m === 'jendela_embun' ? 0.35 : 0.12} />
    {Array.from({length: 40}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={(i * 311) % 1920} r={5 + (i % 4) * 3} fill="#e8f0e8" opacity="0.45" />)}
    {m === 'jendela_embun' && [200, 500, 800].map((x, i) => <path key={x} d={`M${x} ${300 + i * 100} q6 ${200 + ((f * 2) % 200)} 0 ${400}`} stroke="#e8f0e8" strokeWidth="6" opacity="0.5" />)}
    {/* bingkai jendela kabin */}
    <path d="M0 0 H1080 V160 H0 Z M0 1700 H1080 V1920 H0 Z" fill="#141416" />
    <rect x="0" y="150" width="1080" height="20" fill="#2a2a2c" />
  </>);

  if (m === 'tanjakan' || m === 'tikungan_atas' || m === 'atas_truk') {
    const atas = m !== 'tanjakan';
    return svg(<>
      {atas ? <>
        <rect width="1080" height="1920" fill="#08140a" />
        {Array.from({length: 40}, (_, i) => <circle key={i} cx={(i * 173) % 1080} cy={(i * 271) % 1920} r={70 + (i % 4) * 25} fill={i % 2 ? JATI : '#142a14'} stroke={INK} strokeWidth="4" />)}
        {m === 'tikungan_atas' ? <>
          <path d="M800 1960 Q760 1300 420 1100 Q140 940 380 520 Q560 240 480 -40" stroke={ASPAL} strokeWidth="200" fill="none" />
          <path d="M800 1960 Q760 1300 420 1100 Q140 940 380 520 Q560 240 480 -40" stroke="#d8d4c0" strokeWidth="6" strokeDasharray="40 40" fill="none" opacity="0.35" />
        </> : <>
          <rect x="440" y="-20" width="200" height="1960" fill={ASPAL} />
          <line x1="540" y1="0" x2="540" y2="1920" stroke="#d8d4c0" strokeWidth="6" strokeDasharray="40 40" opacity="0.35" />
          <g transform="translate(540 1000)">
            <rect x="-60" y="-210" width="120" height="300" rx="10" fill="#3a3020" stroke={INK} strokeWidth="6" />
            <rect x="-56" y="90" width="112" height="90" rx="12" fill={TRUK} stroke={INK} strokeWidth="6" />
            <rect x="-60" y="-220" width="30" height="14" fill={REM} /><rect x="30" y="-220" width="30" height="14" fill={REM} />
            <circle cx="-45" cy="-214" r="40" fill={REM} opacity="0.2" /><circle cx="45" cy="-214" r="40" fill={REM} opacity="0.2" />
          </g>
        </>}
        <Kabut y={900} f={f} o={0.3} />
      </> : <>
        <Langit f={f} />
        {Array.from({length: 18}, (_, i) => <Jati key={i} x={(i * 67) % 1080} y={700 + (i % 4) * 200} h={700 + (i % 3) * 200} w={36} f={f + i} />)}
        <rect y="900" width="1080" height="1020" fill="#081008" opacity="0.6" />
        <path d="M300 1920 Q500 1500 700 1300 Q900 1100 600 900 Q400 760 560 600" stroke={ASPAL} strokeWidth="160" fill="none" />
        <path d="M300 1920 Q500 1500 700 1300 Q900 1100 600 900 Q400 760 560 600" stroke="#d8d4c0" strokeWidth="6" strokeDasharray="40 40" fill="none" opacity="0.35" />
        <Kabut y={900} f={f} o={0.55} />
        <Kabut y={1400} f={f + 40} o={0.35} />
      </>}
      <rect width="1080" height="1920" fill="#000" opacity="0.15" />
    </>);
  }

  if (m === 'sisi_kiri' || m === 'balik_jati' || m === 'belakang_truk') return svg(<>
    <Langit f={f} />
    <rect y="0" width="1080" height="1400" fill="#050d07" />
    {Array.from({length: 10}, (_, i) => <Jati key={i} x={40 + i * 115} y={1420} h={1300} w={40 + (i % 3) * 14} f={f + i} />)}
    <rect y="1380" width="1080" height="540" fill={ASPAL} />
    <rect y="1380" width="1080" height="20" fill="#3a3428" />
    {m === 'belakang_truk' && <Truk x={540} y={1880} s={2} />}
    {m === 'sisi_kiri' && <rect width="1080" height="1920" fill={SEIN} opacity={sein ? 0.12 : 0.02} />}
    {m === 'sisi_kiri' && <path d="M1080 1920 L0 1200 V1920 Z" fill="#000" opacity="0.35" />}
    {m !== 'sisi_kiri' && <ellipse cx="540" cy="1400" rx="500" ry="140" fill={REM} opacity="0.1" />}
    <Kabut y={1250} f={f} o={0.35} />
  </>);

  if (m === 'gelap') return svg(<>
    <rect width="1080" height="1920" fill="#050605" />
    <ellipse cx="540" cy="1600" rx="700" ry="300" fill={REM} opacity="0.1" />
    <Kabut y={500} f={f} o={0.3} />
  </>);

  if (m === 'mata_bak') {
    const glow = 0.85 + 0.15 * Math.sin(f / 6);
    return svg(<>
      <rect width="1080" height="1920" fill="#060606" />
      {/* kaca belakang kabin, bak truk gelap di belakangnya */}
      <rect x="100" y="500" width="880" height="700" rx="40" fill="#0a0c0a" stroke="#1a1a1c" strokeWidth="40" />
      <rect x="140" y="540" width="800" height="620" fill="#030303" />
      {[0, 1, 2, 3].map((i) => <line key={i} x1="140" y1={640 + i * 140} x2="940" y2={640 + i * 140} stroke="#141210" strokeWidth="10" />)}
      <g opacity={glow}>
        <ellipse cx="460" cy="820" rx="70" ry="36" fill={REM} opacity="0.45" /><ellipse cx="620" cy="820" rx="70" ry="36" fill={REM} opacity="0.45" />
        <ellipse cx="460" cy="820" rx="26" ry="14" fill="#ff5a3a" /><ellipse cx="620" cy="820" rx="26" ry="14" fill="#ff5a3a" />
      </g>
      <path d="M180 580 Q400 540 560 560" stroke="#fff" strokeWidth="14" opacity="0.08" fill="none" />
      <rect x="0" y="1200" width="1080" height="720" fill="#141414" />
    </>);
  }
  return svg(<rect width="1080" height="1920" fill="#000" />);
};
export default Roban;
