import { DEALS } from '../data/menu.js'
import { formatUsd } from '../lib/config.js'
import Reveal from './Reveal.jsx'

export default function Deals({ t, lang, cart, onAdd, onSetQty }) {
  return (
    <section id="deals" className="scroll-mt-20 bg-cream-dark/60">
      <div className="mx-auto max-w-6xl px-4 py-12">
        <Reveal>
          <h2 className="font-display text-3xl font-bold md:text-4xl">{t.dealsTitle}</h2>
          <p className="mt-1 text-stone-600">{t.dealsSub}</p>
        </Reveal>
        <div className="mt-6 grid gap-5 md:grid-cols-3">
          {DEALS.map((deal, i) => {
            const qty = cart[deal.id] || 0
            return (
              <Reveal key={deal.id} delay={i * 100} className="h-full">
                <article className="lift-3d group flex h-full flex-col overflow-hidden rounded-3xl bg-white shadow-sm ring-1 ring-stone-200">
                  <div className="relative overflow-hidden">
                    <img
                      src={deal.photo}
                      alt={deal.name[lang]}
                      className="h-44 w-full object-cover transition duration-500 group-hover:scale-110"
                      loading="lazy"
                    />
                    <span className="absolute top-2 start-2 rounded-full bg-gradient-to-r from-ember-600 to-oak-500 px-2.5 py-1 text-xs font-bold text-white shadow-lg">
                      {lang === 'es' ? 'Ahorra' : 'Save'}{' '}
                      {formatUsd(deal.wasPrice - deal.price)}
                    </span>
                  </div>
                  <div className="flex flex-1 flex-col p-4">
                    <h3 className="font-display text-xl font-bold">
                      {deal.name[lang]}
                    </h3>
                    <p className="mt-1 flex-1 text-sm leading-relaxed text-stone-600">
                      {deal.desc[lang]}
                    </p>
                    <p className="mt-2 text-sm font-semibold text-stone-500">
                      {t.serves} {deal.serves[lang]}{' '}
                      {lang === 'en' ? 'people' : 'personas'}
                    </p>
                    <div className="mt-3 flex items-center justify-between gap-2">
                      <p>
                        <span className="text-xl font-bold text-ember-700">
                          {formatUsd(deal.price)}
                        </span>{' '}
                        <span className="text-sm text-stone-400 line-through">
                          {t.was} {formatUsd(deal.wasPrice)}
                        </span>
                      </p>
                      {qty === 0 ? (
                        <button
                          onClick={() => onAdd(deal.id)}
                          className="rounded-full bg-gradient-to-r from-ember-600 to-oak-500 px-4 py-2 text-sm font-bold text-white shadow-md shadow-ember-600/25 transition hover:scale-105 active:scale-95"
                        >
                          + {t.addDeal}
                        </button>
                      ) : (
                        <span className="inline-flex items-center rounded-full bg-coal-900 text-white shadow-md">
                          <button
                            onClick={() => onSetQty(deal.id, qty - 1)}
                            className="px-3 py-2 text-lg font-bold transition hover:scale-110"
                            aria-label="Decrease quantity"
                          >
                            −
                          </button>
                          <span className="min-w-6 text-center text-sm font-bold">
                            {qty}
                          </span>
                          <button
                            onClick={() => onSetQty(deal.id, qty + 1)}
                            className="px-3 py-2 text-lg font-bold transition hover:scale-110"
                            aria-label="Increase quantity"
                          >
                            +
                          </button>
                        </span>
                      )}
                    </div>
                  </div>
                </article>
              </Reveal>
            )
          })}
        </div>
      </div>
    </section>
  )
}
