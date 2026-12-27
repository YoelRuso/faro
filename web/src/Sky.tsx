import { cn } from "@/lib/utils";
import type { SkyName } from "./brief";

const skies: Record<SkyName, string> = {
  night: "bg-background",
  dusk: "bg-linear-to-b from-[oklch(0.28_0.08_300)] to-[oklch(0.39_0.1_30)]",
  day: "bg-linear-to-b from-[oklch(0.35_0.08_248)] to-[oklch(0.4_0.08_236)]",
};

/** The sky at the hour of the incident. It starts a bit before the map, over the end of the problem. */
export function Sky({ sky }: { sky: SkyName }) {
  return (
    <div
      className="pointer-events-none absolute inset-x-0 -top-40 bottom-0 -z-10 mask-[linear-gradient(transparent,black_12rem)]"
      aria-hidden="true"
    >
      {(Object.keys(skies) as SkyName[]).map((name) => (
        <div
          key={name}
          className={cn("absolute inset-0 transition-opacity duration-700", skies[name], name !== sky && "opacity-0")}
        >
          {name === "night" && <Stars />}
        </div>
      ))}
    </div>
  );
}

const STARS = 60;

/** Always the same stars, spread with steps that do not repeat. On phones the texts need all the width. */
function Stars() {
  return Array.from({ length: STARS }, (_, index) => (
    <span
      key={index}
      className={cn("absolute bg-foreground max-lg:hidden", index % 5 === 0 ? "size-[3px] opacity-35" : "size-0.5 opacity-25")}
      style={{ left: `${(index * 61.8) % 100}%`, top: `${8 + ((index * 37.7) % 90)}%` }}
    />
  ));
}

/** Each row of the drawing: where it starts and how many squares it has. */
const moon = [[3, 3], [2, 3], [1, 3], [1, 3], [1, 4], [2, 6], [3, 4]] as const;
const sun = [[2, 4], [1, 6], [0, 8], [0, 8], [0, 8], [0, 8], [1, 6], [2, 4]] as const;

/** The moon or the sun, in squares like Faro. */
export function SunOrMoon({ sky }: { sky: SkyName }) {
  const color = { night: "fill-foreground/80", dusk: "fill-[oklch(0.75_0.16_50)]", day: "fill-primary" }[sky];
  return (
    <svg viewBox="0 0 8 8" className={cn("size-10 lg:size-12", color)} shapeRendering="crispEdges">
      {(sky === "night" ? moon : sun).map(([x, width], y) => (
        <rect key={y} x={x} y={y} width={width} height="1" />
      ))}
    </svg>
  );
}
