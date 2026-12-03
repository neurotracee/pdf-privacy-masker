/* pm-dl-resolver：下载按钮始终指向 Gitee 最新发布的 exe / apk。
   优先 Gitee API（国内快），失败退 GitHub API；都失败则退到发布页，绝不发旧版本。 */
(function () {
  var GITEE_API = 'https://gitee.com/api/v5/repos/bio234/pdf-privacy-masker/releases/latest';
  var GITHUB_API = 'https://api.github.com/repos/neurotracee/pdf-privacy-masker/releases/latest';
  var RELEASE_PAGE = 'https://gitee.com/bio234/pdf-privacy-masker/releases/latest';
  var CACHE_KEY = 'pm-dl-cache';
  var TTL = 30 * 60 * 1000;

  function setHref(ids, url) {
    ids.forEach(function (id) {
      var el = document.getElementById(id);
      if (el) el.setAttribute('href', url);
    });
  }

  function pick(assets) {
    var exe = null, apk = null;
    (assets || []).forEach(function (a) {
      var n = (a.name || '').toLowerCase();
      var u = a.browser_download_url;
      if (!u) return;
      if (!exe && /\.exe$/.test(n)) exe = u;
      if (/\.apk$/.test(n) && (!apk || n.indexOf('arm64') > -1)) apk = u;
    });
    return { exe: exe, apk: apk };
  }

  function bumpVersion(tag) {
    if (!tag || typeof I18N === 'undefined') return;
    ['zh', 'en'].forEach(function (l) {
      var d = I18N[l];
      if (d && d['hero.meta']) d['hero.meta'] = d['hero.meta'].replace(/v[\d.]+/, tag);
    });
    try { if (typeof applyLang === 'function') applyLang(lang); } catch (e) {}
  }

  function apply(data) {
    var got = pick(data.assets);
    // 拿不到对应附件时退到发布页，保证用户不会下到旧版本
    setHref(['ctaWin', 'ctaWin2'], got.exe || RELEASE_PAGE);
    setHref(['ctaAndroid', 'ctaAndroid2'], got.apk || RELEASE_PAGE);
    bumpVersion(data.tag_name);
  }

  function fallbackToPage() {
    setHref(['ctaWin', 'ctaWin2'], RELEASE_PAGE);
    setHref(['ctaAndroid', 'ctaAndroid2'], RELEASE_PAGE);
  }

  function readCache() {
    try {
      var raw = localStorage.getItem(CACHE_KEY);
      if (!raw) return null;
      var o = JSON.parse(raw);
      if (!o || !o.t || Date.now() - o.t > TTL) return null;
      return o.data;
    } catch (e) { return null; }
  }

  function writeCache(data) {
    try {
      localStorage.setItem(CACHE_KEY, JSON.stringify({
        t: Date.now(),
        data: { tag_name: data.tag_name, assets: (data.assets || []).map(function (a) {
          return { name: a.name, browser_download_url: a.browser_download_url };
        }) }
      }));
    } catch (e) {}
  }

  function getJSON(url, ms) {
    var ctrl = typeof AbortController !== 'undefined' ? new AbortController() : null;
    var timer = ctrl ? setTimeout(function () { ctrl.abort(); }, ms) : null;
    return fetch(url, { signal: ctrl ? ctrl.signal : undefined, headers: { Accept: 'application/json' } })
      .then(function (r) { if (!r.ok) throw new Error('http ' + r.status); return r.json(); })
      .finally(function () { if (timer) clearTimeout(timer); });
  }

  var cached = readCache();
  if (cached) { apply(cached); return; }

  getJSON(GITEE_API, 5000)
    .catch(function () { return getJSON(GITHUB_API, 6000); })
    .then(function (data) {
      if (!data || !data.assets || !data.assets.length) throw new Error('no assets');
      apply(data);
      writeCache(data);
    })
    .catch(fallbackToPage);
})();
