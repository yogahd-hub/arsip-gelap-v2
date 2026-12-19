import React from 'react';
import type {AssetProps} from '../../engine/types';

const INK = '#0e1210';
const NEON = '#6dffb0';

// Detail sepeda motor dalam terowongan: pose 'klakson' (ECU ibu jari kiri bersarung menekan tombol klakson di saklar stang)
// | 'spion_motor' (CU kaca spion motor bulat bergetar, memantulkan lampu belakang merah yang menjauh di terowongan).
const DetailMotor: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D);
  if (pose === 'spion_motor') {
    const sh = Math.sin(f * 1.6) * 4;
    const far = 1 - Math.min(1, T * 1.2);
    return (
      <svg width={1080} height={1920} viewBox="0 0 1080 1920">
        <rect width="1080" height="1920" fill="#080c0a" />
        <ellipse cx="540" cy="200" rx="700" ry="240" fill={NEON} opacity="0.1" />
        <path d="M540 1920 L560 1250" stroke="#2a2a2e" strokeWidth="44" />
        <g transform={`translate(${sh} ${sh * 0.5})`}>
          <ellipse cx="540" cy="900" rx="380" ry="300" fill="#1a1a1e" stroke={INK} strokeWidth="16" />
          <ellipse cx="540" cy="900" rx="340" ry="262" fill="#0a1410" />
          <clipPath id="dm-cermin"><ellipse cx="540" cy="900" rx="340" ry="262" /></clipPath>
          <g clipPath="url(#dm-cermin)">
            <path d="M200 1160 L500 880 H580 L880 1160 Z" fill="#161a18" />
            <path d="M240 640 L500 860 M840 640 L580 860" stroke={NEON} strokeWidth="10" opacity="0.4" />
            {/* lampu belakang merah menjauh */}
            <g transform={`translate(540 ${880 + 160 * far}) scale(${0.3 + far})`}>
              <ellipse cx="0" cy="0" rx="60" ry="40" fill="#ff2a1a" opacity="0.35" />
              <rect x="-24" y="-12" width="48" height="24" rx="8" fill="#ff3a22" />
            </g>
            <path d="M260 700 Q400 640 520 680" stroke="#ffffff" strokeWidth="14" opacity="0.12" fill="none" />
          </g>
        </g>
      </svg>
    );
  }
  const press = Math.floor(f / 10) % 2 === 0 && T < 0.8;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#070a09" />
      <ellipse cx="540" cy="1000" rx="620" ry="420" fill={NEON} opacity="0.16" />
      {/* stang + saklar */}
      <path d="M-40 1050 L1120 900" stroke="#2c2c30" strokeWidth="90" />
      <rect x="360" y="820" width="360" height="300" rx="50" fill="#1e1e22" stroke={INK} strokeWidth="12" transform="rotate(-7 540 970)" />
      <rect x="430" y="880" width="110" height="60" rx="14" fill="#3a3a40" stroke={INK} strokeWidth="6" transform="rotate(-7 540 970)" />
      <g transform="rotate(-7 540 970)">
        <rect x="560" y="990" width="120" height="80" rx="20" fill={press ? '#c8a020' : '#e8c030'} stroke={INK} strokeWidth="8" />
        <path d="M590 1030 h40 l20 -16 v32 l-20 -16" fill="#222" />
      </g>
      {/* handgrip & sarung tangan */}
      <rect x="-40" y="980" width="360" height="150" rx="60" fill="#151517" stroke={INK} strokeWidth="10" transform="rotate(-7 140 1055)" />
      <path d="M-60 1300 Q20 1080 200 1060 Q320 1060 330 1180 Q300 1300 120 1340 Z" fill="#4a5a7a" stroke={INK} strokeWidth="10" />
      {/* ibu jari menekan */}
      <g transform={`translate(${press ? 8 : 0} ${press ? 10 : 0})`}>
        <path d="M250 1120 Q380 1040 560 1020 Q640 1018 650 1060 Q640 1100 560 1110 Q420 1130 320 1200 Z" fill="#4a5a7a" stroke={INK} strokeWidth="10" />
        <ellipse cx="605" cy="1062" rx="44" ry="34" fill="#5a6c90" stroke={INK} strokeWidth="7" />
      </g>
      
    </svg>
  );
};
export default DetailMotor;
