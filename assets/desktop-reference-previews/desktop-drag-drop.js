/* Shared desktop shortcut drag/drop for browser previews.
 * Supports dragging an app from a launcher/window onto the desktop,
 * repositioning desktop shortcuts, and persisting the layout locally.
 * This is a web-preview feature; it does not claim native compositor support.
 */
(() => {
  'use strict';
  const zoneSelector = '.desktop, .workspace';
  const sourceSelector = '.shortcut, .deskicon, .app, .tile';
  const key = 'chimera.desktop.layout.v1:' + location.pathname;
  const zones = [...document.querySelectorAll(zoneSelector)];
  if (!zones.length) return;

  const readLayout = () => {
    try {
      const value = JSON.parse(localStorage.getItem(key) || '{"items":[]}');
      return value && Array.isArray(value.items) ? value.items : [];
    } catch (_) { return []; }
  };
  let layout = readLayout();
  const save = () => {
    try { localStorage.setItem(key, JSON.stringify({version:1,items:layout})); }
    catch (_) { /* Private browsing or quota restrictions: keep current session usable. */ }
  };
  const safeHref = value => {
    if (!value) return '';
    try {
      const url = new URL(value, location.href);
      return ['http:', 'https:'].includes(url.protocol) ? url.href : '';
    } catch (_) { return ''; }
  };
  const labelOf = el => (el.querySelector('small, span, b')?.textContent || el.textContent || 'App')
    .replace(/\s+/g, ' ').trim().slice(0, 64) || 'App';
  const descriptorOf = el => {
    const href = safeHref(el.getAttribute('href'));
    const win = el.getAttribute('data-window');
    const panel = el.getAttribute('data-panel');
    if (href) return {kind:'link', value:href, title:labelOf(el)};
    if (win && /^[a-zA-Z0-9_-]{1,48}$/.test(win)) return {kind:'window', value:win, title:labelOf(el)};
    if (panel && /^[a-zA-Z0-9_-]{1,48}$/.test(panel)) return {kind:'panel', value:panel, title:labelOf(el)};
    return null;
  };
  const iconFor = title => {
    const t = title.toLowerCase();
    if (/file|explorer/.test(t)) return '📁';
    if (/browser|web|firefox|chromium/.test(t)) return '🌐';
    if (/terminal|console|shell/.test(t)) return '⌨️';
    if (/setting|control/.test(t)) return '⚙️';
    if (/photo|wallpaper/.test(t)) return '🖼️';
    return '◆';
  };
  const makeShortcut = (item) => {
    const el = item.kind === 'link' ? document.createElement('a') : document.createElement('button');
    if (item.kind === 'link') {
      const href = safeHref(item.value);
      if (!href) return null;
      el.href = href;
    } else {
      el.type = 'button';
      el.dataset[item.kind === 'window' ? 'window' : 'panel'] = item.value;
    }
    el.className = 'desktop-dnd-shortcut';
    el.dataset.dndKey = item.id;
    el.style.position = 'absolute';
    el.style.left = Math.max(0, Number(item.x) || 0) + 'px';
    el.style.top = Math.max(0, Number(item.y) || 0) + 'px';
    el.setAttribute('aria-label', item.title);
    const glyph = document.createElement('span');
    glyph.className = 'desktop-dnd-glyph';
    glyph.setAttribute('aria-hidden', 'true');
    glyph.textContent = iconFor(item.title);
    const caption = document.createElement('span');
    caption.className = 'desktop-dnd-caption';
    caption.textContent = item.title;
    el.append(glyph, caption);
    return el;
  };
  const persistPosition = (id, x, y) => {
    const item = layout.find(entry => entry.id === id);
    if (item) { item.x = x; item.y = y; save(); }
  };
  const positionFor = (zone, event) => {
    const rect = zone.getBoundingClientRect();
    return {
      x: Math.max(0, Math.min(rect.width - 84, event.clientX - rect.left - 38)),
      y: Math.max(0, Math.min(rect.height - 92, event.clientY - rect.top - 20))
    };
  };

  let dragging = null;
  document.querySelectorAll(sourceSelector).forEach(el => {
    el.setAttribute('draggable', 'true');
    el.addEventListener('dragstart', event => {
      const descriptor = descriptorOf(el);
      if (!descriptor) { event.preventDefault(); return; }
      const inZone = el.closest(zoneSelector);
      dragging = {descriptor, existing: !!inZone, element: el};
      event.dataTransfer.effectAllowed = inZone ? 'move' : 'copy';
      event.dataTransfer.setData('text/plain', JSON.stringify(descriptor));
      el.classList.add('desktop-dnd-dragging');
    });
    el.addEventListener('dragend', () => {
      el.classList.remove('desktop-dnd-dragging');
      dragging = null;
    });
  });

  zones.forEach(zone => {
    zone.classList.add('desktop-dnd-zone');
    zone.addEventListener('dragover', event => {
      if (dragging) { event.preventDefault(); event.dataTransfer.dropEffect = dragging.existing ? 'move' : 'copy'; }
    });
    zone.addEventListener('drop', event => {
      if (!dragging) return;
      event.preventDefault();
      const pos = positionFor(zone, event);
      if (dragging.existing) {
        const el = dragging.element;
        const id = el.dataset.dndKey || ('moved-' + Math.abs(hash(labelOf(el) + (el.getAttribute('href') || ''))));
        el.dataset.dndKey = id;
        el.classList.add('desktop-dnd-positioned');
        el.style.position = 'absolute';
        el.style.left = pos.x + 'px';
        el.style.top = pos.y + 'px';
        let item = layout.find(entry => entry.id === id);
        if (!item) {
          const descriptor = descriptorOf(el);
          if (descriptor) { item = {...descriptor,id}; layout.push(item); }
        }
        if (item) { item.x = pos.x; item.y = pos.y; save(); }
      } else {
        const id = 'drop-' + Math.abs(hash(dragging.descriptor.kind + dragging.descriptor.value));
        const item = {...dragging.descriptor,id,x:pos.x,y:pos.y};
        const previous = layout.findIndex(entry => entry.id === id);
        if (previous >= 0) layout.splice(previous,1);
        layout.push(item);
        const shortcut = makeShortcut(item);
        if (shortcut) { zone.append(shortcut); save(); }
      }
      dragging = null;
    });
  });

  function hash(value) {
    let h = 2166136261;
    for (let i=0;i<value.length;i++) { h ^= value.charCodeAt(i); h = Math.imul(h,16777619); }
    return h | 0;
  }

  layout.forEach(item => {
    if (!item || !item.id || !['link','window','panel'].includes(item.kind)) return;
    const zone = zones[0];
    const shortcut = makeShortcut(item);
    if (shortcut) zone.append(shortcut);
  });
})();
