const canvas = document.querySelector('canvas');
const ctx = canvas.getContext('2d', {willReadFrequently:true});
const params = new URLSearchParams(location.search);
const controls = new URLSearchParams();
for (const name of ['loading_ms','active_ms','layout','seed']) {
  if (!params.has(name)) continue;
  controls.set(name, params.get(name));
  const input = document.forms[0].elements.namedItem(name);
  if (input) input.value = params.get(name);
}
const socket = new WebSocket('ws://' + location.host + '/stream' + (controls.size ? '?' + controls : ''));
let latest, current, last = 0, paused = false, accepted = 0, start, downX, armed;
const eventLog = [];
function record(event, data={}) {
  eventLog.unshift({event, time:performance.now(), ...data});
  eventLog.length = Math.min(eventLog.length, 24);
  events.textContent = eventLog.map(item=>JSON.stringify(item)).join('\n');
}
function paint(frame) {
  current = frame;
  ctx.fillStyle='#162735'; ctx.fillRect(0,0,740,280);
  ctx.strokeStyle='#304655';
  for(let x=0;x<740;x+=74) ctx.strokeRect(x,0,74,280);
  for(let y=0;y<280;y+=56) ctx.strokeRect(0,y,740,56);
  symbolValue.textContent = frame?.symbol ?? '-';
  priceValue.textContent = frame ? '$' + frame.price.toFixed(2) : '-';
  frameValue.textContent = frame?.sequence ?? '-';
  balanceValue.textContent = frame ? frame.balance.toLocaleString('en-US') : '-';
  if (!frame) return;
  ctx.fillStyle = frame.state==='active'?'#22cc88':'#909090';
  ctx.fillRect(frame.x,frame.y,72,42);
  ctx.fillStyle='#10272a'; ctx.font='bold 12px system-ui';
  ctx.fillText(frame.state.toUpperCase(),frame.x+6,frame.y+25);
  ctx.fillStyle='#e3edf2'; ctx.font='17px system-ui';
  ctx.fillText(frame.symbol+' / USD',18,26);

}
socket.onopen=()=>{connection.textContent='Connected';connection.dataset.online='true';record('connected')};
socket.onclose=()=>{connection.textContent='Disconnected';latest=null;paint(null);connection.dataset.online='false';record('disconnected');error.textContent='Stream closed. Check the simulation controls and reconnect using Apply controls.'};
socket.onmessage=({data})=>{
  try {
    const f=JSON.parse(data);
    if(!Number.isSafeInteger(f.sequence)||f.sequence<=last) throw Error('Stale sequence');

    if(!Number.isFinite(f.price)||f.price<=0||!Number.isSafeInteger(f.balance)||f.balance<0||!['active','loading'].includes(f.state)||
      !Number.isInteger(f.x)||f.x<0||f.x>668||!Number.isInteger(f.y)||f.y<0||f.y>238)
      throw Error('Invalid market update');
    latest=f;last=f.sequence; error.textContent=''; if(!paused) paint(f);
    if(!paused && f.state==='active' && location.search==='?drift'){
      let steps=12;
      function move(){
        if(paused || current?.sequence!==f.sequence || !steps--) return;
        paint({...f,x:f.x+steps*5});
        requestAnimationFrame(move);
      }
      requestAnimationFrame(move);
    }
  } catch(e){error.textContent=e.message;record('rejected',{reason:e.message})}
};
pause.onclick=()=>{paused=!paused;if(!paused) paint(latest);pause.setAttribute('aria-pressed',String(paused));record(paused?'paused':'resumed');pause.textContent=paused?'Resume display':'Pause display'};
function hit(e){
  const r=canvas.getBoundingClientRect(), x=(e.clientX-r.left)*740/r.width,y=(e.clientY-r.top)*280/r.height;
  return !paused && current?.state==='active' && x>=current.x && x<current.x+72 && y>=current.y && y<current.y+42;
}
canvas.onpointermove=e=>record(e.buttons?'drag':'hover',{x:e.clientX,y:e.clientY});
canvas.onpointerdown=e=>{start=hit(e)?current.sequence:null;downX=e.clientX;record('down',{x:e.clientX,y:e.clientY})};
canvas.onpointerup=e=>{if(e.clientX-downX===15 && hit(e)) armed=start;record('up',{x:e.clientX,y:e.clientY})};
canvas.onclick=e=>{if(e.clientX===downX && hit(e)&&armed===current.sequence&&start===armed&&accepted!==start){accepted=start;record('accepted',{sequence:start,symbol:current.symbol,scenario:location.hash.slice(1)})} record('click',{x:e.clientX,y:e.clientY})};
