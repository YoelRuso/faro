/** The numbers of the story before the map. They are the ones of incident-06, the first of the map. */

export const INCIDENT = "incident-06";
export const LINES = 21_266; // in recordings/incident-06/logs.jsonl.gz, 5 minutes of logs
export const READING_MINUTES = Math.round(LINES / 60); // at one line per second
export const FARO_SECONDS = 13;

/** Which scene is on the screen, and how much of it has passed, from 0 to 1. */
export type Moment = { scene: number; progress: number };

export const SCENES = 5;

/** The section is taller than the screen: while it passes, the scenes change. */
export function getMoment(scrolled: number, sectionHeight: number, screenHeight: number): Moment {
  const total = Math.min(Math.max(scrolled / (sectionHeight - screenHeight), 0), 1) * SCENES;
  const scene = Math.min(Math.floor(total), SCENES - 1);
  return { scene, progress: total - scene };
}

/** Moves a value from 0 to 1 between two moments of a scene. */
export function between(progress: number, start: number, end: number): number {
  return Math.min(Math.max((progress - start) / (end - start), 0), 1);
}

export function formatMinutes(minutes: number): string {
  return `${Math.floor(minutes / 60)} h ${String(minutes % 60).padStart(2, "0")} min`;
}
