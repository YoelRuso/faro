import { cn } from "@/lib/utils";

export type Mood = "waiting" | "walking" | "looking" | "happy";
export type Gaze = { x: -1 | 0 | 1; y: 0 | 1 };

const LAMP = "var(--primary)";
const RED = "oklch(0.704 0.191 22.216)"; // always the same, also under the sky of the day
const WHITE = "oklch(0.95 0.008 250)";
const IRON = "oklch(0.72 0.02 250)";
const DARK = "oklch(0.2 0.03 250)";

/** The agent: a block with the colors of a lighthouse, drawn in a grid of 14 × 14. */
export function Faro({ mood, gaze, className }: { mood: Mood; gaze: Gaze; className?: string }) {
  return (
    <svg viewBox="0 0 14 14" shapeRendering="crispEdges" data-mood={mood} className={cn("faro", className)} aria-hidden="true">
      <g className="faro-legs">
        <rect x="3" y="12" width="2" height="2" fill={RED} />
        <rect x="9" y="12" width="2" height="2" fill={RED} />
      </g>
      <g className="faro-body">
        <rect x="5" y="0" width="4" height="1" fill={RED} />
        <rect className="faro-lamp" x="4" y="1" width="6" height="2" fill={LAMP} />
        <rect x="3" y="3" width="8" height="1" fill={IRON} />
        <rect x="2" y="4" width="10" height="8" fill={WHITE} />
        <rect x="2" y="9" width="10" height="2" fill={RED} />
        <g className="faro-arms" fill={RED}>
          <rect x="1" y="8" width="1" height="2" />
          <rect x="12" y="8" width="1" height="2" />
        </g>
        <g style={{ transform: `translate(${gaze.x}px, ${gaze.y}px)` }}>
          <g className="faro-eyes" fill={DARK}>
            <rect x="4" y="5" width="1" height="2" />
            <rect x="9" y="5" width="1" height="2" />
          </g>
        </g>
      </g>
    </svg>
  );
}
