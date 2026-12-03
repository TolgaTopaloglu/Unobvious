export type DesignStatus = {
  stage: number
  scope: string
  artDirection: string
  sector: string
  checklistPassed: number
  checklistTotal: number
  criticCritical: number
  criticImportant: number
}

declare module 'claude-code' {
  interface PluginState {
    'unobvious': { status: DesignStatus | null; isHidden: boolean }
  }
}
