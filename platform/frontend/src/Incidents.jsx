import React, { useEffect, useState } from 'react'
import './incidents.css'

function Attempt({ api, item }) {
  const [data, set] = useState()
  const [error, fail] = useState('')
  const [saving, busy] = useState(false)
  const [seconds, tick] = useState(0)
  const path = 'incidents/' + item.id
  useEffect(() => {
    const start = Date.now()
    const timer = setInterval(() => tick(Math.floor((Date.now() - start) / 1000)), 1000)
    api(path)
      .then(set)
      .catch((e) => fail(e.message))
    return () => clearInterval(timer)
  }, [path])
  async function submit(e) {
    e.preventDefault()
    const form = new FormData(e.currentTarget)
    busy(true)
    fail('')
    try {
      const previous = await api(path, {
        diagnosis: form.getAll('diagnosis'),
        repairs: form.getAll('repairs'),
        verify: form.has('verify'),
        cause: form.get('cause'),
        prevention: form.get('prevention'),
      })
      set({ ...data, previous })
    } catch (e) {
      fail(e.message)
    } finally {
      busy(false)
    }
  }
  const result = data?.previous
  return (
    <>
      <p>
        {item.category} · {item.id === 'INC-001' ? 'High priority · ' : ''}
        {Math.floor(seconds / 60)}m {seconds % 60}s elapsed · 20 min target
      </p>
      <h2>{item.impact}</h2>
      {error && <p role="alert">{error}</p>}
      {data && (
        <form onSubmit={submit}>
          <div className="evidence-grid">
            <section className="panel">
              <h3>Monitoring · six probes</h3>
              <code>{data.metrics}</code>
              <h3>Logs</h3>
              {data.logs.map((log) => (
                <p key={log}>{log}</p>
              ))}
              {data.hint && (
                <details>
                  <summary>Show hint</summary>Check {data.hint}
                </details>
              )}
            </section>
            <section className="panel">
              <h3>Deployment history</h3>
              <table>
                <thead>
                  <tr>
                    <th>Setting</th>
                    <th>Stable</th>
                    <th>Current</th>
                  </tr>
                </thead>
                <tbody>
                  {Object.entries(data.config).map(([k, v]) => (
                    <tr key={k}>
                      <td>{k}</td>
                      <td>{data.history[k]}</td>
                      <td>{v}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </section>
            <fieldset className="panel">
              <legend>Diagnose affected settings</legend>
              {Object.keys(data.config).map((k) => (
                <label key={k}>
                  <input type="checkbox" name="diagnosis" value={k} /> {k}
                </label>
              ))}
            </fieldset>
            <fieldset className="panel">
              <legend>Restore selected settings</legend>
              {Object.entries(data.actions).map(([k, v]) => (
                <label key={k}>
                  <input type="checkbox" name="repairs" value={k} /> {v}
                </label>
              ))}
            </fieldset>
            <label>
              Cause and customer impact
              <textarea name="cause" maxLength={500} defaultValue={result?.cause} />
            </label>
            <label>
              Prevention and how to test it
              <textarea name="prevention" maxLength={500} defaultValue={result?.prevention} />
            </label>
          </div>
          <label>
            <input type="checkbox" name="verify" /> Repeat probes and compare all three saved tasks
          </label>
          <button disabled={saving}>Run response</button>
          {result && (
            <section className="panel" role="status">
              <h3>Last response · {result.score}/80 automated points</h3>
              <p>
                {Object.entries(result.points)
                  .map(([k, v]) => k + ' +' + v)
                  .join(' · ')}
              </p>
              <code>{result.metrics}</code> · {result.intact ? 'Records intact' : 'Data mismatch'}
              {result.logs.map((log) => (
                <p key={log}>{log}</p>
              ))}
              <p>
                Review the remaining 20 points. Award 5 each for a cause supported by evidence, customer
                impact, a preventive change and a way to test it.
              </p>
            </section>
          )}
        </form>
      )}
    </>
  )
}

export default function Incidents({ api }) {
  const [list, set] = useState([])
  const [id, choose] = useState('INC-001')
  const [filter, search] = useState('')
  const [error, fail] = useState('')
  useEffect(() => {
    api('incidents')
      .then(set)
      .catch((e) => fail(e.message))
  }, [])
  const matches = list.filter((i) => Object.values(i).join(' ').toLowerCase().includes(filter.toLowerCase()))
  const item = matches.find((i) => i.id === id) || matches[0]
  return (
    <div className="drills">
      <h1>Incident practice</h1>
      <p>
        Offline simulations · {list.length} cases · Each attempt starts fresh. Notes are saved locally. Use
        practice data only.
      </p>
      <div className="evidence-grid">
        <input
          aria-label="Search incidents"
          placeholder="Search by number, category or symptom"
          value={filter}
          onChange={(e) => search(e.target.value)}
        />
        <select aria-label="Incident" value={item?.id || ''} onChange={(e) => choose(e.target.value)}>
          {matches.map((i) => (
            <option key={i.id} value={i.id}>
              {i.id} · {i.impact}
            </option>
          ))}
        </select>
      </div>
      {item ? <Attempt key={item.id} api={api} item={item} /> : error || 'No matching cases'}
    </div>
  )
}
