const fmtMoney = n => new Intl.NumberFormat("en-US", { style:"currency", currency:"USD", maximumFractionDigits:0 }).format(n);
const fmtInt = n => new Intl.NumberFormat("en-US").format(n);
const $ = id => document.getElementById(id);
const dataPath = "data/dashboard_data.json";

function svgNode(tag, attrs = {}, text = "") {
  const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k,v] of Object.entries(attrs)) node.setAttribute(k, v);
  if (text !== "") node.textContent = text;
  return node;
}

function drawBars(svg, rows, labelKey, valueKey, horizontal = false) {
  const W=1000,H=440,L=horizontal?190:72,R=24,T=22,B=horizontal?28:82;
  const values=rows.map(d=>Number(d[valueKey])); const min=Math.min(0,...values), max=Math.max(0,...values);
  const span=Math.max(1,max-min); const plotW=W-L-R, plotH=H-T-B;
  if(horizontal){
    const zeroX=L+(0-min)/span*plotW;
    svg.append(svgNode("line",{x1:zeroX,y1:T,x2:zeroX,y2:T+plotH,class:"axis"}));
    const step=plotH/rows.length;
    rows.forEach((d,i)=>{
      const y=T+i*step+step*.18, h=step*.62, v=Number(d[valueKey]);
      const width=Math.max(1,Math.abs(v)/span*plotW);
      const x=v>=0?zeroX:zeroX-width;
      svg.append(svgNode("text",{x:L-10,y:y+h*.75,"text-anchor":"end",class:"label"},String(d[labelKey])));
      const bar=svgNode("rect",{x,y,width,height:h,rx:3,class:`bar${v<0?" loss":""}`});
      bar.append(svgNode("title",{},`${d[labelKey]}: ${fmtMoney(v)}`));svg.append(bar);
    });
    for(let i=0;i<=5;i++){
      const val=min+(max-min)*i/5,x=L+plotW*i/5;
      svg.append(svgNode("line",{x1:x,y1:T,x2:x,y2:T+plotH,class:"axis"}));
      svg.append(svgNode("text",{x,y:H-B+19,"text-anchor":"middle",class:"tick"},fmtMoney(val)));
    }
  } else {
    const zeroY=T+(max/span)*plotH;
    svg.append(svgNode("line",{x1:L,y1:zeroY,x2:W-R,y2:zeroY,class:"axis"}));
    const step=plotW/rows.length, baseline=T+(max/span)*plotH;
    rows.forEach((d,i)=>{
      const v=Number(d[valueKey]), h=Math.max(1,Math.abs(v)/span*plotH), x=L+i*step+step*.18, w=step*.64;
      const y=v>=0?baseline-h:baseline;
      const bar=svgNode("rect",{x,y,width:w,height:h,rx:3,class:`bar${v<0?" loss":""}`});
      bar.append(svgNode("title",{},`${d[labelKey]}: ${fmtMoney(v)}`));svg.append(bar);
      const tx=x+w/2, ty=H-B+18;
      svg.append(svgNode("text",{x:tx,y:ty,"text-anchor":"end",transform:`rotate(-35 ${tx} ${ty})`,class:"label"},String(d[labelKey])));
    });
  }
  const ticks=5;
  for(let i=0;i<=ticks;i++){
    const val=min+(max-min)*i/ticks, y=T+plotH*(ticks-i)/ticks;
    svg.append(svgNode("line",{x1:L,y1:y,x2:W-R,y2:y,class:"axis"}));
    svg.append(svgNode("text",{x:L-10,y:y+4,"text-anchor":"end",class:"tick"},fmtMoney(val)));
  }
}

function drawLine(svg, rows) {
  const W=1000,H=440,L=72,R=24,T=22,B=78, values=rows.map(x=>Number(x.Sales));
  const max=Math.max(...values)*1.08, plotW=W-L-R, plotH=H-T-B;
  for(let i=0;i<=4;i++){
    const val=max*i/4,y=T+plotH*(4-i)/4;
    svg.append(svgNode("line",{x1:L,y1:y,x2:W-R,y2:y,class:"axis"}));
    svg.append(svgNode("text",{x:L-10,y:y+4,"text-anchor":"end",class:"tick"},fmtMoney(val)));
  }
  const points=rows.map((d,i)=>[L+(rows.length===1?0:i*plotW/(rows.length-1)),T+plotH*(1-Number(d.Sales)/max)]);
  svg.append(svgNode("polyline",{points:points.map(p=>p.join(",")).join(" "),class:"line"}));
  points.forEach((p,i)=>{const c=svgNode("circle",{cx:p[0],cy:p[1],r:3.5,class:"point"});c.append(svgNode("title",{},`${rows[i].Month}: ${fmtMoney(rows[i].Sales)}`));svg.append(c);if(i%6===0||i===points.length-1)svg.append(svgNode("text",{x:p[0],y:H-B+20,"text-anchor":"middle",class:"label"},rows[i].Month));});
}

function render(data) {
  $("period").textContent=`${data.date_min} to ${data.date_max} · ${fmtInt(data.rows_cleaned)} product lines`;
  $("sales").textContent=fmtMoney(data.total_sales);$("profit").textContent=fmtMoney(data.total_profit);
  $("margin").textContent=`${(data.profit_margin*100).toFixed(1)}%`;
  $("orders").textContent=fmtInt(data.distinct_orders);$("aov").textContent=fmtMoney(data.average_order_value);
  const views={
    monthly:{title:"Monthly sales",note:"Sales across the full sample period",draw:s=>drawLine(s,data.monthly)},
    "region-profit":{title:"Profit by region",note:"Total profit by sales region",draw:s=>drawBars(s,data.region,"Region","Profit")},
    "region-sales":{title:"Sales by region",note:"Total sales by sales region",draw:s=>drawBars(s,data.region,"Region","Sales")},
    "category-profit":{title:"Profit by category",note:"Total profit by product category",draw:s=>drawBars(s,data.category,"Category","Profit")},
    "discount-profit":{title:"Profit by discount band",note:"Negative values indicate aggregate losses",draw:s=>drawBars(s,data.discount_band,"Discount Band","Profit")},
    "subcategory-profit":{title:"Profit by sub-category",note:"Loss-making groups are shown in red",draw:s=>drawBars(s,data.subcategory,"Sub-Category","Profit",true)},
  };
  function paint(){const view=views[$("view").value], svg=svgNode("svg",{viewBox:"0 0 1000 440",role:"img","aria-label":view.title});$("chart-title").textContent=view.title;$("chart-note").textContent=view.note;$("chart").replaceChildren(svg);view.draw(svg);}
  $("view").addEventListener("change",paint);paint();
}

fetch(dataPath).then(r=>{if(!r.ok)throw new Error("Could not load dashboard data");return r.json();}).then(render).catch(e=>{document.querySelector("main").insertAdjacentHTML("beforeend",`<p class="error">${e.message}. Serve this folder over HTTP (see README).</p>`);});
