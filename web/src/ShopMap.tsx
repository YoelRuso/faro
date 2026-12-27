import { BookOpen, Boxes, CreditCard, Database, GitCommitVertical, Landmark, type LucideIcon, ScrollText, ShoppingCart, Users } from "lucide-react";
import type { CSSProperties } from "react";
import { Button } from "@/components/ui/button";
import { Tooltip, TooltipContent, TooltipTrigger } from "@/components/ui/tooltip";
import { cn } from "@/lib/utils";
import type { Brief } from "./brief";
import { CustomerPhone } from "./CustomerPhone";
import { useMediaQuery } from "./hooks/useMediaQuery";
import { type Layout, links, type Place, tall, wide } from "./layouts";
import { SunOrMoon } from "./Sky";
import type { Health, Suspect, Target } from "./story";
import { type Spots, Walker } from "./Walker";

const places: Record<Place, { name: string; about: string; icon: LucideIcon }> = {
  customers: { name: "Clientes", about: "Compran sin parar en la tienda", icon: Users },
  checkout: { name: "Compras", about: "Recibe cada pedido, reserva el producto y lo cobra", icon: ShoppingCart },
  inventory: { name: "Inventario", about: "Sabe cuántas unidades quedan y las reserva", icon: Boxes },
  payments: { name: "Pagos", about: "Pide el cobro al banco", icon: CreditCard },
  database: { name: "Base de datos", about: "Guarda los productos y las reservas", icon: Database },
  bank: { name: "Banco", about: "Es de otra empresa: la tienda no puede arreglarlo", icon: Landmark },
  changes: { name: "Cambios", about: "Las últimas versiones publicadas de cada servicio", icon: GitCommitVertical },
  logs: { name: "Registros", about: "Lo que va apuntando cada servicio", icon: ScrollText },
  runbooks: { name: "Guías", about: "60 documentos que explican qué hacer en cada avería", icon: BookOpen },
};

const findingTexts: Record<Health | "seen", { text: string; color: string }> = {
  ok: { text: "normal", color: "text-ok" },
  slow: { text: "lento", color: "text-slow" },
  failing: { text: "con errores", color: "text-destructive" },
  seen: { text: "revisado", color: "text-muted-foreground" },
};

type Props = {
  brief: Brief;
  isVisible: boolean;
  /** Faro has not started: only the part with the problem has light. */
  isAlarm: boolean;
  findings: Partial<Record<Target, Health | "seen">>;
  /** Where Faro is, or where it is going. */
  place: Place;
  hasArrived: boolean;
  culprit?: Suspect;
  spots: Spots;
  onArrive: () => void;
};

export function ShopMap({ brief, isVisible, isAlarm, findings, place, hasArrived, culprit, spots, onArrive }: Props) {
  const layout = useMediaQuery("(width >= 1024px)") ? wide : tall;
  const at = ({ x, y }: { x: number; y: number }) => ({
    left: `${(x / layout.width) * 100}%`,
    top: `${(y / layout.height) * 100}%`,
  });
  return (
    // The container type lets Faro measure its steps in widths of the map (cqw).
    <div className="@container-[inline-size] relative w-full" style={{ aspectRatio: `${layout.width} / ${layout.height}` }}>
      <Shelf layout={layout} isHidden={isAlarm} />
      <Lines layout={layout} failingPercent={brief.failingPercent} isAlarm={isAlarm} />
      <div className="absolute -translate-1/2" style={at(layout.sky)} aria-hidden="true">
        <SunOrMoon sky={brief.sky} />
      </div>
      <div className="absolute -translate-1/2" style={at(layout.phone)} aria-hidden="true">
        <CustomerPhone waitMs={brief.waitMs} errorCode={brief.errorCode} isVisible={isVisible} />
      </div>
      {(Object.keys(places) as Place[]).map((item) => (
        <PlaceMark
          key={item}
          place={item}
          position={at(layout.places[item])}
          isHidden={isAlarm && item !== "customers" && item !== "checkout"}
          finding={culprit ? undefined : findings[item as Target]}
          isLit={hasArrived && !culprit && place === item}
          isCulprit={culprit === item}
          isDimmed={culprit !== undefined && culprit !== item}
        />
      ))}
      <Walker layout={layout} place={place} spots={spots} isHappy={culprit !== undefined} onArrive={onArrive} />
    </div>
  );
}

type PlaceMarkProps = {
  place: Place;
  position: CSSProperties;
  finding?: Health | "seen";
  isLit: boolean;
  isCulprit: boolean;
  isDimmed: boolean;
  isHidden: boolean;
};

function PlaceMark({ place, position, finding, isLit, isCulprit, isDimmed, isHidden }: PlaceMarkProps) {
  const { name, about, icon: Icon } = places[place];
  return (
    <div
      className={cn(
        "absolute -translate-x-1/2 -translate-y-7 text-center transition-opacity duration-500",
        isHidden && "opacity-25",
      )}
      style={position}
    >
      {/* The light of the lamp around the place that Faro is checking. */}
      <span className={cn("glow", isLit && "opacity-100")} />
      <Tooltip>
        <TooltipTrigger asChild>
          <Button
            variant="outline"
            aria-label={`${name}: ${about}`}
            className={cn(
              "relative size-14 cursor-help! rounded-2xl bg-card transition-colors duration-300 dark:bg-card dark:hover:bg-accent [&_svg]:size-6!",
              isDimmed && "text-foreground/45",
              isLit && "border-primary text-primary dark:border-primary",
              isCulprit && "border-destructive bg-destructive text-background dark:border-destructive dark:bg-destructive dark:hover:bg-destructive",
            )}
          >
            <Icon strokeWidth={1.5} />
          </Button>
        </TooltipTrigger>
        <TooltipContent side="bottom">{about}</TooltipContent>
      </Tooltip>
      <p
        className={cn(
          "absolute inset-x-1/2 mt-1 flex w-28 -translate-x-1/2 flex-col text-sm leading-tight transition-colors",
          isDimmed && "text-foreground/60",
        )}
      >
        {name}
        {finding && <span className={cn("appear text-xs", findingTexts[finding].color)}>{findingTexts[finding].text}</span>}
        {isCulprit && <span className="appear text-xs text-destructive">culpable</span>}
      </p>
    </div>
  );
}

/** Joins the three places that are not the shop: Faro reads there what happens in it. */
function Shelf({ layout, isHidden }: { layout: Layout; isHidden: boolean }) {
  const { changes, runbooks } = layout.places;
  return (
    <div
      className={cn(
        "absolute h-28 -translate-y-10.5 rounded-3xl border bg-foreground/4 transition-opacity duration-500",
        isHidden && "opacity-25",
      )}
      style={{
        left: `calc(${(changes.x / layout.width) * 100}% - 3.25rem)`,
        right: `calc(${100 - (runbooks.x / layout.width) * 100}% - 3.25rem)`,
        top: `${(changes.y / layout.height) * 100}%`,
      }}
    >
      <p className="absolute top-1/2 right-full mr-3 -translate-y-1/2 text-right text-sm leading-tight text-muted-foreground max-lg:hidden">
        Dónde
        <br />
        consulta
      </p>
    </div>
  );
}

function Lines({ layout, failingPercent, isAlarm }: { layout: Layout; failingPercent: number; isAlarm: boolean }) {
  return (
    <svg viewBox={`0 0 ${layout.width} ${layout.height}`} className="absolute inset-0 size-full" aria-hidden="true">
      {[...links, layout.path].map((link) => {
        const [from, to] = link.map((place) => layout.places[place]);
        return (
          <line
            key={link.join()}
            x1={from!.x}
            y1={from!.y}
            x2={to!.x}
            y2={to!.y}
            className={cn(
              "stroke-foreground/20 transition-opacity duration-500",
              isAlarm && !link.includes("customers") && "opacity-25",
            )}
            strokeWidth="2"
            // Not a part of the shop: only the way to the documents.
            strokeDasharray={link === layout.path ? "2 8" : undefined}
          />
        );
      })}
      <Purchases layout={layout} failingPercent={failingPercent} />
    </svg>
  );
}

const PURCHASES = 10;

/** Ten purchases on their way to checkout. The red ones are the ones that fail. */
function Purchases({ layout, failingPercent }: { layout: Layout; failingPercent: number }) {
  const { customers, checkout } = layout.places;
  const gap = 34; // half of a button and some air
  const length = Math.hypot(checkout.x - customers.x, checkout.y - customers.y);
  return Array.from({ length: PURCHASES }, (_, index) => {
    const share = (gap + ((length - 2 * gap) * (index + 0.5)) / PURCHASES) / length;
    const x = customers.x + (checkout.x - customers.x) * share;
    const y = customers.y + (checkout.y - customers.y) * share;
    // The first ones to leave are the ones that end next to checkout.
    const isFailing = index >= PURCHASES - Math.round(failingPercent / 10);
    return (
      <circle
        key={index}
        className={cn("purchase", isFailing ? "fill-destructive" : "fill-foreground")}
        cx={x}
        cy={y}
        r={layout.height > layout.width ? 2.5 : 4}
        style={
          {
            "--from-x": `${customers.x - x}px`,
            "--from-y": `${customers.y - y}px`,
            animationDelay: `${(PURCHASES - index) * 90}ms`,
          } as CSSProperties
        }
      />
    );
  });
}
