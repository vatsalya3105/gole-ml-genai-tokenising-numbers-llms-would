/**
 * Generates shared test vectors from the official @gole-number-system/gole-core
 * package so the Python adapter can be cross-checked against real outputs.
 *
 * Usage:
 *   npm install @gole-number-system/gole-core
 *   node generate_vectors.js
 */

const fs = require("fs");
const gole = require("@gole-number-system/gole-core");

const testNumbers = [7, 42, 1234, 123456, 98765432, 123456789012];

const vectors = testNumbers.map((num) => ({
  number: num,
  golePairs: gole.golePairs(num),
  goleCount: gole.goleCount(num),
  toGole: gole.toGole(num),
  toGolePUA: gole.toGolePUA(num),
}));

fs.writeFileSync("test_vectors.json", JSON.stringify(vectors, null, 2));
console.log(`Wrote ${vectors.length} vectors to test_vectors.json`);
