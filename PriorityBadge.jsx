import React from 'react'

const PRIORITY_CONFIG = {
  High: {
    dot:    'bg-red-500',
    text:   'text-red-400',
    border: 'border-red-500/30',
    bg:     'bg-red-500/15',
    icon:   '▲',
    label:  'High',
  },
  Medium: {
    dot:    'bg-orange-400',
    text:   'text-orange-400',
    border: 'border-orange-500/30',
    bg:     'bg-orange-500/15',
    icon:   '■',
    label:  'Medium',
  },
  Low: {
    dot:    'bg-yellow-400',
    text:   'text-yellow-400',
    border: 'border-yellow-500/30',
    bg:     'bg-yellow-500/15',
    icon:   '▼',
    label:  'Low',
  },
}

/**
 * PriorityBadge
 *
 * @param {string}  priority  - 'High' | 'Medium' | 'Low'
 * @param {string}  size      - 'sm' | 'md' (default 'md')
 * @param {boolean} showIcon  - show directional indicator icon
 * @param {boolean} dot       - render as a dot-only badge (compact mode)
 */
export default function PriorityBadge({
  priority = 'Medium',
  size = 'md',
  showIcon = true,
  dot = false,
}) {
  const cfg = PRIORITY_CONFIG[priority] || PRIORITY_CONFIG.Medium

  if (dot) {
    return (
      <span
        className={`inline-flex items-center justify-center rounded-full ${cfg.dot}`}
        style={{ width: 10, height: 10 }}
        title={priority}
      />
    )
  }

  const padClass  = size === 'sm' ? 'px-1.5 py-0.5' : 'px-2.5 py-0.5'
  const textClass = size === 'sm' ? 'text-xs' : 'text-xs'

  return (
    <span
      className={`inline-flex items-center gap-1 rounded-full border font-semibold select-none ${padClass} ${textClass} ${cfg.bg} ${cfg.text} ${cfg.border}`}
    >
      {showIcon && (
        <span className="text-[9px] leading-none">{cfg.icon}</span>
      )}
      {cfg.label}
    </span>
  )
}
