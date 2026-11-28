/* Small browser runtime for the dashboard page.
   It loads the CSV files, computes named calculations, keeps filter values
   (saved in the URL hash so a view can be shared), and redraws on every change. */
(function () {
  const FILES = {
    social_weekly: 'data/social_weekly.csv',
    email_campaigns: 'data/email_campaigns.csv',
    posts: 'data/posts.csv'
  };
  const DEFAULTS = {range: '4', from: '', to: '', platform: '', format: '', metric: 'impressions', rank: 'engagements'};
  const calcs = {}, sources = {}, draws = {}, dataFns = [];
  let params = Object.assign({}, DEFAULTS);
  let cache = new Map(), scheduled = false;

  function readHash() {
    params = Object.assign({}, DEFAULTS);
    new URLSearchParams(location.hash.slice(1)).forEach((v, k) => { if (k in DEFAULTS) params[k] = v; });
  }
  function writeHash() {
    const h = new URLSearchParams();
    Object.keys(params).forEach(k => { if (params[k] !== DEFAULTS[k]) h.set(k, params[k]); });
    const s = h.toString();
    history.replaceState(null, '', location.pathname + location.search + (s ? '#' + s : ''));
  }

  function data(id) {
    if (cache.has(id)) return cache.get(id);
    let res;
    if (calcs[id]) {
      const ins = calcs[id].inputs.map(data);
      const bad = ins.find(i => i.status === 'error'), wait = ins.find(i => i.status !== 'ok');
      if (bad) res = {status: 'error', data: [], message: bad.message};
      else if (wait) res = {status: 'loading', data: []};
      else {
        try { res = {status: 'ok', data: calcs[id].fn(...ins.map(i => i.data))}; }
        catch (e) { console.error(id, e); res = {status: 'error', data: [], message: String(e)}; }
      }
    } else if (sources[id]) res = sources[id];
    else res = {status: FILES[id] ? 'loading' : 'missing', data: []};
    cache.set(id, res);
    return res;
  }

  function safe(fn) { try { fn(); } catch (e) { console.error(e); } }

  function render() {
    scheduled = false;
    cache.clear();
    dataFns.forEach(fn => safe(fn));
    Object.keys(draws).forEach(name => {
      document.querySelectorAll('[data-draw="' + name + '"]').forEach(el => safe(() => draws[name](el)));
    });
  }
  function schedule() {
    if (scheduled) return;
    scheduled = true;
    setTimeout(render, 0);
  }

  function load() {
    Object.keys(FILES).forEach(id => {
      fetch(FILES[id])
        .then(r => { if (!r.ok) throw new Error(FILES[id] + ' returned ' + r.status); return r.text(); })
        .then(t => { sources[id] = {status: 'ok', data: d3.csvParse(t)}; schedule(); })
        .catch(e => { sources[id] = {status: 'error', data: [], message: e.message}; schedule(); });
    });
  }

  window.dash = {
    colors: ['#2f6fed', '#e07a1f', '#1f9d6b', '#a23fd1', '#d1495b'],
    calc(id, opts) { calcs[id] = opts; },
    draw(name, fn) { draws[name] = fn; },
    onData(fn) { dataFns.push(fn); },
    data,
    params() { return Object.assign({}, params); },
    setParams(patch) { Object.assign(params, patch); writeHash(); schedule(); },
    resetParams() { params = Object.assign({}, DEFAULTS); writeHash(); schedule(); },
    start() {
      readHash();
      window.addEventListener('resize', schedule);
      window.addEventListener('hashchange', () => { readHash(); schedule(); });
      load();
      schedule();
    }
  };
})();
