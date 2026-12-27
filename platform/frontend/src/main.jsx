import React, { useEffect, useRef, useState } from 'react'
import { createRoot } from 'react-dom/client'
import Markdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import {
  Activity,
  ArrowLeft,
  ArrowRight,
  BookOpen,
  Box,
  ChevronLeft,
  ChevronRight,
  Check,
  CircleCheck,
  CircleDashed,
  FlaskConical,
  GitBranch,
  LayoutDashboard,
  ListTree,
  MonitorPlay,
  Moon,
  Network,
  Play,
  RotateCcw,
  Square,
  SquareTerminal,
  ShieldCheck,
  Sun,
  Terminal,
  TriangleAlert,
  Wrench,
  X,
  LoaderCircle,
  Layers,
  BrainCircuit,
  Orbit,
  Boxes,
} from 'lucide-react'
import '@fontsource-variable/inter'
import Stack from './Stack'
import './style.css'
import Incident from './Incident'
import './practice.css'
import { Practice, QuizStat, levels } from './Practice'
import Simulation from './Simulation'

const details = {
  '01': [Terminal, 'Read application logs, spot errors and back up your first Python app.', 'blue'],
  '02': [GitBranch, 'Create branches, resolve a merge conflict and undo a change safely.', 'orange'],
  '03': [Network, 'Trace a request through a proxy and diagnose a service outage.', 'purple'],
  '04': [Box, 'Build a container image and connect two services with Docker Compose.', 'teal'],
}
const tabs = {
  lesson: [BookOpen, 'Lesson'],
  slides: [MonitorPlay, 'Slides'],
  lab: [FlaskConical, 'Lab'],
  simulation: [Orbit, 'Simulation'],
  quiz: [BrainCircuit, 'Quiz'],
  pilot: [Boxes, 'Workshop'],
  help: [Wrench, 'Troubleshooting'],
}
const moduleTabs = (m) => Object.entries(tabs).filter(([id]) => id !== 'pilot' || m.id === '04')
import Exams from './Exams'
import Incidents from './Incidents'
const pages = {
  incidents: [Activity, 'Incidents'],
  overview: [LayoutDashboard, 'Overview'],
  curriculum: [ListTree, 'Curriculum'],
  exams: [BrainCircuit, 'Exams'],
  activity: [Activity, 'Lab activity'],
}
const actions = { start: 'Start lab', verify: 'Verify', reset: 'Reset', stop: 'Stop' }
const count = (m) => Number(m.progress.studied || 0) + Number(m.progress.verified || 0)
const nav = (path) => {
  location.hash = path
}
async function api(path, body) {
  const res = await fetch(
    '/api/' + path,
    body === undefined
      ? {}
      : {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'X-DevOps-Dashboard': '1' },
          body: JSON.stringify(body),
        },
  )
  if (!res.ok) {
    const data = await res.json().catch(() => ({}))
    throw Error(typeof data.detail === 'string' ? data.detail : 'Check your connection and try again.')
  }
  return res.json()
}

function Header({ page, theme, toggle }) {
  const label = theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode'
  return (
    <header>
      <div className="wrap header">
        <a className="brand" href="#overview">
          <span>
            <Terminal size={22} strokeWidth={2.6} />
          </span>
          DevOps Lab
        </a>
        <nav>
          {Object.entries(pages).map(([id, [Icon, title]]) => (
            <a
              href={'#' + id}
              key={id}
              aria-current={(pages[page] ? page : 'curriculum') === id ? 'page' : undefined}
            >
              <Icon />
              {title}
            </a>
          ))}
        </nav>
        <div className="utilities">
          <span className="local">
            <i />
            Local workspace
          </span>
          <button className="icon" title={label} aria-label={label} onClick={toggle}>
            {theme === 'dark' ? <Sun /> : <Moon />}
          </button>
        </div>
      </div>
    </header>
  )
}

function IconTile({ id }) {
  const [Icon, , color] = details[id]
  return (
    <span className={'tile ' + color}>
      <Icon size={25} strokeWidth={2.1} />
    </span>
  )
}

function Overview({ course, open }) {
  const { modules, last_module } = course
  const docker = modules.find((m) => m.id === '04')
  const workshopPasses = docker
    ? Object.entries(docker.practice).filter(([key, value]) => !levels.includes(key) && value.passed).length
    : 0
  const quizPasses = modules.reduce(
    (total, m) => total + levels.filter((id) => m.practice[id].passed).length,
    0,
  )
  const done = modules.filter((m) => count(m) === 2).length
  const studied = modules.filter((m) => m.progress.studied).length
  const verified = modules.filter((m) => m.progress.verified).length
  const percent = Math.round(((studied + verified) / (modules.length * 2)) * 100)
  const last = modules.find((m) => m.id === last_module)
  const current =
    last && (count(last) < 2 || ['quiz', 'pilot', 'simulation'].includes(last.progress.tab))
      ? last
      : modules.find((m) => count(m) < 2) || last || modules[0]
  const p = current.progress
  return (
    <>
      <div className="title">
        <h1>Learning dashboard</h1>
      </div>
      <div className="overview">
        <section className="hero">
          <Stack />
          <div className="intro">
            <div className="eyebrow">
              <span className="tag">{p.tab ? 'Continue learning' : 'Start here'}</span>Module {current.id}
            </div>
            <h2>{current.title}</h2>
            <p>{details[current.id][1]}</p>
            <div className="row">
              <button className="white" onClick={() => open(current)}>
                {p.tab
                  ? p.tab === 'help'
                    ? 'Resume guide'
                    : 'Resume ' + tabs[p.tab][1].toLowerCase()
                  : 'Start lesson'}
                <ArrowRight />
              </button>
              <button
                className="ghost"
                onClick={() => open(current, p.tab === 'slides' ? 'lesson' : 'slides')}
              >
                <MonitorPlay />
                {p.tab === 'slides' ? 'Read lesson' : 'View slides'}
              </button>
            </div>
          </div>
        </section>
        <section className="panel summary">
          <h2>Your progress</h2>
          <div className="stats">
            <div className="donut" style={{ '--progress': percent + '%' }}>
              <div>
                <strong>{percent}%</strong>
                <small>Overall</small>
              </div>
            </div>
            <div className="counts">
              {[
                [BookOpen, 'Lessons read', studied],
                [FlaskConical, 'Labs passed', verified],
                [CircleCheck, 'Completed', done],
                [BrainCircuit, 'Quizzes passed', quizPasses],
              ].map(([Icon, label, n]) => (
                <div key={label}>
                  <Icon />
                  {label}
                  <b>
                    {n}{' '}
                    <span>
                      / {label === 'Quizzes passed' ? modules.length * levels.length : modules.length}
                    </span>
                  </b>
                </div>
              ))}
            </div>
          </div>
          <div className="hint">
            <Layers />
            Complete a lesson and pass its lab to finish a module.
          </div>
        </section>
      </div>
      {docker && (
        <section className="panel workshop">
          <IconTile id="04" />
          <div>
            <h3>
              Docker workshop <small> · {workshopPasses}/5 passed</small>
            </h3>
            <p>Explore the container lifecycle, solve five incidents and take the practical exam.</p>
          </div>
          <button onClick={() => open(docker, 'pilot')}>
            Open workshop <ArrowRight />
          </button>
        </section>
      )}
      <div className="section-title">
        <h2>{group(modules[0]) === 'Beginner path' ? 'Beginner modules' : group(modules[0])}</h2>
        <a href="#curriculum">
          View curriculum <ArrowRight />
        </a>
      </div>
      <div className="cards">
        {modules.map((m) => (
          <button className="panel card" key={m.id} onClick={() => open(m)}>
            <div className="between">
              <IconTile id={m.id} />
              <small>
                {m.frames && 'Level ' + m.level + ' · '}Module {m.id}
              </small>
            </div>
            <h3>{m.title}</h3>
            <p>{details[m.id][1]}</p>
            <div className="track">
              <i style={{ width: count(m) * 50 + '%' }} />
            </div>
            <div className="between">
              <span className={count(m) === 2 ? 'success' : ''}>
                {m.active
                  ? 'Lab active'
                  : count(m) === 2
                    ? 'Completed'
                    : m.progress.tab
                      ? 'In progress'
                      : 'Not started'}
              </span>
              <ArrowRight />
            </div>
            <QuizStat module={m} />
          </button>
        ))}
      </div>
    </>
  )
}

function Curriculum({ course, open }) {
  return (
    <>
      <h1>Curriculum</h1>
      <p>Choose a module, then read the lesson and verify your work in its lab.</p>
      <div className="list">
        {course.modules.map((m) => (
          <section className="panel module-row" key={m.id}>
            <IconTile id={m.id} />
            <div>
              <small>
                {m.frames && 'Level ' + m.level + ' · '}Module {m.id}
              </small>
              <h3>{m.title}</h3>
              <p>{details[m.id][1]}</p>
            </div>
            <div className="links">
              {moduleTabs(m).map(([id, [Icon, label]]) => (
                <button className="outline" key={id} onClick={() => open(m, id)}>
                  {(id === 'lesson' && m.progress.studied) || (id === 'lab' && m.progress.verified) ? (
                    <CircleCheck className="success" />
                  ) : (
                    <Icon />
                  )}
                  {label}
                </button>
              ))}
            </div>
          </section>
        ))}
      </div>
    </>
  )
}

function Result({ record }) {
  return (
    <>
      <Incident record={record} />
      <div className="console">
        <div className="between">
          <span>
            <SquareTerminal /> {actions[record.action]} output
          </span>
          <b className={record.passed ? 'ok' : 'bad'}>{record.passed ? 'Passed' : 'Failed'}</b>
        </div>
        <pre>{record.output}</pre>
      </div>
    </>
  )
}

function History({ course, open }) {
  const [rows, set] = useState(null)
  const [error, fail] = useState('')
  useEffect(() => {
    api('activity')
      .then(set)
      .catch((e) => fail(e.message))
  }, [course])
  return (
    <>
      <h1>Lab activity</h1>
      <p>Your latest 50 lab actions are saved on this computer.</p>
      {error ||
        (!rows ? (
          'Loading…'
        ) : rows.length ? (
          <div className="list">
            {rows.map((r) => (
              <details className="panel attempt" key={r.id}>
                <summary>
                  <span>
                    {r.passed ? <CircleCheck className="success" /> : <TriangleAlert />}{' '}
                    {course.modules.find((m) => m.id === r.module)?.title} · {actions[r.action]}
                  </span>
                  <time>{new Date(r.created.replace(' ', 'T') + 'Z').toLocaleString()}</time>
                  <ChevronRight />
                </summary>
                <Result record={r} />
              </details>
            ))}
          </div>
        ) : (
          <div className="panel empty">
            <FlaskConical size={36} />
            <h2>No lab runs yet</h2>
            <p>Start your first lab to see results here.</p>
            <button onClick={() => open(course.modules[0], 'lab')}>
              Open first lab <ArrowRight />
            </button>
          </div>
        ))}
    </>
  )
}

function Slides({ html, position, save }) {
  const frame = useRef()
  const initial = useRef(position.slide)
  useEffect(() => {
    frame.current.scrollIntoView({ block: 'nearest' })
  }, [])
  useEffect(() => {
    const listen = (e) => {
      if (
        e.source === frame.current?.contentWindow &&
        Number.isInteger(e.data?.slide) &&
        e.data.slide !== position.slide
      )
        save({ slide: e.data.slide })
    }
    window.addEventListener('message', listen)
    return () => window.removeEventListener('message', listen)
  }, [position, save])
  const bridge = `<style>.slide {justify-content:safe center}
    @media(max-width:650px){.slide{inset:5rem .5rem 5rem} .dots{display:none}
    .grid2,.grid3{grid-template-columns:1fr} .brand{font-size:.7rem} header{padding:.5rem}}</style><script>
    go(${initial.current});
    new MutationObserver(()=>parent.postMessage({slide:idx},'*'))
      .observe(document.getElementById('counter'),{childList:true});
    </script>`
  return (
    <iframe
      title="Interactive slides"
      ref={frame}
      sandbox="allow-scripts"
      allowFullScreen
      srcDoc={html.replace('</body>', bridge + '</body>')}
    />
  )
}

function Reader({ files, position, save, change }) {
  const [file, setFile] = useState(null)
  const help = position.tab === 'help'
  const source = files[help ? 'troubleshooting.md' : 'README.md']
  const sections = source.split(/^(?=## )/m)
  if (!help)
    sections[0] +=
      '\nUse the section list or Next section to move through the lesson. The last section lets you mark your reading complete.'
  const selected = Math.min(position.section, sections.length - 1)
  const jump = (n) => {
    save({ section: n })
    window.scrollTo(0, 0)
  }
  function link({ href, children }) {
    if (href === 'slides.html' || href === 'troubleshooting.md')
      return (
        <button className="inline" onClick={() => change(href === 'slides.html' ? 'slides' : 'help')}>
          {children}
        </button>
      )
    if (files[href])
      return (
        <button className="inline" onClick={() => setFile(href)}>
          {children}
        </button>
      )
    return (
      <a href={href} target="_blank" rel="noreferrer">
        {children}
      </a>
    )
  }
  return (
    <div className={help ? '' : 'reader'}>
      {!help && (
        <aside className="panel outline-list">
          <small>In this lesson</small>
          {sections.map((s, i) => (
            <button key={i} aria-current={selected === i ? 'step' : undefined} onClick={() => jump(i)}>
              {i === selected ? <ChevronRight /> : <CircleDashed />}
              {i ? s.split('\n')[0].replace(/^## |[`*]/g, '') : 'Introduction'}
            </button>
          ))}
        </aside>
      )}
      <article className="panel markdown">
        <Markdown remarkPlugins={[remarkGfm]} components={{ a: link }}>
          {help ? source : sections[selected]}
        </Markdown>
        {!help && (
          <div className="between footer">
            <button className="outline" disabled={!selected} onClick={() => jump(selected - 1)}>
              <ChevronLeft />
              Previous
            </button>
            {selected < sections.length - 1 ? (
              <button onClick={() => jump(selected + 1)}>
                Next section
                <ChevronRight />
              </button>
            ) : (
              <button onClick={() => change('lab', { studied: true })}>
                <Check />
                Finish lesson & open lab
              </button>
            )}
          </div>
        )}
      </article>
      {file && (
        <dialog
          ref={(el) => {
            if (el && !el.open) el.showModal()
          }}
          onClose={() => setFile(null)}
        >
          <div className="between">
            <strong>{file}</strong>
            <button className="icon" aria-label="Close" onClick={() => setFile(null)}>
              <X />
            </button>
          </div>
          {file.endsWith('.md') ? <Markdown>{files[file]}</Markdown> : <pre>{files[file]}</pre>}
        </dialog>
      )}
    </div>
  )
}

function Lab({ module: m, busy, run, change, open, course }) {
  const [choice, choose] = useState('')
  const [confirm, set] = useState('')
  const next = course.modules.find((x) => x.id > m.id && count(x) < 2)
  return (
    <section className="panel lab">
      <div className="between">
        <h2>Practice lab</h2>
        <span className="local">
          <i className={m.active ? '' : 'off'} />
          {m.active ? 'Session saved' : 'Not started'}
        </span>
      </div>
      <p>
        {m.active
          ? 'Verify this workspace, or reset it to restore the original files.'
          : 'Start a private working copy on this computer. Your original files stay unchanged.'}
      </p>
      <div className="row">
        {m.options && m.active && (
          <fieldset disabled={!!busy}>
            <legend>{m.challenge}</legend>
            {m.options.map((option, i) => (
              <label key={option} style={{ display: 'block', padding: '0.5rem', cursor: 'pointer' }}>
                <input
                  type="radio"
                  name="repair"
                  checked={choice === String(i + 1)}
                  onChange={() => choose(String(i + 1))}
                />{' '}
                {option}
              </label>
            ))}
          </fieldset>
        )}
        {Object.entries(actions).map(([action, label], i) => {
          const Icon = [Play, CircleCheck, RotateCcw, Square][i]
          return (
            <button
              key={action}
              className={action === (m.active ? 'verify' : 'start') ? '' : 'outline'}
              disabled={
                !!busy ||
                (action === 'verify' && m.options && !choice) ||
                (action === 'start' ? m.active : !m.active)
              }
              onClick={() => (['reset', 'stop'].includes(action) ? set(action) : run(m, action, choice))}
            >
              <Icon />
              {label}
            </button>
          )
        })}
      </div>
      {confirm && (
        <div className="confirm" role="alert">
          <p>
            {actions[confirm]} will discard this session’s edits and tasks. Your course progress stays saved.
          </p>
          <div className="row">
            <button
              onClick={() => {
                choose('')
                run(m, confirm)
                set('')
              }}
            >
              Confirm {confirm}
            </button>
            <button className="outline" onClick={() => set('')}>
              Cancel
            </button>
          </div>
        </div>
      )}
      {busy && (
        <p className="busy" role="status">
          <LoaderCircle />
          {busy} · Waiting for the local runner…
        </p>
      )}
      {m.latest && <Result record={m.latest} />}
      {!!m.progress.verified && (
        <div className="between footer">
          <span className="success">
            <CircleCheck /> Lab passed
          </span>
          {!m.progress.studied ? (
            <button onClick={() => change('lesson')}>
              Finish reading <ArrowRight />
            </button>
          ) : next ? (
            <button onClick={() => open(next)}>
              Next module <ArrowRight />
            </button>
          ) : (
            <a href="#overview">Back to overview</a>
          )}
        </div>
      )}
    </section>
  )
}

function Viewer({ module: m, position, save, open, ...rest }) {
  const [files, set] = useState(null)
  const [error, fail] = useState('')
  useEffect(() => {
    api('content/' + m.id)
      .then(set)
      .catch((e) => fail(e.message))
  }, [m.id])
  const change = (tab, more = {}) => {
    save({ tab, ...more })
    window.scrollTo(0, 0)
  }
  return (
    <>
      <div className="between">
        <a className="back" href="#overview">
          <ArrowLeft /> Dashboard
        </a>
        <select
          aria-label="Choose module"
          value={m.id}
          onChange={(e) => open(rest.course.modules.find((x) => x.id === e.target.value))}
        >
          {rest.course.modules.map((x) => (
            <option key={x.id} value={x.id}>
              {x.id} · {x.title}
            </option>
          ))}
        </select>
      </div>
      <div className="lesson-title">
        <IconTile id={m.id} />
        <h1>{m.title}</h1>
      </div>
      <div className="tabs">
        {moduleTabs(m).map(([id, [Icon, label]]) => (
          <button key={id} aria-pressed={id === position.tab} onClick={() => change(id)}>
            <Icon />
            {label}
          </button>
        ))}
      </div>
      {error ||
        (!files ? (
          'Loading…'
        ) : position.tab === 'slides' ? (
          <Slides html={files['slides.html']} position={position} save={save} />
        ) : position.tab === 'simulation' ? (
          <Simulation module={m} id={m.id} change={change} />
        ) : position.tab === 'quiz' || position.tab === 'pilot' ? (
          <Practice
            key={position.tab}
            module={m}
            pilot={position.tab === 'pilot'}
            api={api}
            refresh={rest.refresh}
            change={change}
          />
        ) : position.tab === 'lab' ? (
          <Lab {...rest} module={m} change={change} open={open} />
        ) : (
          <Reader key={position.tab} files={files} position={position} save={save} change={change} />
        ))}
    </>
  )
}

const tracks = [
  'Beginner path',
  'Delivery and automation',
  'Cloud and Kubernetes',
  'Observability and reliability',
  'Security and recovery',
  'Performance and chaos',
  'Original labs',
]
const group = (item) => (!item?.frames ? tracks.at(-1) : tracks[Math.max(0, item.level - 3)])

function App() {
  const [track, selectTrack] = useState(null)
  const [course, set] = useState(null)
  const [page, route] = useState(location.hash.slice(1) || 'overview')
  const [busy, pending] = useState('')
  const [error, fail] = useState('')
  const queue = useRef(Promise.resolve())
  const handle = (e) => fail(e.message)
  const refresh = () => api('course').then(set).catch(handle)
  useEffect(() => {
    refresh()
    const navigate = () => {
      route(location.hash.slice(1) || 'overview')
      window.scrollTo(0, 0)
    }
    window.addEventListener('hashchange', navigate)
    return () => window.removeEventListener('hashchange', navigate)
  }, [])
  const theme = course?.theme || 'light'
  useEffect(() => {
    document.documentElement.dataset.theme = theme
  }, [theme])
  if (!course) return <div className="empty">{error || 'Opening DevOps Lab…'}</div>
  function save(m, updates) {
    const { tab = 'lesson', section = 0, slide = 0, studied = false } = m.progress
    const pos = { tab, section, slide, studied: !!studied, ...updates }
    set((c) => ({
      ...c,
      last_module: m.id,
      modules: c.modules.map((x) => (x.id === m.id ? { ...x, progress: { ...x.progress, ...pos } } : x)),
    }))
    queue.current = queue.current.then(() => api('position/' + m.id, pos)).catch(handle)
  }
  function open(m, tab) {
    save(m, { tab: tab || m.progress.tab || 'lesson' })
    nav(m.id)
  }
  async function run(m, action, choice) {
    pending(m.title + ' · ' + actions[action])
    fail('')
    try {
      await api('lab/' + m.id + '/' + action + (action === 'verify' && choice ? '?choice=' + choice : ''), {})
      await queue.current
      await refresh()
    } catch (e) {
      handle(e)
      await refresh()
    } finally {
      pending('')
    }
  }
  async function toggle() {
    try {
      const result = await api('theme/' + (theme === 'light' ? 'dark' : 'light'), {})
      set((c) => ({ ...c, ...result }))
    } catch (e) {
      handle(e)
    }
  }
  const m = course.modules.find((x) => x.id === page)
  const last = course.modules.find((item) => item.id === course.last_module)
  const expanded = m ? group(m) : (track ?? (last ? group(last) : 'Beginner path'))
  for (const item of course.modules) {
    if (item.frames)
      details[item.id] = [
        [Terminal, Terminal, Network, Box, GitBranch, Network, Activity, ShieldCheck, Activity][item.level],
        item.challenge,
        ['blue', 'orange', 'purple', 'teal', 'orange', 'teal', 'purple', 'blue', 'teal'][item.level],
      ]
  }
  const path = { ...course, modules: course.modules.filter((item) => group(item) === expanded) }
  return (
    <>
      <Header page={page} theme={theme} toggle={toggle} />
      <main className="wrap">
        {!m && page !== 'activity' && page !== 'incidents' && page !== 'exams' && (
          <div className="row" style={{ marginBottom: '1.4rem' }}>
            {tracks.map((value) => (
              <button
                key={String(value)}
                className={value === expanded ? '' : 'outline'}
                aria-pressed={value === expanded}
                onClick={() => selectTrack(value)}
              >
                {value}
              </button>
            ))}
          </div>
        )}
        {error && (
          <div className="between alert" role="alert">
            {error}
            <button className="icon" aria-label="Dismiss" onClick={() => fail('')}>
              <X />
            </button>
          </div>
        )}
        {m ? (
          <Viewer
            key={m.id}
            module={m}
            position={{ tab: 'lesson', section: 0, slide: 0, ...m.progress }}
            save={(updates) => save(m, updates)}
            open={open}
            course={path}
            busy={busy}
            run={run}
            refresh={refresh}
          />
        ) : page === 'exams' ? (
          <Exams api={api} modules={course.modules} />
        ) : page === 'incidents' ? (
          <Incidents api={api} />
        ) : page === 'curriculum' ? (
          <Curriculum course={path} open={open} />
        ) : page === 'activity' ? (
          <History course={course} open={open} />
        ) : (
          <Overview course={path} open={open} />
        )}
      </main>
    </>
  )
}
createRoot(document.getElementById('root')).render(<App />)
