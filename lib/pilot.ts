export const scenes = [
  'Port Cale', 'Last shift', 'Line three', 'Northspan',
  'The call', 'Playback', 'Blackout', 'The warning',
];
export const progressKey = 'openwood:dead-air:pilot:1';
export function resumeAt() {
  try {
    const seconds = Number(localStorage.getItem(progressKey));
    if (seconds >= 1 && seconds < 92) return Math.floor(seconds);
  } catch { /* Storage is optional. */ }
  return 0;
}

export const pilotBeats = [
  { at: 0, duration: 8, label: 'Cold open', action: 'Storm over Port Cale. The station’s red beacon cuts the fog.', caption: '[THUNDER ROLLS]' },
  { at: 8, duration: 11, label: 'Ordinary world', action: 'Mara seals the final archive box and kills the studio lights.', caption: 'MARA: Last box. Last night.' },
  { at: 19, duration: 13, label: 'Inciting signal', action: 'A disconnected console crackles alive. LINE 3 glows red.', caption: '[RADIO STATIC]' },
  { at: 32, duration: 15, label: 'Impossible news', action: 'The broadcast reports the Northspan bridge collapse twelve minutes early.', caption: 'BROADCAST: Multiple vehicles are in the water.' },
  { at: 47, duration: 17, label: 'Personal stakes', action: 'Mara calls Elias. Wind and highway noise answer behind him.', caption: 'MARA: Get off the bridge. Now.' },
  { at: 64, duration: 15, label: 'Recognition', action: 'The announcer gasps between words. Mara recognizes her own breathing pattern.', caption: 'MARA: That’s me.' },
  { at: 79, duration: 7, label: 'Power cut', action: 'Every light dies except the red key for LINE 3.', caption: '[POWER FAILS]' },
  { at: 86, duration: 6, label: 'Cliffhanger', action: 'The future voice leans close to the microphone.', caption: 'VOICE: Whatever happens, don’t let Elias answer.' },
] as const;
