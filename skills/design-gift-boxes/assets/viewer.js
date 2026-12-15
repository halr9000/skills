function showModel(){
 if(window.modelCanvas){stage.replaceChildren(window.modelCanvas);caption.textContent=window.orbitHelp;return}
 const canvas=document.createElement('canvas'),gl=canvas.getContext('webgl',{antialias:true})
 if(!gl){caption.textContent='3D needs WebGL. Choose a render below.';return}
 window.modelCanvas=canvas
 window.orbitHelp='Drag or use the arrow keys to rotate. Double-click or press Home to reset.'
 canvas.tabIndex=0;canvas.setAttribute('aria-label','Rotate model')
 stage.replaceChildren(canvas);caption.textContent=window.orbitHelp
 canvas.width=1400;canvas.height=1267
 const bytes=Uint8Array.from(atob(document.querySelector('#mesh').textContent),c=>c.charCodeAt(0))
 const v=new DataView(bytes.buffer),count=v.getUint32(80,true)*3,points=new Float32Array(count*9)
 const low=[Infinity,Infinity,Infinity],high=low.map(x=>-x)
 for(let i=0;i<count;i++){
  const a=84+Math.floor(i/3)*50,k=i*9,color=v.getUint16(a+48,true)
  for(let j=0;j<3;j++){
   const x=v.getFloat32(a+12+(i%3)*12+j*4,true)
   points[k+j]=x;low[j]=Math.min(low[j],x);high[j]=Math.max(high[j],x)
   points[k+3+j]=v.getFloat32(a+j*4,true)
   points[k+6+j]=color&32768?((color>>(10-5*j))&31)/31:[.8,.65,.55][j]
  }
 }
 let radius=0
 for(let i=0;i<points.length;i+=9){
  for(let j=0;j<3;j++)points[i+j]-=(low[j]+high[j])/2
  radius=Math.max(radius,Math.hypot(points[i],points[i+1],points[i+2]))
 }
 const prog=gl.createProgram()
 function shader(type,src){let s=gl.createShader(type);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));gl.attachShader(prog,s)}
 shader(gl.VERTEX_SHADER,`attribute vec3 p,n,c;uniform vec3 view;varying vec3 rgb;
 vec3 turn(vec3 a){
 float u=cos(view.x),v=sin(view.x),s=sin(view.y),t=cos(view.y);
 float y=v*a.x+u*a.y;
 return vec3(u*a.x-v*a.y,s*y+t*a.z,t*y-s*a.z);}
 void main(){gl_Position=vec4(turn(p)*vec3(.905,1.,1.)*view.z,1.);
 rgb=c*(.63+.42*max(0.,dot(normalize(turn(n)),normalize(vec3(-.5,.8,-.65)))));}`)
 shader(gl.FRAGMENT_SHADER,'precision mediump float;varying vec3 rgb;void main(){gl_FragColor=vec4(rgb,1.);}')
 gl.linkProgram(prog);gl.useProgram(prog)
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,points,gl.STATIC_DRAW)
 ;['p','n','c'].forEach((name,i)=>{const a=gl.getAttribLocation(prog,name);gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,3,gl.FLOAT,false,36,i*12)})
 gl.enable(gl.DEPTH_TEST);gl.viewport(0,0,canvas.width,canvas.height)
 let x,y
 function draw(){gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);gl.uniform3f(gl.getUniformLocation(prog,'view'),x,y,.98/radius);gl.drawArrays(gl.TRIANGLES,0,count)}
 function reset(){x=.26;y=.32;draw()}
 canvas.onpointerdown=e=>canvas.setPointerCapture(e.pointerId)
 canvas.onpointermove=e=>{if(canvas.hasPointerCapture(e.pointerId)){x+=e.movementX*.012;y+=e.movementY*.012;draw()}}
 canvas.ondblclick=reset
 canvas.onkeydown=e=>{if(e.key==='Home'){e.preventDefault();reset()}else if(e.key.startsWith('Arrow')){e.preventDefault();x+=({ArrowRight:.2,ArrowLeft:-.2}[e.key]||0);y+=({ArrowDown:.2,ArrowUp:-.2}[e.key]||0);draw()}}
 reset()
}
