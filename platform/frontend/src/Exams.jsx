import React, { useState, useEffect } from 'react'

export default function Exams({ api, modules }) {
  const [scores, setScores] = useState({})
  const [key, choose] = useState('M00')
  const [form, set] = useState(null)
  const [result, show] = useState(null)
  const [error, fail] = useState('')
  const [busy, wait] = useState(false)
  const refresh = () =>
    api('exams')
      .then(setScores)
      .catch((e) => fail(e.message))
  useEffect(() => {
    refresh()
  }, [])
  useEffect(() => {
    let current = true
    set(null)
    show(null)
    fail('')
    api('exams/' + key)
      .then((data) => {
        if (current) set(data)
      })
      .catch((e) => {
        if (current) fail(e.message)
      })
    return () => {
      current = false
    }
  }, [key])
  async function submit(e) {
    e.preventDefault()
    const data = new FormData(e.currentTarget)
    const answers = {}
    for (const name of Object.keys(form.questions)) {
      answers[name] = ['diagnosis', 'repair'].includes(name) ? data.getAll(name) : data.get(name)?.trim()
    }
    wait(true)
    fail('')
    show(null)
    try {
      show(await api('exams/' + key, { version: form.version, answers }))
      await refresh()
    } catch (e) {
      fail(e.message)
    } finally {
      wait(false)
    }
  }
  return (
    <div className="drills">
      <h1>Independent exams</h1>
      <p>
        {Object.values(scores).filter((s) => s.passed).length} of 36 passed · Unlimited attempts · Each
        submission runs a fresh practical lab.
      </p>
      <select aria-label="Exam module" disabled={busy} value={key} onChange={(e) => choose(e.target.value)}>
        {modules
          .filter((m) => m.id.startsWith('M'))
          .map((m) => (
            <option key={m.id} value={m.id}>
              {m.id} · {m.title} {scores[m.id]?.passed ? '✓' : ''}
            </option>
          ))}
      </select>
      <p>
        Attempts {scores[key]?.attempts ?? 0} · Best {scores[key]?.best ?? '—'} / 100 · Pass with 80 plus a
        successful practical, independent incident response and intact data.
      </p>
      <p>
        Prepare the module tools first. Cluster exercises can take several minutes. Choose every affected
        setting and only the necessary repairs.
      </p>
      {form && (
        <form key={key} onSubmit={submit}>
          <div className="evidence-grid">
            {Object.entries(form.questions).map(([name, prompt]) => (
              <fieldset className="panel" key={name} disabled={busy}>
                <legend>{name}</legend>
                <p>{prompt}</p>
                {form.options[name] ? (
                  form.options[name].map((label) => {
                    const multi = ['diagnosis', 'repair'].includes(name)
                    return (
                      <label key={label}>
                        <input
                          type={multi ? 'checkbox' : 'radio'}
                          required={!multi}
                          name={name}
                          value={label}
                        />{' '}
                        {label}
                      </label>
                    )
                  })
                ) : (
                  <input aria-label={name} name={name} maxLength={120} required />
                )}
              </fieldset>
            ))}
          </div>
          <button disabled={busy} style={{ marginTop: '1rem' }}>
            {busy ? 'Running practical…' : 'Submit exam'}
          </button>
        </form>
      )}
      {error && <p role="alert">{error}</p>}
      {result && (
        <section role="status" className="panel">
          <h2>
            {result.passed ? 'Passed' : 'Retry'} · {result.score}/100
          </h2>
          <p>
            {Object.entries(result.points)
              .map(([k, v]) => k + ' +' + v)
              .join(' · ')}
          </p>
          {!!result.revise.length && (
            <p>
              Review {result.revise.join(', ')} in {key} before retrying.
            </p>
          )}
        </section>
      )}
      <h2>Capstone projects</h2>
      <p>
        In Bash at the repository root, run a project to save its timeline. Start with the corresponding
        lesson prerequisites.
      </p>
      {['M15', 'M19', 'M23', 'M31', 'M35'].map((id) => (
        <p key={id}>
          <code>./devops capstone {id}</code> · {modules.find((m) => m.id === id)?.title}
        </p>
      ))}
    </div>
  )
}
