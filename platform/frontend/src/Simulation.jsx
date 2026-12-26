import React, { useEffect, useState } from 'react'
import {
  ChevronLeft,
  ChevronRight,
  Play,
  Pause,
  RotateCcw,
  ArrowRight,
  Terminal,
  GitBranch,
  Network,
  Box,
} from 'lucide-react'

const tracks = {
  '01': [
    'Log pipeline',
    Terminal,
    [
      ['Read', 'cat sample_app.log', 'Read each line from the sample log.'],
      ['Filter', "grep ' 500 '", 'Keep only lines containing the status code 500.'],
      ['Count', 'wc -l', 'Count the matching lines. A pipeline feeds each stage into the next.'],
    ],
  ],
  '02': [
    'Resolve a conflict',
    GitBranch,
    [
      [
        'Branch',
        'git switch -c feature',
        'Start a separate line of work. Both branches later edit the same line.',
      ],
      ['Merge', 'git merge feature', 'Back on main, Git pauses for a decision because the edits conflict.'],
      [
        'Resolve',
        'git add notes.txt',
        'Edit the shared line to keep the intended text, remove the markers and stage the result.',
      ],
      ['Commit', 'git commit', 'Record the resolution with both histories as parents.'],
    ],
  ],
  '03': [
    'Request journey',
    Network,
    [
      ['Client', 'GET /health', 'A browser asks the proxy for a health check.'],
      ['Proxy', 'Forward request', 'The proxy sends the allowed path to FastAPI.'],
      ['Backend', '200 OK', 'The application returns a small health response.'],
      ['Response', 'X-Forwarded-By', 'The proxy stamps the response and sends it back to the browser.'],
    ],
  ],
  '04': [
    'Container lifecycle',
    Box,
    [
      [
        'Image',
        'docker image ls',
        'An image supplies the starting files and settings. There is no container yet.',
      ],
      [
        'Created',
        'docker create --name demo learn-devops-api:mod04',
        'Docker gives the container an identity and writable layer. Its main process has not started.',
      ],
      [
        'Running',
        'docker start demo',
        'The main process runs. The health check can now test whether the app is ready.',
      ],
      [
        'Paused',
        'docker pause demo',
        'The processes are suspended. Memory stays allocated but requests cannot be handled.',
      ],
      [
        'Resumed',
        'docker unpause demo',
        'The same processes continue. The container returns to the running state.',
      ],
      [
        'Exited',
        'docker stop demo',
        'The process stops. Its in-memory tasks disappear. The container and writable layer remain.',
      ],
      [
        'Removed',
        'docker rm demo',
        'The container and its writable layer are gone. The original image is still reusable.',
      ],
    ],
  ],
}

function Container({ step }) {
  const running = step === 2 || step === 4
  return (
    <svg className={'container-art state-' + step} viewBox="0 0 400 210" aria-hidden="true">
      <defs>
        <linearGradient id="side">
          <stop stopColor="#377ae6" />
          <stop offset="1" stopColor="#2447b7" />
        </linearGradient>
        <linearGradient id="topface" x2="1" y2="1">
          <stop stopColor="#abe5ff" />
          <stop offset="1" stopColor="#4a88ff" />
        </linearGradient>
      </defs>
      {[18, 10, 2].map((y) => (
        <path
          key={y}
          transform={'translate(0 ' + y + ')'}
          d="M60 122 200 66 340 122 200 182Z"
          stroke="#78bfff"
          fill="#243774"
        />
      ))}
      <g className="crate">
        <path d="M90 60 180 23 310 71 220 111Z" fill="url(#topface)" />
        <path d="M90 60 220 111V176L90 123Z" fill="url(#side)" />
        <path d="M220 111 310 71V137L220 176Z" fill="#182e7b" stroke="#92cfff" />
        {Array.from({ length: 9 }, (_, i) => (
          <g key={i} transform={`translate(${100 + i * 13} ${71 + i * 5.2})`}>
            <path d="M0 0V50" stroke="#173ca1" strokeWidth="5" />
            <path d="M2 0V50" stroke="#79baff" strokeWidth="2" />
          </g>
        ))}
        <path d="M230 123 300 93M230 137 300 107M230 151 300 121" stroke="#4b65bd" strokeWidth="4" />
        <circle
          cx="290"
          cy="93"
          r="6"
          fill={running ? '#46ffba' : step === 3 ? '#ffbd5c' : '#839acc'}
          className={running ? 'pulse' : ''}
        />
      </g>
      {running && (
        <path className="packets" d="M47 75 47 37 110 12" stroke="#72ffe4" strokeWidth="4" fill="none" />
      )}
      {step === 3 && <path d="M329 59v31m15-31v31" stroke="#ffce75" strokeWidth="8" />}
    </svg>
  )
}

export default function Simulation({ id, change, module }) {
  const [title, Icon, frames] = tracks[id] ?? [module.title, Terminal, module.frames]
  const [step, set] = useState(0)
  const [playing, play] = useState(false)
  const [speed, rate] = useState(1)
  const last = frames.length - 1
  const [state, command, caption] = frames[step]
  useEffect(() => {
    if (!playing) return
    if (step === last) {
      play(false)
      return
    }
    const timer = setTimeout(() => set(step + 1), 3200 / speed)
    return () => clearTimeout(timer)
  }, [step, playing, speed, last])
  function jump(i) {
    play(false)
    set(i)
  }
  return (
    <section className="panel simulation">
      <div className="between">
        <h2>{title}</h2>
        <small>
          Simulation · {step + 1} / {frames.length}
        </small>
      </div>
      <div className="simstage">
        {id === '04' ? (
          <Container step={step} />
        ) : (
          <div className="flow">
            {frames.map(([label], i) => (
              <React.Fragment key={label}>
                {i > 0 && <ArrowRight />}
                <div className={i === step ? 'lit' : ''}>
                  <Icon />
                  {label}
                </div>
              </React.Fragment>
            ))}
          </div>
        )}
        <code key={step}>{command}</code>
      </div>
      <div className="timeline">
        {frames.map(([name], i) => (
          <button key={name} aria-current={step === i ? 'step' : undefined} onClick={() => jump(i)}>
            {name}
          </button>
        ))}
      </div>
      <p aria-live="polite">
        <b>{state}. </b>
        {caption}
      </p>
      <div className="between simcontrols">
        <div className="row">
          <button className="outline" aria-label="Reset simulation" onClick={() => jump(0)}>
            <RotateCcw />
          </button>
          <button
            className="outline"
            disabled={step === 0}
            aria-label="Previous step"
            onClick={() => jump(step - 1)}
          >
            <ChevronLeft />
          </button>
          <button
            onClick={() => {
              if (step === last) set(0)
              play(!playing)
            }}
          >
            {playing ? (
              <>
                <Pause />
                Pause
              </>
            ) : (
              <>
                <Play />
                Play
              </>
            )}
          </button>
          <button
            className="outline"
            disabled={step === last}
            aria-label="Next step"
            onClick={() => jump(step + 1)}
          >
            <ChevronRight />
          </button>
          <select aria-label="Playback speed" value={speed} onChange={(e) => rate(Number(e.target.value))}>
            {[0.5, 1, 2].map((x) => (
              <option key={x} value={x}>
                {x}×
              </option>
            ))}
          </select>
        </div>
        <button className="outline" onClick={() => change(id === '04' ? 'pilot' : 'quiz')}>
          {id === '04' ? 'Docker workshop' : 'Take quiz'}
          <ArrowRight />
        </button>
      </div>
    </section>
  )
}
