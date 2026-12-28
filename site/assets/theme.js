/* 官网亮暗色主题切换。
   在 <head> 里同步执行，先于首屏渲染设置 data-theme，避免暗色下闪白。
   手动选择记在 localStorage['pm-theme']；从未手动选过时跟随系统 prefers-color-scheme。 */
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
  function apply(theme) {
    root.setAttribute('data-theme', theme);
    root.style.colorScheme = theme;
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', theme === 'dark' ? '#0b1120' : '#f3f5f8');
    var btns = document.querySelectorAll('[data-theme-toggle]');
    for (var i = 0; i < btns.length; i++) {
      btns[i].setAttribute('aria-pressed', theme === 'dark' ? 'true' : 'false');
    }
  }
  function bind() {
    apply(stored() || systemTheme());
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

  apply(stored() || systemTheme());
  if (mq) {
    var onSysChange = function () { if (!stored()) apply(systemTheme()); };
    if (mq.addEventListener) mq.addEventListener('change', onSysChange);
    else if (mq.addListener) mq.addListener(onSysChange);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind);
  else bind();
})();
