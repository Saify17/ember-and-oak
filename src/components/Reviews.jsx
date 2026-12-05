import { useEffect, useState } from 'react'
import { REVIEWS } from '../data/menu.js'
import { RESTAURANT } from '../lib/config.js'
import Reveal from './Reveal.jsx'

export default function Reviews({ t, lang }) {
  const [index, setIndex] = useState(0)
  const [paused, setPaused] = useState(false)

  useEffect(() => {
    if (paused) return
    const id = setInterval(() => setIndex((i) => (i + 1) % REVIEWS.length), 5000)
    return () => clearInterval(id)
  }, [paused])

  const r = REVIEWS[index]

  return (
    <section
      id="reviews"
      className="mx-auto max-w-6xl scroll-mt-20 px-4 py-12"
      onMouseEnter={() => setPaused(true)}
      onMouseLeave={() => setPaused(false)}
    >
      <Reveal>
        <h2 className="font-display text-3xl font-bold md:text-4xl">{t.reviewsTitle}</h2>
        <p className="mt-1 text-stone-600">
          ★ {RESTAURANT.rating} · {RESTAURANT.reviewCount.toLocaleString('en-US')}{' '}
          {t.reviewsLabel}
        </p>
      </Reveal>

      <Reveal delay={100}>
        <div className="scene-3d mt-6">
          <figure
            key={index}
            className="tilt-3d animate-fade-slide mx-auto max-w-3xl rounded-3xl bg-white p-8 text-center shadow-xl shadow-black/10 ring-1 ring-stone-200"
          >
            <div className="text-2xl tracking-wide text-oak-500" aria-label={`${r.stars} stars`}>
              {'★'.repeat(r.stars)}
              {'☆'.repeat(5 - r.stars)}
            </div>
            <blockquote className="mt-4 font-display text-xl font-bold leading-relaxed md:text-2xl">
              “{r.text[lang]}”
            </blockquote>
            <figcaption className="mt-4 text-sm font-bold text-ember-700">
              — {r.name}
            </figcaption>
          </figure>

          <div className="mt-5 flex items-center justify-center gap-2">
            {REVIEWS.map((_, i) => (
              <button
                key={i}
                onClick={() => setIndex(i)}
                aria-label={`Show review ${i + 1}`}
                className={`h-2.5 rounded-full transition-all duration-300 ${
                  i === index
                    ? 'w-8 bg-gradient-to-r from-ember-600 to-oak-500'
                    : 'w-2.5 bg-stone-300 hover:bg-stone-400'
                }`}
              />
            ))}
          </div>

          <div className="mt-6 grid gap-4 sm:grid-cols-3">
            {REVIEWS.slice(0, 3).map((rev) => (
              <button
                key={rev.name}
                onClick={() => setIndex(REVIEWS.indexOf(rev))}
                className={`rounded-2xl p-4 text-left shadow-sm ring-1 transition hover:-translate-y-1 hover:shadow-md ${
                  REVIEWS.indexOf(rev) === index
                    ? 'bg-coal-900 text-white ring-coal-900'
                    : 'bg-white ring-stone-200'
                }`}
              >
                <p className="text-sm text-oak-500">{'★'.repeat(rev.stars)}</p>
                <p className="mt-1 line-clamp-2 text-sm leading-relaxed">
                  “{rev.text[lang]}”
                </p>
                <p className="mt-2 text-xs font-bold">— {rev.name}</p>
              </button>
            ))}
          </div>
        </div>
      </Reveal>
    </section>
  )
}
