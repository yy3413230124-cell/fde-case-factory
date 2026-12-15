# 负面案例：教学数据与模拟标记相互矛盾

**来源包：** 非标制造智能报价-工程与验证.zip  
**Library File ID：** file_00000000bb4081f59a03b3b4cf6f58a7  
**包 SHA-256：** 1e2d895c1d702862ca29b6a4c69fdb41f6a5f2c1801c693b78cd1fa3571bec1e  
**原文件：** verification/quote-browser.json

## 发现

交付说明声明包内数据为合成或教学录入，案例正文也明确描述教学模拟。但浏览器记录中以下对象都写为 is_simulated: false：

- original
- revised
- original_rfq
- revised_rfq

其中 RFQ 的 source 分别为 user_input 与 revised_from。这说明“由操作者手工录入”与“数据是否真实”被压缩成一个布尔字段，字段语义不足以支撑文章声明。

## 裁决

- 保留为候选案例，不作为真实客户报价或生产数据的正向证据。
- 不能通过把 is_simulated 机械改成 true 来掩盖语义问题。
- 后续修订应区分数据来源、数据真实性、教学/模拟用途和人工确认状态，并重新生成浏览器证据。
- 只有在字段定义、测试夹具和文章声明一致后，才允许提升为正向参考。

**失败模式：** 测试和文章分别看起来合理，但证据 JSON 的字段语义与数据边界不一致。
