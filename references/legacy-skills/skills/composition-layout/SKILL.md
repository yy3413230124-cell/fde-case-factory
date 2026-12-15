---
name: composition-layout
description: Design and audit focal hierarchy, editorial partitions, spacing, typography, and real visual structures at final display size.
---

# composition-layout

## Objective
把内容层级转化为有明确视觉中心的页面和图版布局，优先建立主次、分区、节奏、比例与留白，避免等宽卡片堆叠和过长连线。

## Inputs
Visual Direction、RequirementSpec、业务数据/页面对象、目标视口或展示尺寸。

## Procedure
1. 确定每个画面唯一的主要叙事焦点，并列出必须一眼看懂的信息与次级信息。
2. 选择适合的空间结构：左右主次、上下分区、中心辐射、机制总览+局部、地图主视区+分析图版等。
3. 为主要业务对象分配面积与视觉权重；业务对象不得被次要指标卡挤压。
4. 定义栅格、容器比例、行列间距、基线、字阶、色彩强调和组件密度。
5. 规划图形连线：对齐流程直线优先，分叉/跨层用直角，需要自然聚合的机制可用曲线；尽量短且不穿越内容。
6. 在最终呈现尺寸审查中文字是否可读，判断需否拆成独立视图或高清细节图。
7. 输出布局结构图与组件规格；确保没有外加角标、编号引线、贴纸。

## Output Contract
`case/solution/composition-spec.md`、版式分区、关键元素尺寸与位置、排版和连线原则、适配视口清单。

## Acceptance
- 主题主视觉占据明确视觉中心。
- 没有无意义卡片堆叠、破碎分区或过长且杂乱的箭头。
- 所有重要元素在实际展示尺寸可读。
- 能够被真正的 UI/图形代码实现。

## Boundaries
不通过贴注释解释糟糕构图；优先重排真实元素或拆分清晰细节。
