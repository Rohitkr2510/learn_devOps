import React from 'react'

export default function Incident({ record }) {
  if (!/^M2[4-7]$/.test(record.module) || record.action !== 'verify') return null
  const raw = record.output.split('\n').find((line) => line.startsWith('{"alert"'))
  if (!raw) return null
  let report
  try {
    report = JSON.parse(raw)
  } catch {
    return null
  }
  const { alert, budget, logs, before, after, trace_id } = report
  const slow = before?.['task.lookup']
  const recovered = after?.['task.lookup']
  if (!budget || !logs || !Number.isFinite(slow) || !Number.isFinite(recovered)) return null
  return (
    <section className="incident" aria-label="Incident evidence">
      <div className="between">
        <h3>Incident evidence</h3>
        <strong>SlowTask · {alert.join(' → ')}</strong>
      </div>
      <p>
        One request · <code>{trace_id}</code>
      </p>
      <p>
        Proxy {logs.proxy} ms → Application {logs.api} ms
      </p>
      <h4>Task lookup time</h4>
      {[
        ['Before', slow],
        ['After', recovered],
      ].map(([label, value]) => (
        <div className="timing" key={label}>
          <span>{label}</span>
          <meter
            aria-label={label + ' lookup time in milliseconds'}
            min="0"
            max={Math.max(slow, recovered, 1)}
            value={value}
          />
          <strong>{value.toFixed(1)} ms</strong>
        </div>
      ))}
      <p>
        {budget.good_percent}% within 250 ms · {budget.target}% objective
      </p>
      <div className="between">
        <span>
          {budget.allowed} allowed − {budget.slow} slow = {budget.remaining} remaining
        </span>
        <strong>{budget.decision === 'hold' ? 'Hold optional releases' : 'Within budget'}</strong>
      </div>
    </section>
  )
}
