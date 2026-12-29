/* 官网亮暗色主题切换。
   在 <head> 里同步执行，先于首屏渲染设置 data-theme，避免暗色下闪白。
   手动选择记在 localStorage['pm-theme']；从未手动选过时跟随系统 prefers-color-scheme。
   带 data-dark 属性的图片会在暗色下换成同目录的「原文件名-dark.扩展名」暗色版。 */
(function () {
  var KEY = 'pm-theme';
  var root = document.documentElement;
  var mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;

  function stored() {
    try {
      var v = localStorage.getItem(KEY);
      return v === 'light' || v === 'dark' ? v : '';
    } catch (e) { return ''; }
  }
  function systemTheme() {
    return mq && mq.matches ? 'dark' : 'light';
  }
  function current() {
    return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
  }
  function darkSrcFor(src) {
    var m = /^(.*?)(\.[a-zA-Z0-9]+)(\?.*)?$/.exec(src || '');
    if (!m) return src;
    return m[1] + '-dark' + m[2] + (m[3] || '');
  }
  function swapImages(theme) {
    var imgs = document.querySelectorAll('img[data-dark]');
    for (var i = 0; i < imgs.length; i++) {
      var img = imgs[i];
      if (!img.__pmLightSrc) img.__pmLightSrc = img.getAttribute('src') || '';
      var light = img.__pmLightSrc;
      if (!light) continue;
      var next = theme === 'dark' ? darkSrcFor(light) : light;
      if (img.getAttribute('src') !== next) img.setAttribute('src', next);
    }
  }
  var waitSeq = 0;
  function waitImagesAndShow() {
    var all = document.querySelectorAll('img[data-dark]');
    if (!all.length) { root.classList.remove('theme-pending'); return; }
    var list = [];
    for (var i = 0; i < all.length; i++) {
      var img = all[i];
      var isLazy = img.getAttribute('loading') === 'lazy';
      var nearView = img.getBoundingClientRect && img.getBoundingClientRect().top < (window.innerHeight || 900) + 700;
      if (!isLazy || img.complete || nearView) list.push(img);
    }
    if (!list.length) { root.classList.remove('theme-pending'); return; }
    var seq = ++waitSeq;
    var left = list.length;
    function oneDone() {
      if (seq !== waitSeq) return;
      left--;
      if (left <= 0) root.classList.remove('theme-pending');
    }
    for (var j = 0; j < list.length; j++) {
      (function (im) {
        if (im.complete) { oneDone(); return; }
        function h() {
          im.removeEventListener('load', h);
          im.removeEventListener('error', h);
          oneDone();
        }
        im.addEventListener('load', h);
        im.addEventListener('error', h);
      })(list[j]);
    }
  }
  function apply(theme) {
    root.setAttribute('data-theme', theme);
    root.style.colorScheme = theme;
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', theme === 'dark' ? '#181c24' : '#f3f5f8');
    var btns = document.querySelectorAll('[data-theme-toggle]');
    for (var i = 0; i < btns.length; i++) {
      btns[i].setAttribute('aria-pressed', theme === 'dark' ? 'true' : 'false');
    }
    swapImages(theme);
  }
  function bind() {
    apply(stored() || systemTheme());
    if (root.classList.contains('theme-pending')) waitImagesAndShow();
    var btns = document.querySelectorAll('[data-theme-toggle]');
    for (var i = 0; i < btns.length; i++) {
      (function (btn) {
        if (btn.__pmThemeBound) return;
        btn.__pmThemeBound = true;
        btn.addEventListener('click', function () {
          var next = current() === 'dark' ? 'light' : 'dark';
          try { localStorage.setItem(KEY, next); } catch (e) {}
          root.classList.add('theme-pending');
          apply(next);
          waitImagesAndShow();
        });
      })(btns[i]);
    }
  }

  var initialTheme = stored() || systemTheme();
  apply(initialTheme);
  if (initialTheme === 'dark') root.classList.add('theme-pending');
  if (mq) {
    var onSysChange = function () {
      if (!stored()) {
        root.classList.add('theme-pending');
        apply(systemTheme());
        if (document.readyState !== 'loading') waitImagesAndShow();
      }
    };
    if (mq.addEventListener) mq.addEventListener('change', onSysChange);
    else if (mq.addListener) mq.addListener(onSysChange);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind);
  else bind();
})();
