import { Sheet, SheetContent, SheetDescription, SheetHeader, SheetTitle } from "@/components/ui/sheet";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { cn } from "@/lib/utils";
import { formatCell, isFailure, parseResult } from "./parseResult";
import type { Look } from "./story";
import type { Investigation, ToolCall } from "./trace";

type Props = {
  investigation: Investigation;
  look?: Look;
  tab?: "look" | "report";
  onClose: () => void;
};

/** The original data, for whoever wants to check the story. */
export function Details({ investigation, look, tab, onClose }: Props) {
  return (
    <Sheet open={tab !== undefined} onOpenChange={(isOpen) => !isOpen && onClose()}>
      <SheetContent className="data-[side=right]:w-full data-[side=right]:sm:max-w-2xl">
        <SheetHeader>
          <SheetTitle>Los datos originales</SheetTitle>
          <SheetDescription>Tal como quedaron guardados, en inglés</SheetDescription>
        </SheetHeader>
        <Tabs defaultValue={tab} className="min-h-0 flex-1 px-4 pb-4">
          {look && (
            <TabsList>
              <TabsTrigger value="look">Esta consulta</TabsTrigger>
              <TabsTrigger value="report">Informe</TabsTrigger>
            </TabsList>
          )}
          {look && (
            <TabsContent value="look" className="min-h-0 overflow-auto" tabIndex={0} lang="en">
              <LookDetails call={look.call} day={investigation.alert.time.slice(0, 10)} />
            </TabsContent>
          )}
          <TabsContent value="report" className="min-h-0 overflow-auto" tabIndex={0} lang="en">
            <Report report={investigation.report} />
          </TabsContent>
        </Tabs>
      </SheetContent>
    </Sheet>
  );
}

function LookDetails({ call, day }: { call: ToolCall; day: string }) {
  const result = parseResult(call.result);
  const args = Object.entries(call.arguments).map(([name, value]) => `${name}: ${value}`);
  return (
    <>
      <p className="py-3 wrap-anywhere">
        {call.name} <span className="text-muted-foreground">{args.join(", ")}</span>
      </p>
      {result.kind === "text" && <pre className="font-sans whitespace-pre-wrap text-destructive">{result.text}</pre>}
      {result.kind === "documents" &&
        result.documents.map(({ name, text }) => (
          <details key={name} className="border-t py-3">
            <summary className="cursor-pointer">{name}</summary>
            <pre className="pt-3 font-sans whitespace-pre-wrap text-muted-foreground">{text}</pre>
          </details>
        ))}
      {result.kind === "table" && (
        <table className="w-full text-xs tabular-nums">
          <thead className="text-muted-foreground">
            <tr>
              {result.columns.map((column) => (
                <th key={column} className="py-2 pr-4 text-start font-normal">
                  {column}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {result.rows.map((row, index) => (
              <tr key={index} className="border-t align-top">
                {result.columns.map((column) => (
                  <td key={column} className={cn("py-2 pr-4", isFailure(column, row[column]) && "text-destructive")}>
                    {formatCell(row[column], day)}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </>
  );
}

function Report({ report }: { report: Investigation["report"] }) {
  const parts = [
    ["Culprit", report.culprit],
    ["Cause", report.cause],
    ["Recommended action", report.recommended_action],
    ["Runbook", report.runbook],
  ];
  return (
    <dl className="max-w-[70ch] py-3">
      {parts.map(([name, text]) => (
        <div key={name} className="mb-4">
          <dt className="text-muted-foreground">{name}</dt>
          <dd>{text}</dd>
        </div>
      ))}
      <dt className="text-muted-foreground">Evidence</dt>
      <dd>
        <ol className="list-decimal pl-5">
          {report.evidence.map((item) => (
            <li key={item} className="mt-2">
              {item}
            </li>
          ))}
        </ol>
      </dd>
    </dl>
  );
}
