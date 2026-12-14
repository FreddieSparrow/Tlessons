// Enhance existing links and text. No network calls or saved search history.
const filters = document.querySelector('#filters');
if (filters) {
  const search = filters.querySelector('input');
  const topics = Array.from(filters.querySelectorAll('[data-topic]'));
  const cards = Array.from(document.querySelectorAll('.catalogue article'));
  const count = document.querySelector('#result-count');
  const empty = document.querySelector('#empty');
  const normalise = text => text.toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  function filterLessons() {
    const topic = topics.find(button => button.getAttribute('aria-pressed') === 'true').dataset.topic;
    const terms = normalise(search.value).split(' ');
    let total = 0;
    for (const card of cards) {
      const haystack = normalise(card.textContent + ' ' + card.dataset.keywords);
      card.hidden = (topic && topic !== card.dataset.topic) || !terms.every(term => haystack.includes(term));
      if (!card.hidden) total++;
    }
    count.textContent = total + (total === 1 ? ' lesson' : ' lessons');
    empty.hidden = total > 0;
  }
  for (const button of topics) {
    button.addEventListener('click', () => {
      topics.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
      filterLessons();
    });
  }
  search.addEventListener('input', filterLessons);
  empty.querySelector('button').addEventListener('click', () => {
    search.value = '';
    topics[0].click();
    search.focus();
  });
  filters.hidden = false;
  window.addEventListener('pageshow', filterLessons);
  filterLessons();
}

for (const button of document.querySelectorAll('.print')) {
  button.hidden = false;
  button.addEventListener('click', () => window.print());
}

// Show the model responses on paper, then restore the reader’s place.
let closed = [];
window.addEventListener('beforeprint', () => {
  closed = Array.from(document.querySelectorAll('details:not([open])'));
  closed.forEach(item => item.open = true);
});
window.addEventListener('afterprint', () => closed.forEach(item => item.open = false));
