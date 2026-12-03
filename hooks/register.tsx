import { atom, read, update } from 'claude-code'
import type { Register } from 'claude-code'

import type { DesignStatus } from '../types'

const STAGES = ['Kapsam', 'Analiz', 'Tasarım dili', 'İçerik', 'Uygulama', 'Test', 'Rapor']

const status = atom({ plugin: 'unobvious', key: 'status' } as const, null)
const isHidden = atom({ plugin: 'unobvious', key: 'isHidden' } as const, false)

// Model input may carry text read from web pages: keep it short, plain and bounded.
const text = (v: unknown, max = 32): string =>
  typeof v === 'string' ? v.replace(/\s+/g, ' ').trim().slice(0, max) : ''
const count = (v: unknown, max = 999): number =>
  typeof v === 'number' && Number.isFinite(v) ? Math.min(max, Math.max(0, Math.round(v))) : 0

export const parseStatus = (input: Record<string, unknown>): DesignStatus => ({
  stage: count(input.stage, 6),
  scope: text(input.scope),
  artDirection: text(input.artDirection),
  sector: text(input.sector),
  checklistPassed: count(input.checklistPassed),
  checklistTotal: count(input.checklistTotal),
  criticCritical: count(input.criticCritical),
  criticImportant: count(input.criticImportant),
})

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.tool.register({
      name: 'design_status',
      isDeferred: false,
      description:
        'unobvious skill kullanılırken her aşama geçişinde çağır; mesaj kutusunun üstündeki ' +
        'durum şeridini günceller. Sadece kısa değerler gönder. Görev bitince done: true gönder.',
      inputSchema: {
        type: 'object',
        properties: {
          stage: { type: 'integer', minimum: 0, maximum: 6, description: '0 Kapsam … 6 Rapor' },
          scope: { type: 'string', description: 'Küçük düzenleme / Sayfa yeniden tasarımı / Sıfırdan site' },
          artDirection: { type: 'string' },
          sector: { type: 'string' },
          checklistPassed: { type: 'integer', minimum: 0 },
          checklistTotal: { type: 'integer', minimum: 0 },
          criticCritical: { type: 'integer', minimum: 0 },
          criticImportant: { type: 'integer', minimum: 0 },
          done: { type: 'boolean', description: 'true: şeridi kaldır' },
        },
      },
    })

    return next(e)
  })

  on('tool.run', { tool: 'mcp__unobvious__design_status' }, async ($, e) => {
    const input = e as unknown as Record<string, unknown>
    if (input.done === true) {
      await update($, status, () => null)
      return { result: 'Şerit kaldırıldı.' }
    }
    const prev = await read($, status)
    // Fields left out keep their last value, so the model can send only what changed.
    const sent = Object.fromEntries(Object.entries(parseStatus(input)).filter(([k]) => k in input))
    const merged = { ...(prev ?? parseStatus({})), ...sent } as DesignStatus
    await update($, status, () => merged)
    await update($, isHidden, () => false)

    return { result: 'Şerit güncellendi.' }
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    const s = await read($, status)
    if (e.props.hasSurvey || s === null || (await read($, isHidden))) {
      return next(e)
    }

    const { Box, Button, Text } = $.ui.resolve(e)
    const dots = STAGES.slice(1).map((_, i) => (i < s.stage ? '●' : '○')).join('')
    const decisions = [s.artDirection, s.scope, s.sector].filter(Boolean).join(' · ')
    const checklist = s.checklistTotal
      ? `checklist ${s.checklistPassed}/${s.checklistTotal} (kalan ${s.checklistTotal - s.checklistPassed})`
      : ''
    const critic =
      s.criticCritical || s.criticImportant
        ? `eleştiri: ${s.criticCritical} kritik, ${s.criticImportant} önemli`
        : ''

    return (
      <Box flexDirection="column">
        <Box>
          <Text bold>Unobvious </Text>
          <Text>
            {dots} {s.stage}/6 {STAGES[s.stage]}
          </Text>
          {decisions !== '' && <Text dimColor>   {decisions}</Text>}
        </Box>
        <Box>
          {checklist !== '' && <Text dimColor>{checklist}   </Text>}
          {critic !== '' && <Text dimColor>{critic}   </Text>}
          <Button
            key="critic"
            label="Eleştir"
            onPress={() => $.prompt.fill({ text: '/unobvious:design-critic ', mode: 'replace' })}
          />
          <Button key="hide" label="Gizle" onPress={() => update($, isHidden, () => true)} />
        </Box>
      </Box>
    )
  })
}
