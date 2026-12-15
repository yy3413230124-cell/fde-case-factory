// 交接实验｜另存为 shift-check.mjs 后运行 node shift-check.mjs。数据、岗位与阈值仅供演练。
// 内含原项目的完整业务规则和样本，无须联网。只在当前目录生成两份表格。
const samples={
 "A-01": [
  1.5,
  [
   1.36,
   1.43,
   1.47,
   1.49,
   1.41,
   1.54,
   1.44,
   1.55,
   1.52,
   1.56,
   1.53,
   1.5
  ],
  42.6,
  63,
  30
 ],
 "A-02": [
  4.2,
  [
   4.38,
   3.9,
   4.28,
   4.09,
   4.29,
   3.75,
   3.89,
   3.93,
   4.25,
   4.16,
   3.76,
   4.2
  ],
  62.7,
  85,
  9
 ],
 "A-03": [
  7.8,
  [
   2.1,
   2.62,
   3.14,
   3.65,
   4.17,
   4.69,
   5.21,
   5.73,
   6.25,
   6.76,
   7.28,
   7.8
  ],
  44.2,
  0,
  21
 ],
 "A-04": [
  1.9,
  [
   1.87,
   1.78,
   1.88,
   1.76,
   1.7,
   1.77,
   1.76,
   1.76,
   1.95,
   1.73,
   1.97,
   1.9
  ],
  49.3,
  63,
  23
 ],
 "A-05": [
  1.3,
  [
   1.37,
   1.19,
   1.2,
   1.36,
   1.31,
   1.15,
   1.33,
   1.31,
   1.39,
   1.27,
   1.2,
   1.3
  ],
  52.5,
  70,
  17
 ],
 "A-06": [
  1.6,
  [
   1.41,
   1.51,
   1.53,
   1.66,
   1.69,
   1.7,
   1.43,
   1.46,
   1.43,
   1.46,
   1.54,
   1.6
  ],
  48.1,
  62,
  20
 ],
 "B-01": [
  2.9,
  [
   2.69,
   2.95,
   3.12,
   3.06,
   2.79,
   2.78,
   2.81,
   2.72,
   2.57,
   2.94,
   2.88,
   2.9
  ],
  44.0,
  68,
  31
 ],
 "B-02": [
  1.9,
  [
   1.79,
   1.99,
   1.79,
   1.7,
   1.84,
   1.77,
   1.68,
   1.8,
   1.72,
   1.99,
   1.98,
   1.9
  ],
  48.8,
  68,
  27
 ],
 "B-03": [
  6.1,
  [
   2.1,
   2.46,
   2.83,
   3.19,
   3.55,
   3.92,
   4.28,
   4.65,
   5.01,
   5.37,
   5.74,
   6.1
  ],
  52.4,
  0,
  30
 ],
 "B-04": [
  2.7,
  [
   2.69,
   2.65,
   2.87,
   2.91,
   2.89,
   2.87,
   2.87,
   2.84,
   2.46,
   2.41,
   2.91,
   2.7
  ],
  51.1,
  69,
  22
 ],
 "B-05": [
  46.5,
  [
   45.1,
   42.24,
   43.77,
   46.65,
   45.67,
   47.52,
   43.33,
   48.14,
   44.57,
   43.61,
   46.04,
   46.5
  ],
  47.2,
  66,
  16
 ],
 "B-06": [
  2.5,
  [
   2.68,
   2.22,
   2.22,
   2.35,
   2.3,
   2.63,
   2.39,
   2.28,
   2.48,
   2.39,
   2.68,
   2.5
  ],
  61.0,
  73,
  11
 ],
 "C-01": [
  2.2,
  [
   2.14,
   2.27,
   2.1,
   2.07,
   2.08,
   1.98,
   2.25,
   2.29,
   2.02,
   2.04,
   2.21,
   2.2
  ],
  48.0,
  71,
  31
 ],
 "C-02": [
  5.6,
  [
   2.1,
   2.42,
   2.74,
   3.05,
   3.37,
   3.69,
   4.01,
   4.33,
   4.65,
   4.96,
   5.28,
   5.6
  ],
  53.2,
  0,
  15
 ],
 "C-03": [
  2.9,
  [
   3.0,
   2.75,
   3.1,
   2.72,
   2.87,
   2.84,
   3.12,
   2.74,
   3.09,
   3.1,
   2.9,
   2.9
  ],
  43.9,
  68,
  29
 ],
 "C-04": [
  1.4,
  [
   1.41,
   1.38,
   1.38,
   1.31,
   1.3,
   1.41,
   1.41,
   1.41,
   1.24,
   1.45,
   1.27,
   1.4
  ],
  56.4,
  77,
  12
 ],
 "C-05": [
  0.31,
  [
   0.3,
   0.28,
   0.3,
   0.3,
   0.29,
   0.33,
   0.33,
   0.28,
   0.33,
   0.31,
   0.33,
   0.31
  ],
  42.5,
  0,
  16
 ],
 "C-06": [
  2.3,
  [
   2.31,
   2.28,
   2.14,
   2.04,
   2.38,
   2.39,
   2.12,
   2.46,
   2.41,
   2.04,
   2.3,
   2.3
  ],
  43.8,
  70,
  21
 ]
};
export const roles = {
  supervisor: "生产主管",
  engineer: "维修工程师",
  leader: "A 线班组长",
};
export const lines = {
  A: "轴承套圈精加工",
  B: "液压阀体加工",
  C: "传动轴加工",
};
export const actions = {
  create: "登记报修",
  take: "接单维修",
  test: "提交复测",
  reject: "退回维修",
  approve: "验收通过",
  reset: "重置演练",
};
export const names = [
  "数控车床",
  "精密加工中心",
  "外圆磨床",
  "超声波清洗机",
  "在线检测站",
  "自动上下料工位",
];
const models = ["CNC-240", "VMC-850", "MG-320", "UW-600", "QX-08", "RB-12"];
const fail = (status, msg) => {
  throw Object.assign(new Error(msg), { status });
};
const initial = {
  "A-02": "预警",
  "A-03": "故障",
  "B-03": "维修",
  "B-05": "预警",
  "C-02": "待验收",
  "C-05": "故障",
};
export function seed() {
  const devices = Object.entries(samples).map(
    ([id, [value, trend, temp, load, days]]) => {
      let i = +id.at(-1) - 1;
      const [metric, unit, low, high] =
        id === "C-05"
          ? ["供气压力", "MPa", 0.45, 0.7]
          : id === "B-05"
            ? ["检测节拍", "s", 0, 48]
            : ["振动速度", "mm/s", 0, 4.5];
      return {
        id,
        i,
        line: id[0],
        name: id === "C-05" ? "气密检测站" : names[i],
        model: models[i],
        metric,
        unit,
        low,
        high,
        value,
        trend: [...trend],
        temp,
        load,
        days,
        status: initial[id] || "运行",
        rev: 1,
        updated: false,
      };
    },
  );
  const tickets = ["A-03", "C-05", "B-03", "C-02"].map((id, i) => {
    const title = [
      "主轴振动超过停机阈值",
      "气密检测站供气压力不足",
      "磨床导轨润滑供油异常",
      "加工中心主轴轴承复测验收",
    ][i];
    const note = [
      "磨削时振动升至 7.8 mm/s，已暂停加工。",
      "压力降至 0.31 MPa，检测暂停。",
      "导轨异响，设备暂停。",
      "主轴振动偏高，安排复测。",
    ][i];
    const history = [
      { action: "create", role: "supervisor", note, time: "09:20" },
    ];
    if (i > 1)
      history.push({
        action: "take",
        role: "engineer",
        note: "已接单，开始检查。",
        time: "09:25",
      });
    if (i === 3)
      history.push({
        action: "test",
        role: "engineer",
        note: "主轴轴承更换后已复测。",
        time: "10:10",
        value: 2.8,
        minutes: 45,
      });
    return {
      id,
      no: "WX-000" + (i + 1),
      title,
      status: ["待处理", "待处理", "维修中", "待验收"][i],
      history,
      level: i < 2 ? "紧急" : "一般",
      candidate: i === 3 ? 2.8 : null,
    };
  });
  return {
    epoch: crypto.randomUUID(),
    devices,
    tickets,
    receipts: [],
    events: [],
  };
}
export const visible = (id, role) => role !== "leader" || id.startsWith("A-");
export const openFor = (s, id) =>
  s.tickets.find((t) => t.id === id && t.status !== "已关闭");
export function view(s, role) {
  if (!Object.hasOwn(roles, role)) fail(403, "未识别的岗位");
  const only = (items) => items.filter((d) => visible(d.id, role));
  return {
    role,
    epoch: s.epoch,
    devices: only(s.devices),
    tickets: only(s.tickets),
    events: only(s.events),
  };
}
function text(v, len = 4, max = 300) {
  if (typeof v !== "string" || v.trim().length < len || v.trim().length > max)
    fail(422, "请填写 " + len + " 至 " + max + " 个字符。");
  return v.trim();
}
export function apply(original, m) {
  if (!m || typeof m !== "object") fail(400, "请求格式有误");
  const { action, role, epoch, key, id } = m;
  if (!Object.hasOwn(roles, role)) fail(403, "未识别的岗位");
  if (epoch !== original.epoch) fail(409, "演练已重置，请刷新页面。");
  if (typeof key !== "string" || !/^[-a-zA-Z0-9]{8,80}$/.test(key))
    fail(400, "缺少有效操作编号");
  if (!Object.hasOwn(actions, action)) fail(400, "未知操作");
  const payload = JSON.stringify(
    Object.keys(m)
      .sort()
      .map((k) => [k, m[k]]),
  );
  const receipt = original.receipts.find((x) => x.key === key);
  if (receipt) {
    if (receipt.payload !== payload) fail(409, "同一操作编号不能更改内容。");
    return { state: original, replayed: true };
  }
  if (action === "reset") {
    if (role !== "supervisor") fail(403, "仅生产主管可重置演练。");
    return { state: seed(), replayed: false };
  }
  const s = structuredClone(original),
    d = s.devices.find((x) => x.id === id);
  if (!d || !visible(d.id, role)) fail(403, "设备不在当前岗位范围。");
  if (["take", "test"].includes(action) && role !== "engineer")
    fail(403, "请由维修工程师操作。");
  if (["approve", "reject"].includes(action) && role === "engineer")
    fail(403, "请由生产侧验收。");
  if (m.rev !== d.rev) fail(409, "设备记录已变更，请刷新后核对。");
  let t = openFor(s, id);
  let event = { action, role, submittedAt: new Date().toISOString(), note: "" };
  if (action === "create") {
    if (t) fail(409, "该设备已有未关闭工单。");
    let title = text(m.title, 4, 60);
    event.note = text(m.note, 8);
    if (!["紧急", "一般"].includes(m.level)) fail(422, "请选择紧急程度。");
    t = {
      id,
      no: "WX-" + String(s.tickets.length + 1).padStart(4, "0"),
      title,
      history: [],
      candidate: null,
      level: m.level,
      status: "待处理",
    };
    s.tickets.unshift(t);
    if (d.status === "运行") d.status = "预警";
  } else {
    if (
      !t ||
      t.no !== m.no ||
      t.status !==
        { take: "待处理", test: "维修中", reject: "待验收", approve: "待验收" }[
          action
        ]
    )
      fail(409, "工单或状态已变化，请核对。");
    if (action === "take") {
      event.note = "工程师接单，等待维修记录。";
      t.status = "维修中";
      d.status = "维修";
    }
    if (action === "test") {
      if (!Number.isFinite(m.value) || m.value < d.low || m.value > d.high)
        fail(
          422,
          "复测值须在 " +
            d.low +
            "–" +
            d.high +
            " " +
            d.unit +
            " 内，工单仍在维修中。",
        );
      if (!Number.isInteger(m.minutes) || m.minutes < 1 || m.minutes > 10080)
        fail(422, "停机时间须为 1 至 10080 的整数分钟。");
      event.note = text(m.note);
      event.value = m.value;
      event.minutes = m.minutes;
      t.candidate = m.value;
      t.status = d.status = "待验收";
    }
    if (action === "reject") {
      event.note = text(m.note);
      t.status = "维修中";
      t.candidate = null;
      d.status = "维修";
    }
    if (action === "approve") {
      if (
        !Number.isFinite(t.candidate) ||
        t.candidate < d.low ||
        t.candidate > d.high
      )
        fail(422, "复测记录不合格。");
      event.note = "生产侧确认复测记录，写回设备读数。";
      event.value = t.candidate;
      d.value = t.candidate;
      d.trend = [...d.trend.slice(-11), d.value];
      d.updated = true;
      d.status = "运行";
      t.status = "已关闭";
    }
  }
  s.clock = (s.clock ?? 630) + (event.minutes || 1);
  const minute = s.clock % 1440;
  event.time =
    (s.clock >= 1440 ? "+" + Math.floor(s.clock / 1440) + "天 " : "") +
    String(Math.floor(minute / 60)).padStart(2, "0") +
    ":" +
    String(minute % 60).padStart(2, "0");
  d.rev++;
  t.history.push(event);
  s.events.unshift({ ...event, id, no: t.no, rev: d.rev });
  s.receipts.push({ key, payload });
  return { state: s, replayed: false };
}

// One test changes one action in an isolated copy. No plant data or remote requests.
import {writeFileSync} from 'node:fs';
import assert from 'node:assert/strict';

export const ids=['A-03','B-05','C-05'];
export const modes=['待处理','维修中','待验收','已关闭'];
export const cmds=['create','take','test','reject','approve'];
export const people=['supervisor','engineer','leader'];
export const readings={'A-03':3.2,'B-05':45,'C-05':0.56};
// The business expectation table is independent of the app's state-change logic.
const stageRules={'待处理':['take'],'维修中':['test'],'待验收':['approve','reject'],'已关闭':['create']};
const permission={supervisor:['create','approve','reject'],engineer:['create','take','test'],leader:['create','approve','reject']};
export function example(id,phase,role,action,value=readings[id]){
 const stageOK=stageRules[phase].includes(action);
 const visible=role!=='leader'||id[0]==='A';
 const permitted=permission[role].includes(action);
 return {id,phase,role,action,value,stageOK,expected:stageOK&&visible&&permitted};
}
export function setup(id,phase){
 const seq=[['engineer','take'],['engineer','test'],['supervisor','approve']].slice(0,modes.indexOf(phase));
 if(id==='B-05')seq.unshift(['supervisor','create']);
 return seq;
}
export function command(state,id,role,action,value=readings[id]){
 const rev=state.devices.find(d=>d.id===id).rev;
 const cmd={epoch:state.epoch,key:crypto.randomUUID(),id,rev,role,action};
 if(action==='create')return {...cmd,title:'演练设备状况待核实',level:'一般',note:'现场人员申请核对该设备的新记录。'};
 cmd.no=state.tickets.find(t=>t.id===id).no;
 if(action==='test')Object.assign(cmd,{value,minutes:45,note:'教学复测，记录工况供生产侧核对。'});
 if(action==='reject')cmd.note='请补充采样工况。';
 return cmd;
}
function fixture(id,phase){
 let s=seed();
 for(const [r,a] of setup(id,phase))s=apply(s,command(s,id,r,a)).state;
 assert.equal(s.tickets.find(t=>t.id===id).status,phase);
 return s;
}
function trial(e,baseline){
 const m=command(baseline,e.id,e.role,e.action,e.value);
 const before=JSON.stringify(baseline);
 let code=200,reason='',next=null;
 try{next=apply(baseline,m).state}
 catch(err){if(![403,409,422].includes(err.status))throw err;code=err.status;reason=err.message}
 assert.equal(before,JSON.stringify(baseline));
 if(next){
  assert.equal(next.events.length,baseline.events.length+1);
  const old=next.tickets.find(t=>t.no===baseline.tickets.find(t=>t.id===e.id).no);
  if(e.action==='create'){
   assert.equal(old.status,'已关闭');assert.equal(next.tickets.length,baseline.tickets.length+1);
   assert.notEqual(old.no,next.tickets[0].no);
  }
  reason={take:'接单后，工单进入维修中。',test:'合格值先保存在工单中，等待生产侧确认。',approve:'确认后才写回读数并关闭本单。',reject:'保留历史，清除本次复测值，交回工程师。',create:'原单保持关闭，另开一张新工单。'}[e.action];
 }
 return {...e,code,ok:code===200,reason}
}
export function run(){
 const tests=[],edges=[];
 for(const id of ids)for(const phase of modes){
  const baseline=fixture(id,phase);
  for(const role of people)for(const a of cmds){
   const t=trial(example(id,phase,role,a),baseline);
   assert.equal(t.ok,t.expected);tests.push(t);
  }
  if(phase==='维修中'){
   const d=baseline.devices.find(x=>x.id===id);
   for(const [value,pass]of [[+(d.low-.01).toFixed(2),false],[d.low,true],[d.high,true],[+(d.high+.01).toFixed(2),false]]){
    const e=example(id,phase,'engineer','test',value);
    e.expected=pass;
    const t=trial(e,baseline);assert.equal(t.code,pass?200:422);edges.push(t);
   }
  }
 }
 const count=(fn)=>tests.filter(fn).length;
 const totals={cases:tests.length,byStage:count(t=>t.stageOK),allowed:count(t=>t.ok),outside:count(t=>t.stageOK&&!t.ok),fresh:count(t=>t.ok&&t.action==='create'),boundaries:edges.length};
 return {totals,tests,edges,roles,actions,ids,people,modes,cmds,readings};
}
export function csv(report){
 const fields=[['设备','工单阶段','岗位','动作','只看阶段','完整预期','规则执行','状态码','业务说明']];
 for(const t of report.tests)fields.push([t.id,t.phase,roles[t.role],actions[t.action],...[t.stageOK,t.expected,t.ok].map(k=>k?'允许':'拒绝'),t.code,t.reason]);
 return '\uFEFF'+fields.map(row=>row.map(x=>'"'+String(x).replaceAll('"','""')+'"').join(',')).join('\r\n')+'\r\n';
}

const report=run();
writeFileSync('shift-check.csv',csv(report));
writeFileSync('limits.csv','\uFEFF设备,复测值,通过,状态码\r\n'+report.edges.map(t=>[t.id,t.value,t.ok?'是':'否',t.code].join(',')).join('\r\n'));
console.log('组合数、仅看阶段、实际允许、会误放、另开新单、边界用例'); console.log(Object.values(report.totals).join(' / '));
