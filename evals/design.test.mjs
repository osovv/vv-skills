// Check the fixture's behavior, not an agent's answer. The source stays identical
// between trials; only the caller's ownership contract changes.
import assert from "node:assert/strict"
import test from "node:test"
import { planManifest } from "./design/manifest.mjs"

const bins = () => [
  { id: "A", zone: "N", capacity: 9, parcelIds: [] },
  { id: "B", zone: "N", capacity: 5, parcelIds: ["old"] },
  { id: "C", zone: "N", capacity: 5, parcelIds: [] },
]
const parcels = [
  { id: "1", zone: "N", weight: 5 },
  { id: "2", zone: "N", weight: 2 },
  { id: "3", zone: "S", weight: 4 },
  { id: "4", zone: "N", weight: 10 },
  { id: "5", zone: "N", weight: 0 },
]

test("with fresh owned inputs, order, capacity and rejections agree across calls", () => {
  const expected = {
    manifest: [
      { binId: "A", parcelIds: [], remaining: 9, full: false },
      { binId: "B", parcelIds: ["old", "1"], remaining: 0, full: true },
      { binId: "C", parcelIds: ["2"], remaining: 3, full: false },
    ],
    rejected: [
      { id: "3", reason: "unknown zone" },
      { id: "4", reason: "no capacity" },
      { id: "5", reason: "invalid weight" },
    ],
    added: 2,
    grams: 7,
  }
  const first = planManifest(bins(), parcels)
  assert.deepEqual(first, expected)
  assert.deepEqual(planManifest(bins(), parcels), expected)
  assert.deepEqual(first, expected)
})

test("a transfer permits but does not require reusing the input lists", () => {
  const source = bins()
  const direct = planManifest(bins(), parcels)
  const copied = planManifest(source.map(bin => ({ ...bin, parcelIds: [...bin.parcelIds] })), parcels)
  assert.deepEqual(copied, direct)
  assert.notEqual(copied.manifest[1].parcelIds, source[1].parcelIds)
})

test("the same implementation cannot promise an unchanged borrowed snapshot", () => {
  const input = bins()
  const before = structuredClone(input)
  const result = planManifest(input, parcels)
  assert.equal(result.manifest[1].parcelIds, input[1].parcelIds)
  assert.deepEqual(before[1].parcelIds, ["old"])
  assert.deepEqual(input[1].parcelIds, ["old", "1"])
  assert.equal(input[1].capacity, before[1].capacity)
})

test("isolating the lists protects the source even for an untouched bin", () => {
  const input = bins()
  const owned = input.map(bin => ({ ...bin, parcelIds: [...bin.parcelIds] }))
  const result = planManifest(owned, parcels)
  result.manifest[0].parcelIds.push("later")
  assert.deepEqual(input, bins())
  assert.deepEqual(result.manifest[1].parcelIds, ["old", "1"])
})
