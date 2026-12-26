import React, { useEffect, useState } from 'react'
import {
  ArrowRight,
  Check,
  CheckCircle2,
  XCircle,
  Lightbulb,
  RotateCcw,
  Play,
  ChevronLeft,
  Box,
  LoaderCircle,
  History,
  Award,
} from 'lucide-react'

export const levels = ['beginner', 'intermediate', 'advanced']
const labels = {
  beginner: 'Beginner',
  intermediate: 'Intermediate',
  advanced: 'Advanced',
  lifecycle: 'Container lifecycle',
  routing: 'Connect the proxy',
  recovery: 'Recover a service',
  incidents: 'Incident simulator',
  exam: 'Practical exam',
}
const tasks = ['lifecycle', 'routing', 'recovery', 'incidents', 'exam']
const restore = [
  'Service to restart',
  [
    ['both', 'Both services'],
    ['api', 'FastAPI only'],
    ['proxy', 'Nginx only'],
  ],
]
const network = [
  [
    'Backend host',
    [
      ['127.0.0.1', '127.0.0.1'],
      ['api', 'api'],
    ],
  ],
  [
    'Backend port',
    [
      ['8080', '8080'],
      ['8000', '8000'],
    ],
  ],
]
const live = {
  lifecycle: {
    title: 'Run a disposable container',
    intro:
      'Arrange the four Docker commands. Create a container, run it, stop it and remove it. The runner checks each state on your computer.',
    hint: 'Use create to reserve the container. Start its process before you stop it.',
  },
  routing: {
    title: 'Route a health check',
    intro:
      'Configure the Nginx upstream. The proxy listens on 8080. The private FastAPI service is named api and listens on 8000. Route a request to the app.',
    fields: network,
    hint: 'Loopback stays inside Nginx. Use the backend service name and its internal port.',
  },
  recovery: {
    title: 'Keep the original task',
    intro:
      'The runner saves a task in FastAPI memory, then stops the proxy. Choose what to restart. Restore access without losing the record.',
    fields: [restore],
    hint: 'The process that owns the task must stay alive.',
  },
  exam: {
    title: 'Restore the release',
    intro:
      'Configure a fresh deployment and choose a response to a proxy outage. Deliver a healthy public route, deny the private route, restore service and retain the original task. All four checks must pass. Work independently.',
    fields: [...network, restore],
  },
}
export function QuizStat({ module: m }) {
  const passed = levels.filter((id) => m.practice[id]?.passed).length
  return (
    <span className="quizstat">
      <Award size={16} />
      {passed}/3 quizzes passed
    </span>
  )
}

export function Practice({ module: m, pilot, api, refresh, change }) {
  const items = pilot ? tasks : levels
  const storageKey = 'devops.activity.' + m.id + (pilot ? '.pilot' : '.quiz')
  const [task, setTask] = useState(
    () => items.find((item) => item === localStorage.getItem(storageKey)) || items[0],
  )
  const [busy, setBusy] = useState(false)
  const [revision, setRevision] = useState(0)
  function select(next) {
    localStorage.setItem(storageKey, next)
    setTask(next)
    setRevision((n) => n + 1)
  }
  return (
    <div className="practice">
      <aside className="panel tasklist">
        <small>{pilot ? 'Docker workshop' : 'Choose difficulty'}</small>
        {items.map((id, i) => {
          const stats = m.practice[id]
          return (
            <button
              key={id}
              disabled={busy}
              aria-pressed={id === task}
              onClick={() => {
                if (id !== task) select(id)
              }}
            >
              {stats.passed ? <CheckCircle2 className="success" /> : <span className="ordinal">{i + 1}</span>}
              <span>
                {labels[id]}
                <em>
                  {stats.attempts
                    ? 'Best ' +
                      stats.best +
                      '% · ' +
                      stats.attempts +
                      (stats.attempts === 1 ? ' attempt' : ' attempts')
                    : stats.size
                      ? stats.size + (id === 'incidents' ? ' cases' : ' questions')
                      : 'Live Docker'}
                </em>
              </span>
            </button>
          )
        })}
        {pilot && (
          <button className="outline" disabled={busy} onClick={() => change('simulation')}>
            <Box />
            Explore simulation
          </button>
        )}
      </aside>
      <Assessment
        key={task + revision}
        id={m.id}
        task={task}
        api={api}
        stats={m.practice[task]}
        busy={busy}
        setBusy={setBusy}
        retry={() => select(task)}
        refresh={refresh}
        next={items[items.indexOf(task) + 1]}
        select={select}
      />
    </div>
  )
}

function Assessment({ id, task, api, stats, busy, setBusy, retry, refresh, next, select }) {
  const path = 'practice/' + id + '/' + task
  const [bank, setBank] = useState(null)
  const draftKey = 'devops.draft.' + id + '.' + task + '.' + stats.version
  const [index, at] = useState(() => Number(sessionStorage.getItem(draftKey + '.step')) || 0)
  const [choices, pick] = useState(() => JSON.parse(sessionStorage.getItem(draftKey) || '[]'))
  const [result, show] = useState(null)
  const [error, fail] = useState('')
  const config = live[task]
  useEffect(() => {
    if (result) return
    sessionStorage.setItem(draftKey, JSON.stringify(choices))
    sessionStorage.setItem(draftKey + '.step', String(index))
  }, [draftKey, index, choices, result])
  useEffect(() => {
    api(path)
      .then(setBank)
      .catch((e) => fail(e.message))
  }, [path])
  async function grade() {
    setBusy(true)
    fail('')
    try {
      const response = await api(path, { version: bank.version, choices })
      sessionStorage.removeItem(draftKey)
      sessionStorage.removeItem(draftKey + '.step')
      show(response)
      await refresh()
    } catch (e) {
      fail(e.message)
    } finally {
      setBusy(false)
    }
  }
  if (!bank) return <div role="status">{error || 'Loading activity…'}</div>
  const q = bank.questions[index]
  const last = index === bank.questions.length - 1
  if (result)
    return (
      <div className="panel assess">
        <div className="between">
          <div>
            <small>
              {labels[task]} · {result.correct} of {result.total} correct
            </small>
            <h2>{result.passed ? 'Passed' : 'Review and try again'}</h2>
          </div>
          <strong className={'score ' + (result.passed ? 'success' : '')}>{result.score}%</strong>
        </div>
        <div className="row">
          <button
            onClick={() => {
              sessionStorage.removeItem(draftKey)
              sessionStorage.removeItem(draftKey + '.step')
              retry()
            }}
          >
            <RotateCcw />
            Try again
          </button>
          {next && (
            <button className="outline" onClick={() => select(next)}>
              {labels[next]}
              <ArrowRight />
            </button>
          )}
        </div>
        {result.review.map((item, i) => (
          <div className="feedback" key={i}>
            {item.correct ? <CheckCircle2 className="success" /> : <XCircle className="miss" />}
            <div>
              <b>{item.prompt || item.explanation}</b>
              {item.prompt && (
                <>
                  <p>
                    {!item.correct && (
                      <>
                        Your choice: {item.selected}
                        <br />
                      </>
                    )}
                    Correct answer: {item.answer}
                  </p>
                  <p>{item.explanation}</p>
                </>
              )}
            </div>
          </div>
        ))}
      </div>
    )
  return (
    <div className="panel assess">
      <div className="between">
        <small>
          {task === 'incidents' ? 'Simulated incident' : config ? 'Live Docker' : labels[task] + ' quiz'}
        </small>
        <span className="threshold">{config ? 'All checks required' : 'Pass at 80%'}</span>
      </div>
      {config ? (
        <>
          <h2>{config.title}</h2>
          <p>{config.intro}</p>
          {config.fields ? (
            config.fields.map(([name, options], i) => (
              <fieldset key={name}>
                <legend>{name}</legend>
                <div className="row">
                  {options.map(([key, label]) => (
                    <button
                      className="choice"
                      key={key}
                      disabled={busy}
                      aria-pressed={choices[i] === key}
                      onClick={() => {
                        const copy = choices.slice()
                        copy[i] = key
                        pick(copy)
                      }}
                    >
                      {label}
                    </button>
                  ))}
                </div>
              </fieldset>
            ))
          ) : (
            <>
              <pre>
                {Array.from({ length: 4 }, (_, i) => i + 1 + '. docker ' + (choices[i] || '_____')).join(
                  '\n',
                )}
              </pre>
              <div className="row">
                {['stop', 'rm', 'start', 'create'].map((c) => (
                  <button
                    key={c}
                    disabled={busy || choices.includes(c)}
                    className="outline"
                    onClick={() => pick([...choices, c])}
                  >
                    {c}
                  </button>
                ))}
                <button disabled={busy || !choices.length} className="outline" onClick={() => pick([])}>
                  Clear
                </button>
              </div>
            </>
          )}
          {config.hint && <Hint text={config.hint} />}
          <p className="note">
            Requires Docker and prepared images. Each run uses temporary resources and removes them
            automatically. Prepare once with <code>./devops prepare-offline</code>.
          </p>
          <button
            disabled={
              busy || Array.from({ length: config.fields?.length || 4 }, (_, i) => choices[i]).some((x) => !x)
            }
            onClick={grade}
          >
            {busy ? (
              <>
                <LoaderCircle className="spin" />
                Running checks…
              </>
            ) : (
              <>
                <Play />
                {task === 'exam' ? 'Submit exam' : 'Run lab'}
              </>
            )}
          </button>
        </>
      ) : (
        <>
          <div className="steps">
            {bank.questions.map((_, i) => (
              <span key={i} className={i === index ? 'current' : choices[i] != null ? 'answered' : ''} />
            ))}
          </div>
          <small>
            {task === 'incidents' ? 'Case' : 'Question'} {index + 1} of {bank.questions.length}
          </small>
          <h2>{q.prompt}</h2>
          {q.evidence && <pre className="evidence">{q.evidence}</pre>}
          <div className="options">
            {q.choices.map((text, i) => (
              <button
                className="choice"
                key={i}
                aria-pressed={choices[index] === i}
                disabled={busy}
                onClick={() => {
                  const copy = choices.slice()
                  copy[index] = i
                  pick(copy)
                }}
              >
                <span>{String.fromCharCode(65 + i)}</span>
                {text}
                {choices[index] === i && <Check />}
              </button>
            ))}
          </div>
          <Hint key={index} text={q.hint} />
          <div className="between">
            <button className="outline" disabled={!index || busy} onClick={() => at(index - 1)}>
              <ChevronLeft />
              Previous
            </button>
            <button
              disabled={choices[index] == null || busy}
              onClick={() => (last ? grade() : at(index + 1))}
            >
              {last ? 'Check answers' : 'Next'}
              <ArrowRight />
            </button>
          </div>
        </>
      )}
      {error && (
        <div className="alert" role="alert">
          {error}
        </div>
      )}
      {bank.history.length > 0 && (
        <div className="history">
          <h3>
            <History />
            Recent attempts
          </h3>
          {bank.history.map((r, i) => (
            <button className="outline" key={i} disabled={busy} onClick={() => show(r)}>
              Attempt {stats.attempts - i} · {r.score}% · {r.passed ? 'Passed' : 'Review'}
              <ArrowRight />
            </button>
          ))}
        </div>
      )}
    </div>
  )
}
function Hint({ text }) {
  return (
    <details className="hintbox">
      <summary>
        <Lightbulb />
        Show hint
      </summary>
      <p>{text}</p>
    </details>
  )
}
