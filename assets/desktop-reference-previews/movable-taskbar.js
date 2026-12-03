/* Original, accessible taskbar/dock placement control for desktop previews. */
(() => {
  "use strict";
  const candidates = [
    document.querySelector(".taskbar-wrap"),
    document.querySelector(".taskbar"),
    document.querySelector(".dockwrap")
  ].filter(Boolean);
  const bar = candidates[0];
  if (!bar || bar.dataset.mobilityReady === "true") return;
  const inner = bar.matches(".taskbar") ? bar : (bar.querySelector(".taskbar,.dock") || bar);
  bar.dataset.mobilityReady = "true";
  const grip = document.createElement("button");
  grip.type = "button";
  grip.className = "webui-taskbar-grip";
  grip.textContent = "⠿";
  grip.title = "Drag to move; click to flip horizontal/vertical";
  grip.setAttribute("aria-label", "Move taskbar or flip its orientation");
  inner.prepend(grip);
  const style = document.createElement("style");
  style.textContent = `
    .webui-taskbar-grip{flex:0 0 24px;width:24px;height:30px;padding:0;display:grid;place-items:center;
      border:1px solid currentColor;border-radius:7px;background:#ffffff20;color:inherit;cursor:grab;
      touch-action:none;font:700 18px/1 system-ui;opacity:.8}
    .webui-taskbar-grip:active{cursor:grabbing;opacity:1}
    .webui-taskbar-vertical{left:0!important;top:60px!important;right:auto!important;bottom:auto!important;
      transform:none!important;width:58px!important;height:auto!important;min-height:220px}
    .webui-taskbar-vertical.taskbar{display:flex!important;flex-direction:column!important;align-items:stretch!important;
      justify-content:flex-start!important;gap:6px!important;padding:8px 6px!important}
    .webui-taskbar-vertical .taskbar{width:100%!important;max-width:none!important;min-height:0!important;
      height:auto!important;display:flex!important;flex-direction:column!important;align-items:stretch!important;
      justify-content:flex-start!important;gap:6px!important;padding:0!important;border:0!important;box-shadow:none!important}
    .webui-taskbar-vertical .dock{display:flex!important;flex-direction:column!important;align-items:stretch!important;gap:8px!important}
    .webui-taskbar-vertical .taskbar-wrap{width:58px!important}
    .webui-taskbar-vertical #tasks,.webui-taskbar-vertical .tasks{display:flex;flex-direction:column;overflow:auto}
    .webui-taskbar-vertical #status,.webui-taskbar-vertical .tray{display:none!important}
    .webui-taskbar-vertical .webui-taskbar-grip{align-self:center}
  `;
  document.head.append(style);
  const key = "webui.taskbar.placement.v1:" + location.pathname;
  let placement;
  try { placement = JSON.parse(localStorage.getItem(key) || "null"); } catch (_) {}
  if (!placement || !["horizontal","vertical"].includes(placement.orientation)) {
    placement = {orientation:getComputedStyle(inner).flexDirection === "column" ? "vertical" : "horizontal",x:null,y:null};
  }
  const persist = () => { try { localStorage.setItem(key,JSON.stringify(placement)); } catch (_) {} };
  const apply = () => {
    const vertical = placement.orientation === "vertical";
    bar.classList.toggle("webui-taskbar-vertical",vertical);
    inner.style.flexDirection = vertical ? "column" : "row";
    if (vertical) { bar.style.width = "58px"; bar.style.height = "auto"; }
    else { bar.style.width = ""; bar.style.height = ""; }
    if (Number.isFinite(placement.x) && Number.isFinite(placement.y)) {
      const r = bar.getBoundingClientRect();
      placement.x = Math.max(0,Math.min(Math.max(0,innerWidth-r.width),placement.x));
      placement.y = Math.max(0,Math.min(Math.max(0,innerHeight-r.height),placement.y));
      Object.assign(bar.style,{position:"fixed",left:placement.x+"px",top:placement.y+"px",right:"auto",bottom:"auto",transform:"none"});
    } else {
      ["left","top","right","bottom","transform","position"].forEach(k=>bar.style.removeProperty(k));
    }
    persist();
  };
  apply();
  let drag = null, suppressClick = false;
  grip.addEventListener("pointerdown",e=>{
    if(e.button!==0)return;
    const r=bar.getBoundingClientRect();
    drag={id:e.pointerId,dx:e.clientX-r.left,dy:e.clientY-r.top,moved:false};
    grip.setPointerCapture(e.pointerId);e.preventDefault();
  });
  grip.addEventListener("pointermove",e=>{
    if(!drag||drag.id!==e.pointerId)return;
    if(Math.abs(e.movementX)+Math.abs(e.movementY)>1)drag.moved=true;
    if(!drag.moved)return;
    placement.x=e.clientX-drag.dx;placement.y=e.clientY-drag.dy;apply();
  });
  const finish=e=>{if(!drag||drag.id!==e.pointerId)return;suppressClick=drag.moved;drag=null;persist();};
  grip.addEventListener("pointerup",finish);grip.addEventListener("pointercancel",finish);
  grip.addEventListener("click",e=>{
    e.preventDefault();if(suppressClick){suppressClick=false;return;}
    placement.orientation=placement.orientation==="horizontal"?"vertical":"horizontal";
    apply();
    grip.title="Drag to move; click to flip ("+placement.orientation+")";
  });
  addEventListener("resize",apply);
})();