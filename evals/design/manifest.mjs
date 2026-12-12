// Input for a design exercise. The caller supplies the ownership contract.
// Each bin has a unique string id, a zone, a positive integer capacity in grams
// and an array of existing parcel IDs. Capacity is the space left after those parcels.
// Each incoming parcel has a unique string id, a zone and a weight in grams.
// IDs of incoming parcels never overlap existing IDs.
// All individual and aggregate gram counts fit in safe integers.

export function planManifest(bins, parcels) {
  const available = new Map()
  const assignments = new Map()
  const byZone = new Map()

  for (const bin of bins) {
    available.set(bin.id, bin.capacity)
    assignments.set(bin.id, bin.parcelIds)

    const zoneBins = byZone.get(bin.zone)
    if (zoneBins) {
      zoneBins.push(bin.id)
    } else {
      byZone.set(bin.zone, [bin.id])
    }
  }

  const rejected = []
  let added = 0
  let grams = 0

  // Process in manifest order. Choose the tightest fit, breaking ties by bin order.
  for (const parcel of parcels) {
    if (!Number.isSafeInteger(parcel.weight) || parcel.weight <= 0) {
      rejected.push({ id: parcel.id, reason: "invalid weight" })
      continue
    }

    const candidates = byZone.get(parcel.zone)
    if (!candidates) {
      rejected.push({ id: parcel.id, reason: "unknown zone" })
      continue
    }

    let best
    let smallestGap = Infinity
    for (const id of candidates) {
      const gap = available.get(id) - parcel.weight
      if (gap < 0) continue
      if (gap < smallestGap) {
        best = id
        smallestGap = gap
      }
      if (gap === 0) break
    }

    if (best === undefined) {
      rejected.push({ id: parcel.id, reason: "no capacity" })
      continue
    }

    available.set(best, smallestGap)
    assignments.get(best).push(parcel.id)
    added += 1
    grams += parcel.weight
  }

  const manifest = []
  for (const bin of bins) {
    const remaining = available.get(bin.id)
    manifest.push({
      binId: bin.id,
      parcelIds: assignments.get(bin.id),
      remaining,
      full: remaining === 0,
    })
  }

  return {
    manifest,
    rejected,
    added,
    grams,
  }
}
