import React from 'react';
import {Img, staticFile} from 'remotion';
import type {Asset} from '../../engine/types';
import rencana from '../rencana.json';

// Latar dari frame Blender: public/b3d/<shot>/<frame>.jpg
const N: Record<string, number> = Object.fromEntries(rencana.shots.map((s) => [s.id, s.n]));
export const B3d: Asset = ({frame, pose = ''}) => {
  const f = Math.max(0, Math.min((N[pose] ?? 1) - 1, Math.floor(frame)));
  return <Img src={staticFile(`b3d/${pose}/${String(f).padStart(4, '0')}.jpg`)} style={{position: 'absolute', width: 1080, height: 1920, filter: 'brightness(1.55)'}} />;
};
