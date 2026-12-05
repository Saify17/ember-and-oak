import { useEffect, useRef, useState } from 'react'
import { ABOUT_IMG } from '../data/menu.js'
import { RESTAURANT } from '../lib/config.js'
import Reveal from './Reveal.jsx'

function Counter({ to, decimals = 0, suffix = '' }) {
  const ref = useRef(null)
  const [val, setVal] = useState(0)

  useEffect(() => {
    const el = ref.current
    if (!el) return
    const obs = new IntersectionObserver(
      ([entry]) => {
        if (!entry.isIntersecting) return
        obs.disconnect()
        const start = performance.now()
        const dur = 1400
        function tick(now) {
          const p = Math.min((now - start) / dur, 1)
          const eased = 1 - Math.pow(1 - p, 3)
          setVal(to * eased)
          if (p < 1) requestAnimationFrame(tick)
        }
        requestAnimationFrame(tick)
      },
      { threshold: 0.4 },
    )
    obs.observe(el)
    return () => obs.disconnect()
  }, [to])

  return (
    <span ref={ref}>
      {val.toFixed(decimals)}
      {suffix}
    </span>
  )
}

export default function About({ t, lang }) {
  const stats = [
    { value: 10, suffix: '', label: t.statYears },
    { value: 20, suffix: '', label: t.statDishes },
    { value: 2400, suffix: '+', label: t.statGuests },
    { value: 4.8, decimals: 1, suffix: '★', label: t.statRating },
  ]
  return (
    <section id="about" className="mx-auto max-w-6xl scroll-mt-20 px-4 py-14 md:py-20">
      <div className="grid items-center gap-10 md:grid-cols-2">
        <Reveal>
          <div className="scene-3d relative mx-auto w-full max-w-sm">
            {/* Portrait 3:4 photo, feathered edges — no shape, no frame, no outline */}
            <img
              src={ABOUT_IMG}
              alt={lang === 'es' ? 'El pitmaster de Ember & Oak cuidando el ahumador' : 'Ember & Oak pitmaster tending the smoker'}
              className="about-feather tilt-3d aspect-[3/4] w-full object-cover transition duration-700 hover:scale-105"
              loading="lazy"
            />
            <div className="pop-layer animate-floaty absolute -bottom-5 right-4 rounded-2xl bg-coal-900 px-5 py-3 text-white shadow-2xl md:right-8">
              <p className="font-display text-2xl font-bold leading-none text-oak-400">4 AM</p>
              <p className="mt-1 text-xs font-semibold text-white/80">
                {lang === 'es' ? 'El fuego se enciende cada día' : 'The fire starts every day'}
              </p>
            </div>
          </div>
        </Reveal>

        <Reveal delay={120}>
          <div>
            <p className="text-xs font-bold uppercase tracking-[0.2em] text-ember-600">
              {t.aboutEyebrow}
            </p>
            <h2 className="mt-2 font-display text-3xl font-bold leading-tight md:text-4xl">
              {t.aboutTitle}
            </h2>
            <p className="mt-4 leading-relaxed text-stone-600">{t.aboutText}</p>
            <ul className="mt-5 space-y-2.5">
              {[t.aboutPoint1, t.aboutPoint2, t.aboutPoint3].map((point) => (
                <li key={point} className="flex items-start gap-2.5 text-sm font-semibold text-stone-700">
                  <span className="mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-ember-100 text-xs font-bold text-ember-700">
                    ✓
                  </span>
                  {point}
                </li>
              ))}
            </ul>
            <div className="mt-8 grid grid-cols-2 gap-4 sm:grid-cols-4">
              {stats.map((s) => (
                <div key={s.label} className="lift-3d rounded-2xl bg-white p-4 text-center shadow-sm ring-1 ring-stone-200">
                  <p className="font-display text-2xl font-bold text-ember-700">
                    <Counter to={s.value} decimals={s.decimals || 0} suffix={s.suffix} />
                  </p>
                  <p className="mt-1 text-[11px] font-bold uppercase tracking-wide text-stone-500">
                    {s.label}
                  </p>
                </div>
              ))}
            </div>
            <p className="mt-5 text-sm font-semibold text-stone-500">
              ★ {RESTAURANT.rating} · {RESTAURANT.reviewCount.toLocaleString('en-US')} {t.reviewsLabel}
            </p>
          </div>
        </Reveal>
      </div>
    </section>
  )
}
