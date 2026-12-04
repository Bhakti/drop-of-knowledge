(function () {
  const root = document.getElementById('all-articles');
  if (!root) return;

  const grid = document.getElementById('article-results');
  const cards = Array.from(grid.querySelectorAll('.article-result-card'));
  const search = document.getElementById('article-search');
  const pillar = document.getElementById('article-pillar');
  const sort = document.getElementById('article-sort');
  const count = document.getElementById('article-result-count');
  const pagination = document.getElementById('article-pagination');
  const pageNumbers = document.getElementById('article-page-numbers');
  const previous = document.getElementById('article-prev');
  const next = document.getElementById('article-next');
  const pageSize = 6;
  let currentPage = 1;

  const params = new URLSearchParams(window.location.search);
  search.value = params.get('q') || '';
  pillar.value = params.get('pillar') || 'all';
  sort.value = params.get('sort') || 'az';

  function filteredCards() {
    const term = search.value.trim().toLocaleLowerCase();
    return cards.filter(card => {
      const matchesText = !term || (card.dataset.search + ' ' + card.dataset.title).toLocaleLowerCase().includes(term);
      const matchesPillar = pillar.value === 'all' || card.dataset.pillar.split('|').includes(pillar.value);
      return matchesText && matchesPillar;
    }).sort((a, b) => {
      const comparison = a.dataset.title.localeCompare(b.dataset.title);
      return sort.value === 'za' ? -comparison : comparison;
    });
  }

  function updateUrl(pushHistory) {
    const nextParams = new URLSearchParams();
    if (currentPage > 1) nextParams.set('page', currentPage);
    if (search.value.trim()) nextParams.set('q', search.value.trim());
    if (pillar.value !== 'all') nextParams.set('pillar', pillar.value);
    if (sort.value !== 'az') nextParams.set('sort', sort.value);
    const query = nextParams.toString();
    const url = window.location.pathname + (query ? '?' + query : '') + window.location.hash;
    if (pushHistory) window.history.pushState({}, '', url);\n    else window.history.replaceState({}, '', url);
  }

  function render(fromHistory, pushHistory) {
    const visible = filteredCards();
    const totalPages = Math.max(1, Math.ceil(visible.length / pageSize));
    currentPage = Math.min(Math.max(1, currentPage), totalPages);
    const start = (currentPage - 1) * pageSize;
    cards.forEach(card => { card.hidden = true; });
    visible.slice(start, start + pageSize).forEach(card => {
      card.hidden = false;
      grid.appendChild(card);
    });
    count.textContent = visible.length
      ? 'Showing ' + (start + 1) + '–' + Math.min(start + pageSize, visible.length) + ' of ' + visible.length + ' articles'
      : 'No articles match your search. Try another keyword or pillar.';
    pagination.hidden = visible.length <= 12;
    previous.disabled = currentPage === 1;
    next.disabled = currentPage === totalPages;
    pageNumbers.replaceChildren();
    if (!pagination.hidden) {
      for (let page = 1; page <= totalPages; page += 1) {
        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'pagination-number';
        button.textContent = page;
        button.setAttribute('aria-label', 'Page ' + page);
        if (page === currentPage) button.setAttribute('aria-current', 'page');
        button.addEventListener('click', () => { currentPage = page; render(false, true); });
        pageNumbers.appendChild(button);
      }
    }
    if (!fromHistory) updateUrl(Boolean(pushHistory));
  }

  function resetAndRender() { currentPage = 1; render(false); }
  search.addEventListener('input', resetAndRender);
  pillar.addEventListener('change', resetAndRender);
  sort.addEventListener('change', resetAndRender);
  previous.addEventListener('click', () => { currentPage -= 1; render(false, true); });
  next.addEventListener('click', () => { currentPage += 1; render(false, true); });
  window.addEventListener('popstate', () => {
    const state = new URLSearchParams(window.location.search);
    search.value = state.get('q') || '';
    pillar.value = state.get('pillar') || 'all';
    sort.value = state.get('sort') || 'az';
    currentPage = Number(state.get('page')) || 1;
    render(true);
  });

  currentPage = Number(params.get('page')) || 1;
  render(true);
})();
