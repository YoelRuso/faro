import { type RefObject, useEffect, useLayoutEffect, useRef, useState } from "react";
import { Faro, type Gaze } from "./Faro";
import { useMediaQuery } from "./hooks/useMediaQuery";
import { getDistances, getRoute, getStops, type Layout, type Place, type Stop } from "./layouts";
import { between, getMoment, SCENES } from "./problem";

const MS_PER_UNIT = 1.7;
const MIN_WALK_MS = 450;
const MAX_WALK_MS = 1500;

/** Where Faro is drawn before the visitor reaches the map. */
export type Spots = { cover: RefObject<HTMLElement | null>; stage: RefObject<HTMLElement | null> };

type Props = {
  layout: Layout;
  place: Place;
  spots: Spots;
  isHappy: boolean;
  onArrive: () => void;
};

/** Faro on the map. It walks to each new place and says when it arrives. */
export function Walker({ layout, place, spots, isHappy, onArrive }: Props) {
  const outer = useRef<HTMLDivElement>(null);
  const inner = useRef<HTMLDivElement>(null);
  const previous = useRef(place);
  const [isWalking, setIsWalking] = useState(false);
  const [gazeX, setGazeX] = useState<Gaze["x"]>(0);
  const isStill = useMediaQuery("(prefers-reduced-motion: reduce)");
  const { isScrolling, isOnCover } = useWayToMap(spots, outer, inner, isStill);
  const pointerX = usePointerSide(inner, isOnCover);

  // The latest function, without starting the walk again when it changes.
  const arrive = useRef(onArrive);
  useEffect(() => {
    arrive.current = onArrive;
  });

  useEffect(() => {
    const stops = getStops(layout, getRoute(layout, previous.current, place));
    const distances = getDistances(stops);
    const total = distances.at(-1)!;
    setGazeX(Math.sign(stops.at(-1)!.x - stops[0]!.x) as Gaze["x"]);
    previous.current = place;
    if (total === 0 || isStill) {
      arrive.current();
      return;
    }
    setIsWalking(true);
    const walk = outer.current!.animate(
      stops.map((stop, index) => ({ transform: toTransform(layout, stop), offset: distances[index]! / total })),
      { duration: Math.min(Math.max(total * MS_PER_UNIT, MIN_WALK_MS), MAX_WALK_MS) },
    );
    walk.onfinish = () => {
      setIsWalking(false);
      arrive.current();
    };
    return () => {
      walk.cancel();
      setIsWalking(false);
    };
  }, [layout, place, isStill]);

  const mood = isWalking || isScrolling ? "walking" : isHappy ? "happy" : "looking";
  let gaze: Gaze = { x: 0, y: 1 }; // to the place under its feet
  if (isWalking) gaze = { x: gazeX, y: 0 };
  else if (isOnCover) gaze = { x: pointerX, y: 0 };
  else if (isScrolling || isHappy) gaze = { x: 0, y: 0 };
  return (
    <div
      ref={outer}
      className="pointer-events-none absolute top-0 left-0 z-20 w-12 md:w-16"
      style={{ transform: toTransform(layout, { ...layout.places[place], onTop: true }) }}
    >
      <div ref={inner} className="origin-bottom">
        <Faro mood={mood} gaze={gaze} />
      </div>
    </div>
  );
}

/** The feet of Faro on a stop. 100cqw is the width of the map, and 1.75rem half a button. */
function toTransform({ width }: Layout, { x, y, onTop }: Stop): string {
  const cqw = (value: number) => `${(value / width) * 100}cqw`;
  return `translate(calc(${cqw(x)} - 50%), calc(${cqw(y)} - 100% - ${onTop ? 1.75 : 0}rem))`;
}

/** On the cover, Faro looks to the side where the pointer is. It starts looking at the title. */
function usePointerSide(faro: RefObject<HTMLElement | null>, isActive: boolean): Gaze["x"] {
  const [side, setSide] = useState<Gaze["x"]>(-1);
  useEffect(() => {
    if (!isActive) return;
    function onMove(event: PointerEvent) {
      const { left, width } = faro.current!.getBoundingClientRect();
      const distance = event.clientX - (left + width / 2);
      setSide(Math.abs(distance) < width / 2 ? 0 : (Math.sign(distance) as Gaze["x"]));
    }
    window.addEventListener("pointermove", onMove);
    return () => window.removeEventListener("pointermove", onMove);
  }, [faro, isActive]);
  return side;
}

/** Before the map, Faro is on the cover, and then it comes into the last scene and goes down. */
function useWayToMap(
  { cover, stage }: Spots,
  outer: RefObject<HTMLElement | null>,
  inner: RefObject<HTMLElement | null>,
  isStill: boolean,
): { isScrolling: boolean; isOnCover: boolean } {
  const [isScrolling, setIsScrolling] = useState(false);
  const [isOnCover, setIsOnCover] = useState(true);

  useLayoutEffect(() => {
    let timer = 0;

    /** Draws Faro where the scroll says. Returns whether the scroll moves it. */
    function place(): boolean {
      const section = stage.current!.closest("section")!.getBoundingClientRect();
      const screen = window.innerHeight;
      const { scene, progress } = getMoment(-section.top, section.height, screen);
      const isLastScene = scene === SCENES - 1;
      const from = (isLastScene ? stage : cover).current!.getBoundingClientRect();
      const to = outer.current!.getBoundingClientRect();

      // The way down starts when the last scene leaves, and ends before the map
      // fills the screen, because the investigation starts a bit before too.
      const down = between(screen - section.bottom, 0, screen * 0.75);
      // Without motion, Faro is in one of the places and never in between.
      const left = isStill ? Math.round(1 - down) : 1 - down;
      const entrance = isLastScene && !isStill ? 1 - between(progress, 0, 0.4) : 0;
      const x = (from.left + from.width / 2 - (to.left + to.width / 2)) * left - entrance * window.innerWidth * 0.7;
      const y = (from.bottom - to.bottom) * left;
      const scale = 1 + (from.width / to.width - 1) * left;
      inner.current!.style.transform = `translate(${x}px, ${y}px) scale(${scale})`;
      setIsOnCover(!isLastScene);
      return !isStill && isLastScene && down < 1 && (entrance > 0 || down > 0);
    }

    function onScroll() {
      const isMoving = place();
      clearTimeout(timer);
      setIsScrolling(isMoving);
      timer = window.setTimeout(() => setIsScrolling(false), 150);
    }
    place();
    window.addEventListener("scroll", onScroll, { passive: true });
    // Fonts can also move the places, not only the window.
    const observer = new ResizeObserver(() => place());
    observer.observe(document.body);
    return () => {
      clearTimeout(timer);
      window.removeEventListener("scroll", onScroll);
      observer.disconnect();
    };
  }, [cover, stage, outer, inner, isStill]);

  return { isScrolling, isOnCover };
}
