// 成本权重实验。保存为 cost-scan.mjs，用 Node 24 执行 node cost-scan.mjs
// data 是教学案例的筛查快照。只允许改变成本权重。地图与约束变化须重新提取。
// 来源 © OpenStreetMap contributors，ODbL 1.0。成本、市政、污水和限制为教学假设。
import {writeFileSync} from 'node:fs';
function rank(rows, costWeight) {
  const weights = [20,15,20,15,15,costWeight];
  return rows.filter(row=>row.eligible).map(row=>{
    const available = weights.reduce((sum,w,i) =>
      sum + (row.values[i] == null ? 0 : w),0);
    if (!available) throw Error("未取得有效指标");
    const value = row.values.reduce((sum,x,i) =>
      sum + (x==null ? 0 : x*weights[i]*100/available),0);
    return {id:row.id,score:Number(value.toFixed(2))};
  }).sort((a,b)=>b.score-a.score||a.id.localeCompare(b.id));
}
const data=[
  {
    "id": "P-01",
    "eligible": true,
    "values": [
      1,
      1,
      0.76,
      0.906,
      0.7348725,
      0.7
    ]
  },
  {
    "id": "P-02",
    "eligible": true,
    "values": [
      0.2673486666666667,
      0.9466,
      0.52,
      null,
      0.967155,
      0.5800000000000001
    ]
  },
  {
    "id": "P-03",
    "eligible": true,
    "values": [
      0.6092866666666666,
      0.953125,
      0.8,
      0.738,
      0.86553625,
      0.45999999999999996
    ]
  },
  {
    "id": "P-04",
    "eligible": true,
    "values": [
      1,
      0.911425,
      0.56,
      0.654,
      0.77314125,
      0.33999999999999997
    ]
  },
  {
    "id": "P-05",
    "eligible": false,
    "values": [
      0.8055973333333332,
      1,
      0.84,
      0.57,
      0.97987875,
      0.21999999999999997
    ]
  },
  {
    "id": "P-06",
    "eligible": false,
    "values": [
      0.5295326666666667,
      1,
      0.92,
      0.88,
      0.758095,
      0.76
    ]
  },
  {
    "id": "P-07",
    "eligible": false,
    "values": [
      0.9087976666666666,
      1,
      null,
      0.402,
      0.7306675,
      0.6599999999999999
    ]
  },
  {
    "id": "P-08",
    "eligible": true,
    "values": [
      1,
      1,
      0.64,
      0.948,
      0.9642850000000001,
      0.54
    ]
  },
  {
    "id": "P-09",
    "eligible": false,
    "values": [
      1,
      1,
      0.91,
      0.85,
      1,
      0.74
    ]
  },
  {
    "id": "P-10",
    "eligible": false,
    "values": [
      0.43671166666666666,
      0.93285,
      0.68,
      0.78,
      0.79960875,
      0.30000000000000004
    ]
  },
  {
    "id": "P-11",
    "eligible": true,
    "values": [
      1,
      1,
      0.96,
      0.696,
      0.05392624999999995,
      null
    ]
  },
  {
    "id": "P-12",
    "eligible": true,
    "values": [
      1,
      0.88075,
      0.72,
      0.612,
      0.05447874999999991,
      0.74
    ]
  },
  {
    "id": "P-13",
    "eligible": false,
    "values": [
      1,
      1,
      0.48,
      0.528,
      0,
      0.62
    ]
  },
  {
    "id": "P-14",
    "eligible": true,
    "values": [
      1,
      0.950175,
      0.91,
      0.85,
      0.07586875000000004,
      0.74
    ]
  },
  {
    "id": "P-15",
    "eligible": false,
    "values": [
      1,
      1,
      0.52,
      0.36,
      0.25300124999999996,
      0.38
    ]
  },
  {
    "id": "P-16",
    "eligible": true,
    "values": [
      1,
      0.898925,
      0.91,
      0.85,
      0.3614737499999999,
      0.74
    ]
  },
  {
    "id": "P-17",
    "eligible": true,
    "values": [
      1,
      0.928075,
      0.56,
      0.822,
      0.47170625,
      0.8200000000000001
    ]
  },
  {
    "id": "P-18",
    "eligible": true,
    "values": [
      1,
      1,
      0.84,
      0.738,
      0.5872375000000001,
      0.7
    ]
  },
  {
    "id": "P-19",
    "eligible": true,
    "values": [
      1,
      1,
      0.6,
      0.654,
      0.83562625,
      0.5800000000000001
    ]
  },
  {
    "id": "P-20",
    "eligible": true,
    "values": [
      0.6910453333333333,
      0.89555,
      0.88,
      null,
      0.8369075,
      0.45999999999999996
    ]
  },
  {
    "id": "P-21",
    "eligible": false,
    "values": [
      0.3207476666666667,
      1,
      null,
      0.486,
      0.89827125,
      0.33999999999999997
    ]
  },
  {
    "id": "P-22",
    "eligible": false,
    "values": [
      1,
      1,
      0.92,
      0.402,
      0.8419725,
      0.21999999999999997
    ]
  },
  {
    "id": "P-23",
    "eligible": true,
    "values": [
      0.9823388333333334,
      1,
      0.68,
      0.948,
      0.8252587499999999,
      0.78
    ]
  },
  {
    "id": "P-24",
    "eligible": true,
    "values": [
      0.5480433333333333,
      0.913625,
      0.96,
      null,
      0.84728375,
      0.6599999999999999
    ]
  }
];
const lines = [['成本权重','第1名','第2名','第3名','第4名','第三名分数','第四名分数','P-08 分数','P-18 分数','P-16 分数']];
let previous='', team='';
for(let w=0; w<=100; w++){
  const ranked=rank(data,w);
  const score=id=>ranked.find(s=>s.id===id).score.toFixed(2);
  lines.push([w,...ranked.slice(0,4).map(x=>x.id),ranked[2].score.toFixed(2),ranked[3].score.toFixed(2),score("P-08"),score("P-18"),score("P-16")]);
  if(ranked[2].id!==previous) console.log('从权重',w,'开始，第三名为',ranked[2].id);
  const members=ranked.slice(0,3).map(s=>s.id).sort().join(' ');
  if(members!==team) console.log('名单',w,members);
  team=members; previous=ranked[2].id;
}
writeFileSync('cost-scan.csv','\uFEFF'+lines.map(a=>a.join(',')).join('\r\n'));
console.log('共',lines.length-1,'档。结果已写入当前目录的 cost-scan.csv。');
