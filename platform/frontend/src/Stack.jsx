import React from 'react'

// Original isometric illustration. All elements scale together with the banner.
export default function Stack() {
  return (
    <svg aria-hidden="true" className="stack" viewBox="0 0 420 300" fill="none">
      <defs>
        <linearGradient id="top" x2="1" y2="1">
          <stop stopColor="#fff" />
          <stop offset="1" stopColor="#94afff" />
        </linearGradient>
        <linearGradient id="rim">
          <stop stopColor="#7296ff" />
          <stop offset=".52" stopColor="#465aee" />
          <stop offset="1" stopColor="#2030ae" />
        </linearGradient>
        <linearGradient id="glass" x2="1" y2="1">
          <stop stopColor="#3446c6" />
          <stop offset="1" stopColor="#081454" />
        </linearGradient>
        <linearGradient id="shine">
          <stop stopColor="#c5f7ff" />
          <stop offset=".7" stopColor="#47e3ff" />
          <stop offset="1" stopColor="#8c76ff" />
        </linearGradient>
        <pattern id="grid" width="70" height="36" patternUnits="userSpaceOnUse">
          <path d="M0 18 35 0 70 18 35 36Z" stroke="#c4e1ff" strokeOpacity=".19" />
        </pattern>
        <filter id="glow" x="-50%" y="-100%" width="200%" height="300%">
          <feGaussianBlur stdDeviation="5" />
        </filter>
        <g id="slab" strokeLinejoin="round">
          <path
            d="M109 159v19q0 7 9 11l88 44q10 5 20 0l90-45q9-5 9-11v-18"
            fill="url(#rim)"
            stroke="#b5cfff"
          />
          <path
            d="M116 151 205 107q10-5 21 0l91 45q16 8 0 16l-91 46q-10 5-20 0l-90-46q-15-9 0-17Z"
            stroke="#e2f3ff"
            strokeWidth="1.5"
            fill="url(#top)"
          />
          <path d="m121 178 34 17" stroke="#283cbe" strokeWidth="5" strokeLinecap="round" />
          {[0, 1, 2].map((n) => (
            <ellipse key={n} cx={278 + n * 10} cy={198 - n * 5} rx="2.4" ry="3.2" fill="#73ffeb" />
          ))}
        </g>
        <g id="node">
          <circle r="9" fill="#57dafe" filter="url(#glow)" />
          <circle r="4.2" fill="#97fff7" stroke="white" />
        </g>
      </defs>
      <path fill="url(#grid)" d="M-80 0H540V330H-80Z" />
      <g stroke="url(#shine)" strokeWidth="1.5">
        <path d="m117 182-56 29v25l-57 29M118 145l-45-23V85L28 62M314 184l39 19v25l60 31M320 134l42-21V77l57-28" />
        <path d="M161 218l-50 26v20l-60 31M269 223l48 25v27l35 18" opacity=".6" />
      </g>
      {[
        [61, 236],
        [73, 85],
        [353, 228],
        [362, 77],
        [111, 264],
        [317, 275],
      ].map(([x, y]) => (
        <use key={x} href="#node" x={x} y={y} />
      ))}
      <ellipse cx="217" cy="225" rx="96" ry="34" fill="#0c1989" opacity=".65" filter="url(#glow)" />
      <use href="#slab" y="32" />
      <path d="m116 180 100 50 101-50" stroke="#58fbff" strokeWidth="8" filter="url(#glow)" />
      <use href="#slab" />
      <path d="m116 147 100 50 101-50" stroke="#58fbff" strokeWidth="9" filter="url(#glow)" />
      <use href="#slab" y="-32" />
      <g className="screen">
        <path
          d="M151 49q0-9 8-12l11-5q5-2 12 1l115 52q9 4 9 15v89q0 8-6 11l-12 6-137-157Z"
          fill="url(#top)"
          stroke="#e2edff"
          strokeWidth="2"
        />
        <g transform="matrix(1 .45 0 1 150 35)">
          <rect width="142" height="111" rx="12" fill="url(#glass)" stroke="#e1f4ff" strokeWidth="3" />
          <path d="M0 24H142" stroke="#8096ff" />
          {['#ff99be', '#ffe38b', '#5cfad7'].map((c, i) => (
            <circle key={c} fill={c} cx={14 + i * 11} cy="13" r="3.3" />
          ))}
          <path
            d="m31 46 23 20-23 20"
            stroke="white"
            strokeWidth="8"
            strokeLinecap="round"
            strokeLinejoin="round"
          />
          <path d="M68 85h37" stroke="#60ffe1" strokeWidth="8" strokeLinecap="round" />
        </g>
      </g>
      {[
        [87, 126, 12],
        [331, 50, 15],
        [345, 163, 9],
        [142, 239, 7],
      ].map(([x, y, d]) => (
        <g key={x} transform={`translate(${x} ${y}) scale(${d / 10})`}>
          <path d="M0-9 11-3 0 3-11-3Z" fill="#e4fbff" />
          <path d="M-11-3 0 3v13l-11-6Z" fill="#8daeff" />
          <path d="M11-3 0 3v13l11-6Z" fill="#65e1ff" />
        </g>
      ))}
    </svg>
  )
}
