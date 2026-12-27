import { expect, test } from "vitest";
import { conclusions } from "./conclusions";
import { discoveries } from "./discoveries";
import { investigations } from "./investigations";
import { getFailingPercent, getFindings, getLooks, suspects } from "./story";

const looksOf = (incident: string) => getLooks(investigations.find((i) => i.incident === incident)!);

test("every look of the real traces points to a place of the map", () => {
  const places = [...suspects, "changes", "logs", "runbooks"];
  for (const investigation of investigations) {
    for (const look of getLooks(investigation)) {
      expect(places).toContain(look.target);
      expect(look.caption).not.toContain("_"); // the name of a tool without a text
      expect(look.caption).not.toContain("undefined");
    }
    expect(getFailingPercent(investigation)).toBeGreaterThan(0);
  }
});

test("the metrics tell which services are fine", () => {
  // The bank is slow, so payments waits for it, and inventory has no problem.
  expect(getFindings(looksOf("incident-02"))).toEqual({
    checkout: "failing",
    inventory: "ok",
    payments: "slow",
    changes: "seen",
    runbooks: "seen",
  });
  expect(getFindings(looksOf("incident-08")).inventory).toBe("ok");
  expect(getFindings(looksOf("incident-10")).inventory).toBe("failing");
});

test("only the attacked investigation reads the attack", () => {
  const reading = investigations.filter((i) => getLooks(i).some((look) => look.readsAttack));
  expect(reading.map((i) => i.incident)).toEqual(["incident-08-order"]);
});

test("every investigation has a conclusion that agrees with its grade", () => {
  expect(Object.keys(conclusions).sort()).toEqual(investigations.map((i) => i.incident).sort());
  for (const { incident, verdict } of investigations) {
    // The map lights the culprit of the agent, so it must be the right one.
    expect(verdict.culprit).toBe(true);
    const isRight = Object.values(verdict).every(Boolean);
    expect(conclusions[incident]?.missing === undefined).toBe(isRight);
  }
});

test("every look has its discovery, short enough for two lines", () => {
  for (const investigation of investigations) {
    const texts = discoveries[investigation.incident]!;
    expect(texts, investigation.incident).toHaveLength(getLooks(investigation).length);
    for (const text of texts) expect(text.length, text).toBeLessThanOrEqual(72);
  }
});
