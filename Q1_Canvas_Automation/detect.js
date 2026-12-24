async ({transition, budget}) => {
  const c=document.querySelector('canvas'), ctx=c.getContext('2d');
  const end=performance.now()+budget;
  let lastGrey=null, frames=0;
  while(performance.now()<end){
    await new Promise(requestAnimationFrame); frames++;
    const {data}=ctx.getImageData(0,0,c.width,c.height);
    let grayPixels=0;
    let sx=0,sy=0,n=0;
    for(let y=0;y<c.height;y+=2) for(let x=0;x<c.width;x+=2){
      const i=(y*c.width+x)*4,r=data[i],g=data[i+1],b=data[i+2];
      if(Math.abs(r-144)<3 && Math.abs(g-144)<3 && Math.abs(b-144)<3) grayPixels++;
      if(Math.abs(r-34)<3 && Math.abs(g-204)<3 && Math.abs(b-136)<3){sx+=x;sy+=y;n++}
    }
    if(grayPixels>100 && n<=100) lastGrey=performance.now();
    if(n>100 && (lastGrey!==null || !transition)){
      const rect=c.getBoundingClientRect();
      return {x:rect.left+(sx/n+.5)*rect.width/c.width,y:rect.top+(sy/n+.5)*rect.height/c.height,
              lastGrey, activePixels:n, sequence:current.sequence, symbol:current.symbol, frames,validated:performance.now()};
    }
  }
  throw Error('Canvas transition deadline expired');
}
