const cases = []
for (let mask = 1; mask < 512; mask++) {
  const w = Array.from({length: 9}, (_, i) => i).filter(i => (mask >> i) & 1)
  if ([1,2,3,4].some(d => {
    const n = w.filter(k => w.includes(k+d)).length
    return n > 0 && n < 6-d
  })) continue
  let v = [0,1,2,3,4]
  for (const k of w) for (let i = 0; i <= 4; i++) {
    const j = k-i
    if (j < 0 || j > 4) continue
    const a = v[i], b = v[j]
    v = v.map(t => t === b ? a : t)
  }
  if (new Set(v).size === 1) continue
  if (!v.every((_, i) => w.some(k => k >= i && k <= i+4))) continue
  cases.push(w.join(''))
}
console.log(cases)
