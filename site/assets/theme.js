/* 官网亮暗色主题切换（单一事实来源：data-theme 与图片 src 始终同源）。
   在 <head> 同步执行，先于首屏渲染设置 data-theme，避免暗色闪白。
   规则：手动选择记在 localStorage['pm-theme']；未手动选过时跟随系统 prefers-color-scheme。
   图片：img[data-dark] 的 data-light 是不可变亮色基准；换源只由 apply(theme) 统一计算，
   绝不用「当前 src」反推亮色地址，避免浏览器恢复 DOM 后把暗图地址当成亮色基准。 */
(function () {
  var KEY = 'pm-theme';
  var root = document.documentElement;
  var mq = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
  var syncTimer = 0;

  function stored() {
    try {
      var v = localStorage.getItem(KEY);
      return v === 'light' || v === 'dark' ? v : '';
    } catch (e) { return ''; }
  }
  function systemTheme() {
    return mq && mq.matches ? 'dark' : 'light';
  }
  function desiredTheme() {
    return stored() || systemTheme();
  }
  function current() {
    return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
  }
  function stripDark(url) {
    return (url || '').replace(/-dark(?=\.[a-zA-Z0-9]+(\?|$))/, '');
  }
  function darkSrcFor(src) {
    return stripDark(src).replace(/(\.[a-zA-Z0-9]+)(\?.*)?$/, '-dark$1$2');
  }
  function targetFor(img, theme) {
    var light = img.getAttribute('data-light');
    if (!light) {
      light = stripDark(img.getAttribute('src') || '');
      if (light) img.setAttribute('data-light', light);
    }
    if (!light) return '';
    return theme === 'dark' ? darkSrcFor(light) : light;
  }
  function absUrl(u) {
    try { return new URL(u, document.baseURI).href; } catch (e) { return u; }
  }
  function cleanup(img) {
    if (img.__pmLoad) {
      img.removeEventListener('load', img.__pmLoad);
      img.removeEventListener('error', img.__pmErr);
      clearTimeout(img.__pmTimer);
      img.__pmLoad = null;
      img.__pmErr = null;
    }
  }

  function syncOne(img, theme) {
    var next = targetFor(img, theme);
    if (!next) return;
    var targetAbs = absUrl(next);

    if (img.__pmTarget !== next) {
      cleanup(img);
      img.__pmTarget = next;
      var onDone = function () {
        if (img.__pmTarget !== next || img.getAttribute('src') !== next) return;
        if (img.currentSrc && img.currentSrc !== targetAbs) return;
        cleanup(img);
        img.classList.remove('theme-img-wait');
      };
      var onErr = function () {
        if (img.__pmTarget !== next) return;
        cleanup(img);
        img.classList.remove('theme-img-wait');
      };
      img.__pmLoad = onDone;
      img.__pmErr = onErr;
      img.addEventListener('load', onDone);
      img.addEventListener('error', onErr);
      img.__pmTimer = setTimeout(function () {
        if (img.__pmTarget === next) {
          cleanup(img);
          img.classList.remove('theme-img-wait');
        }
      }, 4000);
      // 只有 src 需要改、或浏览器已加载了另一套主题图时才隐藏；本来就对的懒加载图直接加载不隐藏
      var needsHide = img.getAttribute('src') !== next || (img.complete && img.currentSrc && img.currentSrc !== targetAbs);
      if (needsHide) img.classList.add('theme-img-wait');
      if (img.getAttribute('src') !== next) img.setAttribute('src', next);
    } else if (img.getAttribute('src') !== next) {
      img.classList.add('theme-img-wait');
      img.setAttribute('src', next);
    }

    // 目标图已就绪（含缓存命中）：直接显示
    if (img.complete && img.naturalWidth > 0 && img.currentSrc === targetAbs) {
      cleanup(img);
      img.classList.remove('theme-img-wait');
    }
  }

  function swapImages(theme) {
    var imgs = document.querySelectorAll('img[data-dark]');
    for (var i = 0; i < imgs.length; i++) syncOne(imgs[i], theme);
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

  // 解析期微任务即时换源：img 一插入 DOM 就在首次绘制前同步 src，不等 DOMContentLoaded。
  var observer = null;
  function handleAdded(node) {
    if (node.nodeType !== 1) return;
    var theme = current();
    if (node.tagName === 'IMG' && node.hasAttribute('data-dark')) syncOne(node, theme);
    var list = node.querySelectorAll ? node.querySelectorAll('img[data-dark]') : [];
    for (var i = 0; i < list.length; i++) syncOne(list[i], theme);
  }
  if ('MutationObserver' in window) {
    observer = new MutationObserver(function (records) {
      var drift = false;
      for (var i = 0; i < records.length; i++) {
        var r = records[i];
        if (r.type === 'childList') {
          for (var j = 0; j < r.addedNodes.length; j++) handleAdded(r.addedNodes[j]);
        } else if (r.type === 'attributes' && r.target.tagName === 'IMG' && r.target.hasAttribute('data-dark')) {
          if (r.target.getAttribute('src') !== targetFor(r.target, current())) drift = true;
        }
      }
      if (drift) {
        clearTimeout(syncTimer);
        syncTimer = setTimeout(function () { swapImages(current()); }, 0);
      }
    });
    observer.observe(root, { childList: true, subtree: true, attributes: true, attributeFilter: ['src'] });
  }

  function bind() {
    apply(desiredTheme());
    var btns = document.querySelectorAll('[data-theme-toggle]');
    for (var i = 0; i < btns.length; i++) {
      (function (btn) {
        if (btn.__pmThemeBound) return;
        btn.__pmThemeBound = true;
        btn.addEventListener('click', function () {
          var next = current() === 'dark' ? 'light' : 'dark';
          try { localStorage.setItem(KEY, next); } catch (e) {}
          apply(next);
        });
      })(btns[i]);
    }
  }

  // 首屏同步确定主题（早于 body 与 CSS 绘制）
  apply(desiredTheme());

  if (mq) {
    var onSysChange = function () { if (!stored()) apply(systemTheme()); };
    if (mq.addEventListener) mq.addEventListener('change', onSysChange);
    else if (mq.addListener) mq.addListener(onSysChange);
  }
  // bfcache / 标签页恢复后强制重新对齐主题与图片，避免「亮色页面配暗图」
  window.addEventListener('pageshow', function () { apply(desiredTheme()); });
  window.addEventListener('storage', function (ev) {
    if (!ev.key || ev.key === KEY) apply(desiredTheme());
  });

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind);
  else bind();
})();
