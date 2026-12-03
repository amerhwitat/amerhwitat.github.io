/* Shared opt-in desktop gadgets for FreeWin11, Aurora Glass and Marine. */
(() => {
  "use strict";
  const page=document.documentElement.dataset.webuiDesktop||"desktop";
  const style=document.createElement("style");
  style.textContent=`
    .webui-live-gadgets{position:fixed;z-index:24;right:18px;top:88px;width:min(270px,calc(100vw - 28px));display:grid;gap:8px;pointer-events:auto}
    .webui-live-gadget{border:1px solid #ffffff55;border-radius:15px;padding:11px 13px;background:rgba(8,28,48,.78);color:#f3fbff;backdrop-filter:blur(18px);box-shadow:0 8px 28px #001a2d33;font:12px/1.4 system-ui,sans-serif}
    .webui-live-gadget strong{display:block;font-size:11px;letter-spacing:.08em;text-transform:uppercase;opacity:.78;margin-bottom:4px}
    .webui-live-gadget button{margin-top:7px;border:1px solid #ffffff66;border-radius:9px;background:#ffffff20;color:inherit;padding:6px 9px;cursor:pointer}
    .webui-live-gadget button:focus-visible{outline:2px solid currentColor;outline-offset:2px}
    @media(max-width:600px){.webui-live-gadgets{right:8px;top:72px;width:185px}.webui-live-gadget{padding:8px}}
    @media(prefers-reduced-motion:reduce){.webui-live-gadget{transition:none}}
  `;
  document.head.append(style);
  const make=(name,value)=>{const box=document.createElement("section");box.className="webui-live-gadget";const title=document.createElement("strong");title.textContent=name;const detail=document.createElement("div");detail.textContent=value;box.append(title,detail);return {box,detail};};
  const host=document.createElement("aside");host.className="webui-live-gadgets";host.setAttribute("aria-label","Desktop live gadgets");
  const clock=make("Local time","--:--:--");
  const weather=make("Weather","Location is not shared");
  const place=make("Location","Not shared");
  const button=document.createElement("button");button.type="button";button.textContent="Use my location";
  button.addEventListener("click",()=>{
    if(!navigator.geolocation){weather.detail.textContent="Geolocation unavailable";return;}
    weather.detail.textContent="Waiting for browser permission…";
    navigator.geolocation.getCurrentPosition(async pos=>{
      const lat=pos.coords.latitude,lon=pos.coords.longitude;
      place.detail.textContent=lat.toFixed(2)+", "+lon.toFixed(2)+" · browser permission";
      try{
        const url="https://api.open-meteo.com/v1/forecast?latitude="+encodeURIComponent(lat)+"&longitude="+encodeURIComponent(lon)+"&current=temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m&timezone=auto";
        const response=await fetch(url);if(!response.ok)throw new Error("HTTP "+response.status);
        const current=(await response.json()).current;
        weather.detail.textContent=current.temperature_2m+"°C · feels "+current.apparent_temperature+"°C · humidity "+current.relative_humidity_2m+"% · wind "+current.wind_speed_10m+" km/h";
      }catch(error){weather.detail.textContent="Forecast unavailable: "+error.message;}
    },error=>weather.detail.textContent="Location unavailable: "+error.message,{maximumAge:300000,timeout:10000});
  });
  weather.box.append(button);host.append(clock.box,weather.box,place.box);
  const mount=()=>{
    if(page==="freewin11"){const target=document.querySelector(".widgets");if(target){target.append(weather.box,place.box);}}
    else if(page==="octavian-marine"){const target=document.querySelector(".workspace");if(target)target.append(host);}
    else {const target=document.querySelector(".desktop");if(target)target.append(host);}
  };
  const tick=()=>{clock.detail.textContent=new Intl.DateTimeFormat(undefined,{dateStyle:"medium",timeStyle:"medium"}).format(new Date());};
  tick();setInterval(tick,1000);
  mount();
  const clockNode=document.getElementById("clock")||document.getElementById("time");
  if(clockNode){const update=()=>{clockNode.textContent=new Intl.DateTimeFormat(undefined,{hour:"2-digit",minute:"2-digit"}).format(new Date());};update();setInterval(update,30000);}
})();
