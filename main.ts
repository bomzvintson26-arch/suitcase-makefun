// One line from your suitcase after the trip, under 160 characters.
import { mkdirSync, writeFileSync } from "node:fs";
const entry = "Three airports, one broken wheel, and a snow globe in my ribs \u2014 then you left me zipped in the hall. Next trip, I'm packing you.";
mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", entry + "\n");
