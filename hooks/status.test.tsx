import { describe, expect, test } from 'claude-code/testing'

import { parseStatus } from './register'

describe('parseStatus', () => {
  test('keeps valid values', async () => {
    const s = parseStatus({ stage: 3, artDirection: 'Editorial', checklistPassed: 31, checklistTotal: 42 })
    expect(s.stage).toBe(3)
    expect(s.artDirection).toBe('Editorial')
    expect(s.checklistPassed).toBe(31)
  })

  test('clamps and trims untrusted input', async () => {
    const s = parseStatus({ stage: 99, checklistPassed: -5, sector: 'x'.repeat(500), scope: 42 })
    expect(s.stage).toBe(6)
    expect(s.checklistPassed).toBe(0)
    expect(s.sector.length).toBe(32)
    expect(s.scope).toBe('')
  })
})
