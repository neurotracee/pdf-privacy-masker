package com.neurotracee.pdfmask.core

/*
 * 词表与正则：由桌面版 pdfmask.py 自动导出，规则保持一致。
 * 本文件不要手工编辑，改动请改 tools/export_tables.py 后重新生成。
 */

object T {

/** 单姓 */
val SURNAME_1: String = "王李张刘陈杨黄赵吴周徐孙马朱胡郭何高林罗郑梁谢宋唐许韩冯邓曹彭曾肖田董袁潘于蒋蔡余杜叶程苏魏吕丁任沈姚卢姜崔钟谭陆汪范金石廖贾夏韦付方白邹孟熊秦邱江尹薛闫段雷侯龙史陶黎贺顾毛郝龚邵万钱严覃武戴莫孔向汤和常温康施文牛樊葛邢安齐易乔伍庞颜倪庄聂章鲁岳翟殷詹申欧耿关兰焦俞左柳甘祝包宁尚符舒阮柯纪梅童凌毕单季裴霍涂成苗谷盛曲翁冉骆蓝路游辛靳管柴蒙鲍华喻祁蒲房滕屈饶解牟艾尤阳时穆农司卓古吉缪简车项连芦麦褚娄窦戚岑景仉亓佘郗隗晁仝蒯訾逯萧卞邬邝揭练战冷鹿雍桑扈燕冀浦郜蔺胥莘党劳姬扶宰郦璩濮晏瞿阎茹习宦鱼慎庾暨满弘匡寇禄阙殳沃蔚夔隆师巩厍勾敖融阚那鞠巢查荆竺权盖桓毋乜养劉張陳楊黃趙吳孫馬羅鄭謝許韓馮鄧蕭蔣葉蘇呂盧鍾譚陸賈韋鄒閆龍賀顧龔萬錢嚴湯溫喬龐顏莊聶魯歐關蘭紀畢單塗駱藍遊繆簡車項連蘆麥婁竇閻饒陽時農"

/** 复姓 */
val COMPOUND_SURNAME: Set<String> = setOf(
    "万俟", "上官", "东方", "东郭", "东门", "乐正", "令狐", "公冶", "公孙", "公孫", "公羊", "南宫", "南宮", "南門", "南门", "司徒",
    "司馬", "司马", "呼延", "夏侯", "夹谷", "夾谷", "宇文", "完顏", "完颜", "尉迟", "尉遲", "左丘", "微生", "慕容", "拓跋", "拓跋",
    "東方", "東郭", "東門", "梁丘", "樂正", "欧阳", "歐陽", "澹台", "澹臺", "独孤", "獨孤", "百里", "皇甫", "端木", "第五", "羊舌",
    "耶律", "聞人", "萬俟", "西門", "西门", "諸葛", "诸葛", "赫连", "赫連", "軒轅", "轩辕", "鍾離", "钟离", "長孫", "长孙", "闻人",
)

/** 公文 / 法律文书里的高频虚词与角色词：形状像「姓氏 + 名字」，实际不是姓名。
 *  与 Windows 端 pdfmask.NAME_FALSE 逐词一致（RuleParityTest 校验）。
 *  精确整词匹配，不影响「陈述一」这类真姓名。 */
val NAME_FALSE: Set<String> = setOf(
    "陈述", "回避", "申请", "请人", "被申", "申诉", "请求", "答复", "抗辩", "主张", "事实", "理由",
    "证据", "时候", "当时", "上述", "下述", "如下", "其他", "其中", "本人", "双方", "各方", "对方",
    "我方", "单位", "公司", "工作", "责任", "义务", "权利", "程序", "期间", "期限", "内容", "事项",
    "经过", "情况", "问题", "意见", "建议", "决定", "裁定", "裁决", "调解", "庭审", "开庭", "笔录",
    "记录", "签名", "签字", "盖章", "日期", "时间", "身份", "证件", "号码", "地址", "电话", "联系",
    "材料", "文件", "说明", "确认", "同意", "收到", "提交", "提供", "办理", "操作", "核对", "审核",
    "审批", "通知", "告知", "要求", "规定", "标准", "流程", "方法", "方式", "方面", "地方", "位置",
    "地点", "现在", "目前", "以前", "以后", "当天", "现场", "结果", "原因", "方案", "计划", "报告",
    "数据", "信息", "成本", "费用", "金额", "合计", "总计", "备注", "项目", "名称", "型号", "合同",
    "协议", "附件", "页码", "当事", "争议", "仲裁", "法院", "本院", "本案", "该案", "依法", "依据",
    "根据", "按照", "由于", "因为", "所以", "但是", "如果", "或者", "并且", "以及", "关于", "对于",
    "由此", "因此", "然后", "接着",
    // 1.4.10.5 追加：首字恰好是姓氏的高频普通词/角色词，与 Windows 端 NAME_FALSE 一致
    "付款", "付款人", "付费", "付清", "付给", "付诸", "付印", "付账", "付息", "付汇",
    "申报", "申辩", "申述", "申领", "申明", "申办", "申报人", "申辩人", "申述人",
    "向往", "向来", "向前", "向上", "向下", "向东", "向西", "向南", "向北", "向左", "向右", "向导", "向量",
    "常委", "常规", "常用", "常住", "常务", "常态", "常数",
    "于是", "于今", "于外", "于内",
    "任何", "任务", "任免", "任职", "任期", "任选", "任意", "任课",
    "史上", "史前", "史书", "史学",
    "何时", "何必", "何处", "何人", "何事", "何地", "何以", "何其",
    "万一", "万分", "万全", "万能", "万岁", "万物",
    "时代", "时尚", "时期", "时段", "时机", "时任", "时空", "时效", "时长", "时辰",
    // 1.4.12.5 追加：虚词 + 常见名词组合（复核包 R-12.4-01「甲方按月向乙方支付」）
    "按月", "按年", "按日", "按期", "按次", "按天", "按周", "按季", "按份", "按件", "按笔", "按批",
    "上月", "下月", "本月", "次月", "当月", "每月", "该月", "逐月", "本周", "上周", "下周", "该周", "逐周",
    "本年", "次年", "当年", "每年", "该年", "逐日", "全日", "半日",
    "法庭", "文书", "卷宗", "案卷", "款项", "条款",
    "于每月", "于当月", "于每年", "于上月", "于下月", "于本周", "于下周",
    "向申请", "项代为",
)

/** 不是人名的常见词 */
val NAME_STOP: Set<String> = setOf(
    "单元", "楼栋", "楼层", "门牌", "房间", "车库", "车位", "栋号", "室号", "广场", "大厦", "花园", "公寓", "别墅",
    "上海", "专科", "业务", "丧偶", "中国", "中心", "事业", "事项", "云南", "产品",
    "人民币", "以上", "以下", "企业", "住址", "信息", "元整", "兄弟", "先生", "公司",
    "共页", "关系", "内容", "内蒙", "分行", "初中", "制度", "办法", "北京", "区县",
    "医院", "协议", "单位", "博士", "原因", "台湾", "号码", "合同", "合计", "吉林",
    "同志", "名字", "名称", "商店", "四川", "地址", "地点", "型号", "声明", "备注",
    "大学", "天津", "女", "女士", "如下", "姐妹", "姓名", "子女", "学历", "学校",
    "学院", "宁夏", "安全", "安徽", "客户", "小区", "小计", "山东", "山西", "工作",
    "工厂", "已婚", "年龄", "广东", "广西", "序号", "开户", "性别", "总计", "情况",
    "成本", "手机", "承诺", "技术", "报告", "支付", "支行", "效率", "数据", "文件",
    "新疆", "方式", "方案", "日期", "时间", "有限", "服务", "期间", "未婚", "本人",
    "本科", "机关", "机构", "材料", "标准", "格式", "母亲", "民族", "江苏", "江西",
    "河北", "河南", "流程", "浙江", "海南", "湖北", "湖南", "澳门", "父亲", "现金",
    "甘肃", "电话", "男", "盖章", "省市", "硕士", "确认", "社区", "票据", "福建",
    "离异", "程序", "第页", "签名", "签字", "管理", "籍贯", "系统", "紧急", "结果",
    "编号", "职位", "职务", "联系", "股份", "街道", "西藏", "要求", "规定", "规范",
    "计划", "记录", "证件", "说明", "责任", "质量", "贵州", "费用", "身份", "转账",
    "辽宁", "邮箱", "部门", "配偶", "重庆", "金额", "银行", "问题", "附件", "陕西",
    "集团", "青海", "页码", "项目", "香港", "高中", "黑龙",
    // 与 Windows 端 NAME_STOP 的角色词对齐（之前只在 Windows 侧有，
    // 安卓侧「申请人」自己会被当成姓名，正文里成片误遮）
    "申请人", "被申请人", "被保险人", "投保人", "受益人", "委托人", "受托人", "代理人",
    "监护人", "经办人", "审核人", "核验人", "收件人", "签收人", "寄件人", "派件人", "快递员",
    "联系人", "见证人", "证明人", "负责人", "承租人", "出租人", "借款人", "出借人",
) + NAME_FALSE

/** 字段标签词（用于截断值） */
val LABEL_WORDS: List<String> = listOf(
    "E-mail", "Email", "与本人关系", "付款人", "代理人", "传真",
    "住址", "入职日期", "关系", "出生地", "出生年月", "出生年月日",
    "出生日期", "办公地址", "办公电话", "单位", "单位地址", "卡号",
    "合同编号", "名字", "固话", "地址", "填表日期", "备注",
    "大写", "姓名", "委托人", "婚否", "婚姻状况", "子女",
    "学位", "学历", "审核人", "家属", "家庭住址", "小写",
    "居住地址", "岗位", "工作单位", "年龄", "序号", "座机",
    "开户名", "开户名称", "开户行", "开户银行", "性别", "户名",
    "户籍地址", "手机", "手机号", "手机号码", "授权人", "收件人",
    "收款人", "收货地址", "日期", "曾用名", "核验人", "母亲",
    "民族", "注册地址", "父亲", "现住址", "生日", "电子邮箱",
    "电话", "签名", "签字", "签收人", "籍贯", "紧急联系人",
    "经办人", "编号", "职位", "职务", "联系人", "联系地址",
    "联系电话", "见证人", "证件号", "证件号码", "证件类型", "证明人",
    "账号", "身份证件号", "身份证号", "身份证号码", "通讯地址", "邮寄地址",
    "邮政编码", "邮箱", "邮编", "部门", "配偶", "金额",
    "银行卡号",
    "工号", "学号", "不动产单元号", "不动产单元代码", "宗地号", "房产证号",
    "法定代表人", "护照号码", "护照号", "户口地址",
)

/** 表头姓名列 */
val NAME_COL_HEADERS: List<String> = listOf(
    "人员", "人员姓名", "付款人", "原告", "参会人", "名字", "员工", "员工姓名",
    "姓名", "学生", "审核人", "客户", "客户姓名", "开户名", "当事人", "患者",
    "成员", "户名", "投保人", "持卡人", "持有人", "收件人", "收款人", "核验人",
    "申请人", "病人", "签字人", "签收人", "经办人", "职工", "联系人", "被保险人",
    "被告", "见证人", "证明人",
)

/** 人名左侧软边界（词） */
val LEFT_SOFT_WORDS: List<String> = listOf(
    "一位", "三名", "两位", "主办", "交付", "交给", "介绍", "代理",
    "代管", "代表", "以及", "任命", "例如", "关于", "其中", "分别",
    "包括", "协办", "协助", "双方", "发现", "另外", "叫做", "合作",
    "同事", "同意", "同时", "同行", "名为", "名叫", "后来", "呈报",
    "呈送", "告知", "夫妻", "委托", "委派", "安排", "审批", "审查",
    "客户", "对于", "对接", "对方", "带领", "帮助", "批准", "承办",
    "抄送", "拜托", "指派", "指派给", "授权", "接手", "接替", "推荐",
    "支持", "朋友", "核准", "检查", "比如", "汇报", "沟通", "洽商",
    "派遣", "现在", "监督", "目前", "确认", "移交", "经办", "联系",
    "聘请", "至于", "致电", "落实", "见到", "认识", "请示", "负责",
    "跟踪", "跟进", "跟随", "转交", "转告", "转给", "还有", "这名",
    "送交", "送达", "透过", "通知", "邀请", "那位", "配合", "陪同",
    "随后", "随行", "顶替",
)

/** 形似人名的普通词黑名单 */
val COMMON_WORD_STOP: Set<String> = setOf(
    "中性", "丰富", "丰收", "享受", "享用", "任何", "任务", "低密", "何况", "何必", "何时", "促甲", "儿子", "关于", "关心", "关注",
    "关照", "关系", "关联", "关键", "关闭", "农业", "农历", "农户", "农村", "冬季", "冬装", "凌晨", "凝血", "凳子", "前白", "包子",
    "华丽", "华人", "华侨", "华夏", "华语", "卓越", "单核", "古人", "古代", "古典", "古老", "叶子", "吉祥", "周围", "周年", "周期",
    "周末", "周边", "商业", "商务", "商品", "商标", "商量", "嗜碱", "嗜酸", "培养", "夏天", "夏季", "夏日", "女子", "妻子", "孔子",
    "孔雀", "孕酮", "孙女", "孙子", "孩子", "安全", "安心", "安慰", "安排", "安然", "安装", "安详", "安静", "容易", "尿素", "尿胆",
    "尿酸", "常年", "常见", "常规", "常识", "平板", "幸好", "幸福", "幸运", "康乐", "康复", "总胆", "总蛋", "成为", "成交", "成亲",
    "成人", "成分", "成功", "成员", "成品", "成型", "成天", "成套", "成婚", "成家", "成就", "成文", "成本", "成材", "成果", "成片",
    "成绩", "成色", "成药", "成虫", "成行", "成见", "成规", "成语", "成长", "成风", "房子", "房屋", "房间", "文书", "文件", "文化",
    "文字", "文学", "文明", "文章", "文艺", "文雅", "方便", "方向", "方圆", "方式", "方才", "方案", "方法", "方面", "时分", "时刻",
    "时区", "时差", "时效", "时机", "时段", "时辰", "时长", "时间", "春秋", "春风", "李子", "杏子", "杯子", "极低", "林区", "林场",
    "林带", "林木", "架子", "柚子", "柜子", "柱子", "柿子", "标本", "树干", "树枝", "树根", "栗子", "桃子", "桌子", "梅子", "梅花",
    "梅雨", "梨子", "椅子", "橘子", "毛巾", "毛病", "毛线", "毛衣", "毛遂", "江山", "江水", "江河", "江湖", "江边", "江面", "沙子",
    "沙漠", "淋巴", "温度", "温暖", "温柔", "游离", "牛奶", "牛年", "牛肉", "玉兰", "玉石", "玉米", "王冠", "王后", "王国", "王子",
    "王室", "王宫", "王府", "王朝", "王牌", "珠子", "球蛋", "瓜子", "瓶子", "甘油", "田园", "田地", "田埂", "田里", "田野", "田间",
    "甲胎", "男子", "癌胚", "白发", "白天", "白杨", "白桦", "白水", "白纸", "白细", "白色", "白菜", "白蛋", "白酒", "白银", "皮质",
    "盖子", "盘子", "直胆", "睾酮", "石壁", "石头", "石柱", "石桥", "石榴", "石油", "石阶", "礼服", "礼貌", "祝福", "秋季", "竹子",
    "筷子", "简单", "简历", "简易", "简洁", "简称", "管理", "管辖", "管道", "箱子", "红细", "纤维", "纪录", "纪律", "纪念", "纪要",
    "绳子", "群众", "群体", "肌酐", "胆固", "胜任", "胜利", "胰岛", "花园", "花木", "苗圃", "苗木", "苹果", "药敏", "葡萄", "蒙古",
    "蓝图", "蓝天", "蓝色", "血红", "袋子", "订阅", "许久", "许可", "许多", "谷丙", "谷子", "谷底", "谷氨", "谷物", "谷草", "账户",
    "账目", "贵宾", "贵重", "贵阳", "费力", "费心", "费用", "路程", "路线", "轮子", "郑州", "郑重", "重复", "重来", "重要", "金属",
    "金秋", "金鱼", "镜子", "间胆", "阳光", "阳台", "阳面", "陆续", "雷同", "雷达", "雷雨", "马上", "马匹", "马虎", "马路", "马车",
    "高压", "高原", "高大", "高密", "高尚", "高层", "高强", "高手", "高效", "高明", "高档", "高深", "高温", "高级", "高贵", "麦子",
    "黄土", "黄昏", "黄沙", "黄河", "黄色", "黄金", "齐全", "齐心",
    "同程", "携程", "飞猪", "去哪儿", "铁路", "高铁", "动车", "普速", "航班", "机票", "车票",
    "旅行", "旅游", "换乘", "中转", "直达", "经停", "安康",
    "成立", "承担", "承受", "承认", "承包", "承办", "承接", "单位", "单方", "双方", "协议", "合同", "条款", "约定", "履行", "违约",
    "责任", "义务", "权利", "主张", "请求", "事实", "理由", "意见", "情况", "问题", "期间", "工资", "社保", "保险", "赔偿",
    "损失", "支付", "解除", "终止", "签订", "订立", "招用", "用工", "争议", "诉讼", "仲裁", "判决", "裁定", "调解", "执行", "申请",
    "答辩", "举证", "质证", "证据", "证明", "劳动关系", "劳务", "事务", "通知", "送达", "期限", "逾期", "利息", "本金", "借款",
    "还款", "款项", "货款", "租金", "押金", "定金", "补偿", "经济", "发票", "税务", "财务", "会计", "审计", "监督", "经营",
    "生产", "销售", "服务", "质量", "环保", "消防", "规划", "建设", "施工", "验收", "交付", "使用", "占有", "所有", "收益",
    "处分", "登记", "备案", "审批", "资质", "资格", "能力", "条件", "标准", "要求", "建议", "决定", "决议", "章程", "制度",
    "办法", "细则", "条例", "法律", "法规", "司法", "解释", "适用", "参照", "依据", "根据", "按照", "违反", "符合", "构成", "属于",
    "存在", "具有", "享有", "紧张", "借口", "满意", "说明", "陈述", "辩称", "认为", "表示", "提供", "提交", "出具", "签署", "盖章",
)

/** 弱语境姓名末位几乎不会出现的虚词/动词/方位词（与 Windows 端 _NAME_WEAK_TAIL 同构） */
val NAME_WEAK_TAIL: Set<Char> = "为是的了着过在有与和及或对向从到将被把让给等中上下内外前后时于以而且则即就都也又还却只要会能可应须该其之所".toSet()

/** 名字常用字 */
val GIVEN_CHARS: Set<Char> = "业东丝丰丹为丽久义乔书云亚京亮仁仑仕仙仪伊优伟传佐佩佳依俊信俭修倩偉健傑傳儀儉優允元光兰兴典冉军冠冬冲凌凡凤凯凱刚创利剛創力功努勇勋勝勤勳勵千升华卓協卫卿厚友双发取叶吉君启咏哲善喜單嘉嚴国國園圓團坚坤垚執培基堅堯場塑增墨壮声夏天奇奋奔妍妙妮姝姿娜娟娥娱娴婉婷媛子孝孟宁宇守安宏宗宜宝实宣容富寒寧寶寿尚尧展岚岩岱岳峰崇巍川巧巨帅帆希平幸幼广庆庚庭康延建开引強强彤影律德徽心忆志忠怀思怡恒恩恭恺悠悦情惠愉意愛慈慎慕慧慶戈成才扬承拓拼振挺捷搏攀政敏敦敬文斌斐斯新旭旺昆昊昌明星映春昭显晋晓晖晗晟晨晴晶智曄曉曦曼月朗朝朴杉杏来杰東松林果柏染柱柳栋桂桃桐桦梅梨棋森楚楠楷榕榮槐樂樟樱欢欣欽歌正毅民汐江沐沙沛泉泊泓波泰泽洁洋洛津洪洲浩海涂涓涛涧涵淇淑深添淼清温湘湛源溪潭潮澤濤濱瀚灏灵灿炎炜炫炬炯烂烨焕焱然煊煌煒煜煥熙燁燕燦爍爽牧犇猛献玉玟玥玮玲玺珀珊珍珑珠珩珺琦琪琳琴琼瑋瑛瑜瑞瑤瑶瑾璇璐璞璟璽瓷甜甫申电男畅登皓盛真睿知石研硕磊磨礼祁祖祝祥祺福禧禾秀秋稳稻穎穗立章竹笃笋笑筑筱箫米紅素紫红纪纬纱织绍结绘绣绮绳维绵绸缎缤美群羽翀翔翠翰翼耀耘耿聖聪肖肜育胜腾興舒舞舟航良艳艺芊芝芮芯芳芷芸芽苑苔苗若英茂茉茗茜草荔荣荷莉莞莲菊菡華菱菲萌萍萱葵蒙蓉蕊蕾薇藕藜藝藤蘭虹蝶衡装設詩語誠誼諾謙謹设诗诚语诺谦谨谷豪豫貴贝贤贵贺赞赫超越跃軍軒軼輝轩轶载辉辰达迅迎运进远迪逊逢逸道邦郁金鈞鈴鈺銀銅銓銘銳鋒鋼錦錫鎔鎮鏗鐵鐸鑄鑒鑠鑫钊钟钢钦钰铁铃铎铜铭铮银铸锋锐锡锦锻镀镇长阔阳陶雁雄雅雕雨雪雯雲雷雾霓霜霞露青靓静韧韬韵頻顏顺颂颖風风飛飞饰香馬馳駿騫驰骋骏骞高魚鮮鳳鳴鴻鵬鶯鶴鸿鹏鹤麒麗麟麦黎默鼎齊齐龄龍龙".toSet()

/** 人名右侧常见的谓语/介词字 */
val RIGHT_PRED: Set<Char> = "上下不与且为主也于交亦今介仍从代令会供依便促候先入关再写准出则刚到前办协即却去参又反发取受另叫可同后向告命和回在均坐填处复如委完审对寻将尚就属已带帮应开归当往待得惟想愿或才打托执找承把抬抵担拉拎拒拜拿挂按排探接推提搬收放敢整明昨是曾替有朝未来查核次正此每求汇沟没沿派涉牵率由申登的皆监盖看督确示离称立站等答签约组经给统联肯能自至若落蒙表被要觉认让记讲访该说请调谈负走赴赶起跑跟转达过迎返还进送递通遂邀都配问阅陪随需靠顺预领馈借作列损负二三四五六七八九十男女".toSet()

/** 人名左侧软边界（单字） */
val LEFT_SOFT_CHARS: Set<Char> = "与也了交从便再到却又叫同向和在对将就已带帮才找据是替派由的知系经给被见让说请跟还送邀都问陪为把及".toSet()

/** 姓名末字里像地名的，不当姓名 */
val NAME_TAIL_BAD: Set<Char> = "乡区厂县号园坊堂处室层屯山岛市幢庄店府村校桥楼沟河湖湾省科站系苑街路道部里铺镇院馆".toSet()

/**
 * 姓名形状判据（1.4.10.5 起与 Windows 端 pdfmask._name_ok 同构，改一边必须改另一边）
 *  L1 词黑名单 → L2 末字 → L3 首字与名用字，任何一层不成立即拒。
 */
val NAME_TAIL_HARD: Set<Char> = "人员者比共计其此该各个位份项条款页次之们等么呢吧吗啊呀".toSet()

/** 三字及以上出现在末位才排除：单名「李方」「王中」仍合法 */
val NAME_TAIL_ROLE: Set<Char> = "方长会局所行委办厅署团社组队界性率度值量费价额类批期中前后内外上下左右多余".toSet()

/** 只用于强上下文的 OCR 姓氏容错（王→主/玉/壬） */
val SURNAME_OCR_FIX: Set<Char> = "主住壬玉涨阵季扬年".toSet()

/** weak 上下文兜底：常见单名用字，但不在 GIVEN_CHARS 里（避免「居中」借道） */
val NAME_SINGLE_OK: Set<Char> = "方圆".toSet()

/** 左侧硬边界字符 */
val LEFT_HARD: Set<Char> = "	 !\"%&'(),:;?·—‘’“”…　、。〈〉《》「」『』【】！（），：；？".toSet()

/**
 * 人名右侧一眼否决：斜杠两侧是「两项并列」，不是人名。
 * 检验报告单的「谷草/谷丙」「总胆/间胆」都属此类（人名后面不会紧跟斜杠）。
 * 与 Windows 端 pdfmask._NAME_RIGHT_BAD 同步。
 */
val NAME_RIGHT_BAD: Set<Char> = "/／|｜\\～~".toSet()

/** 手机号 */
val RE_MOBILE = Regex(
    """(?<![0-9])(?:\+?86[\s\-]?)?1[3-9][0-9]{9}(?![0-9])"""
)

/** 带分隔的手机号 */
val RE_MOBILE_SEP = Regex(
    """(?<![0-9])(?:\+?86[\s\-]?)?1[3-9][0-9][\s\-][0-9]{4}[\s\-][0-9]{4}(?![0-9])"""
)

/** 座机 */
val RE_TEL = Regex(
    """(?<![0-9\-])\(?0[0-9]{2,3}\)?[\-\s]?[0-9]{3,4}[\-\s]?[0-9]{4}(?:[\-\s]?[转][0-9]{1,6})?(?![0-9])"""
)

/** 带标签的电话 */
val RE_TEL_LABEL = Regex(
    """(?:座机|固话|办公电话|联系电话|电话|传真|Tel|TEL)\s*[:：]?\s*([0-9][0-9\-\s\(\)]{6,20})"""
)

/** 扫描件里域名可能被认丢一个点，TLD 校验会整条丢掉；有「邮箱」标签就整段打 */
val RE_EMAIL_LABEL = Regex(
    """(?:电子邮箱|邮箱地址|邮箱|E-?mail|邮\s*件)\s*(?:是|为)?\s*[:：]?\s*([A-Za-z0-9._%+\-\u00a0]+(?:\s+[A-Za-z0-9._%+\-\u00a0]+)?@[A-Za-z0-9.\-]+)"""
)

/** 号码前的标签：识别把末位读丢时靠它兜底 */
val RE_MOBILE_LABEL = Regex(
    """(?:手机号码|手机号|手机|移动电话|联系方式|联系电话|联系号码)\s*(?:是|为)?\s*[:：]?\s*([0-9][0-9\-\s]{7,17}[0-9])"""
)

/**
 * 门诊号 / 就诊号 / 挂号号：医院单据上唯一标识一次就诊，配合姓名、科室、日期
 * 足以定位到具体某个人。各医院编码规则完全不同，因此不写死位数：关键词之后
 * 取 3~20 位数字，允许短横/空格分隔，冒号可有可无（扫描件最常丢的就是冒号）。
 * 与 Windows 端 RE_OUTPATIENT_LABEL 同构。
 */
/** 编号值形态：纯数字，或 1~3 位字母前缀 + 数字（可带短横），如 MZ20261128001、BA-102938 */
val RE_OUTPATIENT_LABEL = Regex(
    """(?:门诊号|门诊号码|门诊编号|门诊序号|就诊号|就诊号码|就诊编号|挂号号|挂号号码|挂号编号|体检号|体检编号|检查编号|检验编号|化验单号)\s*(?:是|为)?\s*[:：]?\s*(?<![0-9A-Za-z])([A-Za-z]{0,3}-?[0-9][0-9A-Za-z\-\s]{1,18}[0-9A-Za-z]|[0-9]{3,20})(?![0-9A-Za-z])"""
)

/** 住院号 / 病案号 / 病历号：与门诊号同类，单独一类，清单里不会把住院号说成门诊号 */
val RE_INPATIENT_LABEL = Regex(
    """(?:住院号|住院号码|住院编号|病案号|病历号|病历编号)\s*(?:是|为)?\s*[:：]?\s*(?<![0-9A-Za-z])([A-Za-z]{0,3}-?[0-9][0-9A-Za-z\-\s]{1,18}[0-9A-Za-z]|[0-9]{3,20})(?![0-9A-Za-z])"""
)

/** 床号：位数很短，也有「12-3」「A12」这类写法，只认紧跟标签的那一段 */
val RE_BED_LABEL = Regex(
    """(?:床\s*号|床位号|病床号)\s*(?:是|为)?\s*[:：]?\s*(?<![0-9A-Za-z])((?:[A-Za-z]{1,2})?[0-9]{1,6}(?:[\-－][0-9]{1,4})?)(?![0-9A-Za-z])"""
)

/** 邮箱（与 Windows 端 pdfmask.RE_EMAIL 同构：左右边界 + 本地部分 ≤64 + TLD 白名单/两字母国家码）
 *  没有右边界会把「by email to a@b.com within…」整句当成邮箱地址（复核包 R-12.15-03）。 */
val RE_EMAIL = Regex(
    """(?<![A-Za-z0-9._%+\-\u00a0])(?![.\-])[A-Za-z0-9._%+\-\u00a0]{1,64}@(?:[A-Za-z0-9](?:[A-Za-z0-9\-]{0,61}[A-Za-z0-9])?\.)+(?:website|online|design|museum|travel|cloud|store|email|space|group|press|asia|coop|mobi|info|name|aero|site|tech|link|work|wang|club|live|host|inc|ltd|top|vip|art|biz|com|net|org|edu|gov|mil|int|pro|fun|icu|xyz|cn|[A-Za-z]{2})(?![A-Za-z0-9\-])""",
    RegexOption.IGNORE_CASE
)

/** 宽松邮箱标签：值里不强求 `@`，交给 emailSkeleton 判「像不像邮箱」。
 *  扫描件把 `@` 认成 o/0、`l` 认成 1（实测「1isiyuan.testoexample.com」2/2 全漏），
 *  严格正则一条都不命中。与 Windows 端 RE_EMAIL_LABEL_LOOSE 对齐。 */
val RE_EMAIL_LABEL_LOOSE = Regex(
    """(?:电子邮箱|邮箱地址|邮箱|E-?mail|邮\s*件)\s*(?:是|为)?\s*[:：]?\s*([A-Za-z0-9._%+\-]{2,64})"""
)

/** 可当 `@` 的字符（含常见误认） */
val EMAIL_SEP_CHARS: Set<Char> = "@oO0◎".toSet()

/** 认可的顶级域 */
val EMAIL_TLD_OK: Set<String> = setOf(
    "com", "cn", "net", "org", "edu", "gov", "mil", "int", "info", "biz", "name", "pro",
    "mobi", "asia", "aero", "coop", "museum", "travel", "xyz", "top", "vip", "shop",
    "site", "online", "tech", "store", "cloud", "link", "work", "wang", "email", "group",
    "club", "live", "fun", "icu", "art", "design", "space", "website", "host", "press",
    "ltd", "inc"
)

/** 把「@ 被认成 o/0」的串切成 (本地部分, 域名)；不像邮箱返回 null。
 *  与 Windows 端 pdfmask._split_email_skeleton 同构。 */
fun emailSkeleton(tok: String): Pair<String, String>? {
    for (i in tok.indices) {
        if (tok[i] !in EMAIL_SEP_CHARS) continue
        val local = tok.substring(0, i)
        val host = tok.substring(i + 1)
        if (local.length < 2 || host.length < 4) continue
        if (!Regex("""[A-Za-z0-9._%+\-]+""").matches(local)) continue
        if (!local.any { it in 'A'..'Z' || it in 'a'..'z' }) continue
        if (!Regex("""[A-Za-z0-9\-]+(\.[A-Za-z0-9\-]+)+""").matches(host)) continue
        val tld = host.substringAfterLast('.').lowercase()
        if (tld !in EMAIL_TLD_OK && !(tld.length == 2 && tld.all { it in 'a'..'z' })) continue
        return local to host
    }
    return null
}

/** 18 位身份证 */
val RE_ID18 = Regex(
    """(?<![0-9A-Za-z])[0-9]{17}[0-9Xx](?![0-9A-Za-z])"""
)

/** 15 位身份证 */
val RE_ID15 = Regex(
    """(?<![0-9A-Za-z])[0-9]{15}(?![0-9A-Za-z])"""
)

/** 银行卡 */
val RE_BANK = Regex(
    """(?<![0-9])[0-9]{16,19}(?![0-9Xx])"""
)

/** 银行卡·4 位一组印法（卡面、银行回单几乎都这么印） */
val RE_BANK_GROUPED = Regex(
    """(?<![0-9])(?:[0-9]{4}(?:[ \-][0-9]{4}){2,3}(?:[ \-][0-9]{1,4})?|[0-9]{4}[ \-][0-9]{6}[ \-][0-9]{5})(?![0-9])"""
)

/** 身份证·标签兜底
 *
 * 长度放宽到 15~30 位：真实材料里出现过 18 位以外的写法（生成式文档、把户号
 * 拼在后面的扫描件）。旧规则只认 17+1 或 15 位，遇到 19~20 位的整串会**一位
 * 都不匹配**（前后边界断言卡死），整条号码原样留在页面上。
 * 与 Windows 端 pdfmask.RE_ID_LABEL_FB 保持一致。
 */
val RE_ID_LABEL_FB = Regex(
    """(?:身份证|公民身份号码|身份证号码|证件号|证件号码|证号|ID\s*No\.?)(?:\s*[/／]\s*[A-Za-z][A-Za-z .]{0,28}?(?:[:：]|No\.?))?\s*[:：]?\s*([0-9][0-9 \t]{13,30}[0-9Xx])(?![0-9Xx])"""
)

/** 银行卡·标签兜底 */
val RE_BANK_LABEL_FB = Regex(
    """(?:银行卡号|银行卡|储蓄卡|信用卡|卡\s*号|账\s*号|账号|账户号|Account\s*No\.?)(?:\s*[/／]\s*[A-Za-z][A-Za-z .]{0,28}?(?:[:：]|No\.?))?\s*[:：]?\s*([0-9][0-9 \-]{14,24})(?![0-9Xx])"""
)

/** 标签式姓名 */
val RE_NAME_LABEL = Regex(
    """(?<![被向])(?:姓\s*名(?:\s*/\s*(?i:Name))?|名\s*字|申请人|联系人|客户姓名|被保险人|投保人|持卡人|户\s*名|开户名|收件人|签收人|员工姓名|本人姓名|签字人|经办人|授权人|委托人|代理人|核验人|审核人|证明人|见证人|收款人|配偶|父亲|母亲|寄件人|派件人|派件员|快递员|投递员|接收人|材料接收人|受益人|监护人|接送人|学生姓名|学员姓名|家属|紧急联系人|证人|仲裁员|审判员|书记员|记录员|记录人|法定代表人|委托代理人|法定代理人|旁听人|翻译人|出席人|患者|病人|就诊人|病员)(?:\s*[/／]\s*[A-Za-z][A-Za-z .]{1,28}?(?=[:：,，、]))?\s*[:：,，、]?\s*([\u4e00-\u9fa5·]{2,16})"""
)

/** 残缺标签：装订边把行首切掉一两个字（「申请人：」→「请人：」，「仲裁员：」→「裁 员：」）。
 *  只认「行首/空白/标点 + 残缺词 + 冒号」的强形状，正文里的「请人吃饭」不受影响。
 *  与 Windows 端 pdfmask.RE_NAME_LABEL_CUT 对齐。 */
val RE_NAME_LABEL_CUT = Regex(
    """(?:^|[\s，,。；;、])(?:请\s*人|裁\s*员|记\s*录\s*员|证\s*人|审\s*判员|书\s*记员|申请\s*人|被申请\s*人)\s*[:：]\s*([\u4e00-\u9fa5·]{2,8})"""
)

/** 角色式姓名：法律文书 / 合同只用角色指代当事人，不写「姓名：」
 *  原告：陈志远、被告王建国、甲方（签字）：赵国安、审判员 张凤岐……
 *  右边界允许标点、空白、行尾或常见虚词（正文里名字后面常直接跟「与/买/到」）。
 */
val RE_NAME_ROLE = Regex(
    """(?<![被向])(?:原告|被告|第三人|上诉人|被上诉人|申请执行人|被执行人|申请人|被申请人|借款人|出借人|担保人|保证人|出租人|承租人|出租方|承租方|出售方|购买方|委托方|受托方|出卖人|买受人|收货人|发货人|投保人|被保险人|受益人|监护人|委托人|受托人|代理人|见证人|经办人|举报人|被举报人|投诉人|被投诉人|报案人|报警人|控告人|举报者|举报人员|受害人|被害人|申诉人|信访人|来访人|当事人|相对人|行政相对人|甲方|乙方|丙方|丁方|申方|内方|审判员|执行员|书记员|法官|仲裁员|检察员|公证员|承办律师|主办律师|委托律师|代理律师|律师|鉴定人|检验人|勘验人|记录人|记录员|翻译人|证人|旁听人|出席人|法定代表人|法定代理人|委托代理人|工作人员|负责人|承办人|主办人|协办人|职工|人员|受让人|转让人|受让方|转让方|出让方|患者|病人|就诊人|病员|伤者)\s*(?:[（(][^）)]{0,12}[）)])?\s*[:：,，、]?\s*(?:为|是)?\s*([\u4e00-\u9fa5·]{2,4}?)(?=[，,。、；;：:）)】\s]|\z|（|\(|与|和|及|向|到|在|系|为|是|已|未|将|应|于|称|说|表示|签|的|上|买|卖|按|依|等|以|均|也|就|还|不|至|负|各|二|三|四|五|六|七|八|九|十|出|[甲乙丙丁申内]方)"""
)

/** 「被告某某为某公司法定代表人」：角色词 + 两字姓名 + 为/系/担任（强人物槽位） */
val RE_NAME_ROLE_AS = Regex(
    """(?:原告|被告|第三人|上诉人|被上诉人|申请人|被申请人|承租人|借款人|担保人|法定代表人|负责人|当事人)\s*([\u4e00-\u9fa5]{2,3})\s*(?=为|系|担任)"""
)

/** 医疗文书落款：「主治医师：张伟」「住院医师李静」——扫描件常把冒号吃掉，只剩连写。
 *  角色后的候选走弱语境校验（nameOk），「医生建议」「主任会议」不会被当成姓名。
 *  与 Windows 端 pdfmask.RE_NAME_MEDIC 同构。 */
val RE_NAME_MEDIC = Regex(
    """(?:副主任医师|主任医师|主治医师|住院医师|医师|医生|护士长|护士|科主任|主任)\s*[:：]?\s*([\u4e00-\u9fa5·]{2,4})"""
)

/** 对话称呼：「王建国，你新手机号是」——姓名紧跟「，你/您/请/麻烦/帮」。
 *  仅作为左侧取名的触发锚点，姓名从锚点向左按姓氏表回取。
 *  与 Windows 端 pdfmask.py 10.3 同构。 */
val RE_DIALOG_CALL = Regex("""[，,]\s*(?:你|您|请|麻烦|帮)""")

/** 个体工商户字号里的姓名：王强石材经营部、李静建材（后接行业词才认） */
val RE_NAME_BIZ = Regex(
    """(?:^|(?<=[\s，,。、；;：:（()与和跟及由给向对为把的]))([\u4e00-\u9fa5]{2,3})(?=(?:建材|石材|五金|餐饮|商贸|超市|商行|经营部|门市|批发部|加工厂|工作室|诊所))"""
)

/** 角色词后只剩一个姓、紧跟英数字：名字被 OCR 吞成乱码时的补遮锚点。
 *  正常姓名后面不会紧跟字母数字，只在识别确实坏掉时命中。
 *  与 Windows 端 pdfmask._STUB_SCAN 对齐。 */
val RE_NAME_STUB = Regex(
    """(?:委托代理人|法定代理人|代理人|委托人|代表人|负责人|经办人|承办人|诉讼代理人|辩护人|律师|报案人|报警人|举报人|控告人|申诉人|申请人|被申请人|当事人|受害人|被害人|证人|见证人)\s*[:：]?\s*([\u4e00-\u9fa5])(?=[A-Za-z0-9])"""
)

/** 以这些字收尾的一定不是姓名（虚词、动词、方位词），要截掉 */
val NAME_TAIL_STOP: Set<Char> = "与和及向到在系为是已未将应称说表示签的上买卖按依等以均也就还不述了着过把被让给从对同共正出".toSet()

/**
 * 「指派本所 某姓名 律师」「本所某姓名律师」——名字写在角色词**前面**。
 * 上面那套「角色词 + 姓名」的 RE_NAME_ROLE 天生抓不到这种句式，律所公文里极常见。
 * 姓名仍要过姓氏校验，所以「本所全体律师」「本所代理律师」不会被误判成人名。
 */
val RE_NAME_BEFORE_LAWYER = Regex(
    """(?:指派|委派|指定)?\s*(?:本所|我所|所内|律所|本事务所)\s*(?:的)?\s*(?!全体|全部|所有|代理|委托|其他|每位|各位|相关|本所|我所|该所|以上|下列)([\u4e00-\u9fa5·]{2,4})\s*(?=\s*律师)"""
)
/**
 * 落款那种裸写法：「王振华 律师」前面没有「本所」，上行写的是「XX 律师事务所」。
 * 实测律师函第 2 页就是这一种，且 OCR 把「王」认成「年」——旧规则要求「本所」前缀，
 * 整条姓名一个都没命中（复核包 R-12.1-03）。只认「2~3 字 + 紧跟律师」。
 */
val RE_NAME_LAWYER_BARE = Regex(
    """(?:^|(?<=[，,。、；;：:（()\s的是和与由对及所]))([\u4e00-\u9fa5]{2,3})\s*(?=律师)"""
)
/** 标签值后面常常紧跟下一个字段名（「某派件员工号8823」），在这些词处截断 */
val NAME_CUT = listOf(
    "工号", "手机", "电话", "身份", "性别", "年龄", "邮箱", "地址", "联系",
    "关系", "职务", "部门", "签字", "日期", "单位", "公司", "学号", "班级",
)

/** 结构锚点：逗号 + 性别 + 日期（「，男，1983年」）。姓名后面紧跟这个结构 */
val RE_ANCHOR_GENDER = Regex("""[，,、]\s*[男女]\s*[，,、]\s*[0-9]{2,4}\s*[年\-/\.]""")

/** 结构锚点：逗号 + 「公民身份证号码」。姓名后面紧跟证件号是表单类文书的固定句式 */
val RE_ANCHOR_ID = Regex("""[，,、]\s*(?:公民)?身份[证正]证?(?:号码|号|件号码|件号)?""")

/** 行尾「角色残片 + 冒号 + 姓名」：OCR 常把长标签吃成单个「员」字 */
val RE_NAME_TAIL_COLON = Regex("""[:：]\s*([\u4e00-\u9fa5·]{2,4})\s*$""")

/** 称谓式姓名
 *  首字排除「生/士/先/女/与/和/及/跟」：否则「张伟先生与李静女士」的第二次
 *  匹配会从「生」开始，把「生与李静」整段当成姓名。与 Windows 端同形。
 */
val RE_NAME_HONOR = Regex(
    """(?!生|士|先|女|与|和|及|跟)([\u4e00-\u9fa5·]{2,4})(?=先生|女士|同学|老师|经理|总监)"""
)

/** 自指姓名 */
val RE_NAME_SELF = Regex(
    """(?:本人|我\s*叫|申请人|甲方|乙方|丙方|借款人|出借人|出租人|承租人)\s*([\u4e00-\u9fa5·]{2,4})(?=[，,。、；;：:\s（）()]|\$)"""
)

/** 签名 */
val RE_NAME_SIGN = Regex(
    """(?:签名|签字|盖章)\s*[:：]?\s*(?!(?:盖章|签名|签字|手续|流程|费用|日期|时间|处|齐全|完备))([\u4e00-\u9fa5·]{2,4})"""
)

/** 无标签人名（动词白名单） */
val RE_NAME_BARE = Regex(
    """(?:^|(?<=[，,。、；;：:（()！？\s的是了和与跟由对把被让给从]))([\u4e00-\u9fa5]{2,3})(?=今天|今年|昨天|明年|说|表示|称|告诉|提到|认为|觉得|问|答|拎|带|拿|提|走|来|去|打|找|笑|坐|站|给|让|向|把|被|在|整理|核对|负责|提交|填写|签字|确认|主持|汇报|参加|出示|介绍|审核|审批|办理|操作|到场|陪同|记录|统计|经手|承办|接收|递交|已经|正在|刚|也|还|就|又|都)"""
)

/** 出生日期（标签在前） */
val RE_BIRTH_LABEL = Regex(
    """(?:出生[日口目〇囗]?\s*期|出生年月日|出生年月|出生地|生\s*日|出\s*生|生于|D[O0]B|Date\s*of\s*Birth|Birth\s*date)(?:\s*[/／]\s*(?:出生日期|出生年月日|D[O0]B|Date\s*of\s*Birth|出生口期))?(?:\s+(?:DOB|Date\s*of\s*Birth))?(?:\s*[（(][^）)]{0,14}[）)])?\s*(?:是|为|于)?\s*[:：,，、]?\s*((?:[0-9]{1,2}\s*[/\-]\s*[0-9]{1,2}\s*[/\-]\s*[0-9]{4}|[0-9]{2,4}\s*[年\-/.]\s*[0-9]{1,2}\s*[月\-/.]\s*[0-9]{1,2}\s*日?|[0-9]{4}\s*年\s*[0-9]{1,2}\s*月(?:\s*[0-9]{1,2}\s*日?)?|(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\.?\s*[0-9]{1,2}(?:st|nd|rd|th)?,?\s*[0-9]{4}|[0-9]{1,2}\s+(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\.?,?\s*[0-9]{4}|[0-9]{8}|[0-9]{4}\s*年\s*[正一二三四五六七八九十]{1,3}\s*月\s*[一二三四五六七八九十廿卅]{1,4}\s*日?))""",
    RegexOption.IGNORE_CASE
)

/** 出生日期（出生在后） */
val RE_BIRTH_SUFFIX = Regex(
    """([0-9]{4}\s*[年\-/\.]\s*[0-9]{1,2}\s*[月\-/\.]\s*[0-9]{1,2}\s*日?)\s*(?:出\s*生|诞\s*辰|生(?!\s*效|产|育|成|还|活))"""
)

/** 性别 */
val RE_GENDER = Regex(
    """(?:性\s*别|性\s*别)\s*[:：]?\s*([男女])"""
)

/** 性别·逗号夹注+年龄 */
val RE_GENDER_BARE_1 = Regex(
    """[，,]\s*([男女])\s*[，,]\s*(?:今年)?\s*[0-9]{1,3}\s*(?:岁|周岁)"""
)

/** 性别·逗号夹注+年份 */
val RE_GENDER_BARE_2 = Regex(
    """[，,]\s*([男女])\s*[，,]\s*[0-9]{4}\s*[年\-/\.]"""
)

/** 性别·出生后夹注 */
val RE_GENDER_BARE_3 = Regex(
    """(?:出生|生\s*于|诞\s*辰)[^。；;，,]{0,30}[，,]\s*([男女])\s*[，,]"""
)

/** 年龄（标签） */
val RE_AGE = Regex(
    """(?:年\s*龄)\s*[:：]?\s*([0-9]{1,3})\s*(?:岁|周岁)?"""
)

/** 年龄·周岁 */
val RE_AGE_2 = Regex(
    """(?<![0-9])([0-9]{1,3})\s*周岁(?![0-9])"""
)

/** 年龄·岁 */
val RE_AGE_3 = Regex(
    """(?<![0-9])([0-9]{1,3})\s*岁(?![数])"""
)

/** 地址（标签） */
val RE_ADDR_LABEL = Regex(
    """(?:家庭住址|现住址|户口地址|通讯地址|联系地址|单位地址|邮寄地址|收货地址|户籍地址|注册地址|办公地址|居住地址|住所地|住\s*所|住\s*址|地\s*址|居住地|坐落(?=\s*[:：]))\s*址?\s*(?i:/\s*(?:Mailing\s+Address|Residential\s+Address|Address|Addr\.?|地址|住址))?\s*[:：]?\s*([^\s]{4,80})"""
)

/** 邮编：只认「邮编/邮政编码」后面的 6 位数字（单独 6 位数不乱打） */
val RE_POSTCODE_LABEL = Regex(
    """(?:邮政编码|邮\s*政?\s*编\s*码?|邮\s*编)\s*[:：]?\s*([0-9]{6})(?![0-9])"""
)

/** 地址（自由文本）
 *
 * 尾段原来只吃 30 字，「朱雀大街南段56号紫郡长安小区9号楼2单元1301室」
 * 正好在 30 字处被切断，最后「1室」原样留在页面上 → 放到 60 字，
 * 再由 RE_ANY_LABEL 截断收口。与 Windows 端 pdfmask.RE_ADDR_FREE 对齐。
 */
private const val ADDR_STREET =
    "(?:[\\u4e00-\\u9fa5A-Za-z0-9]{1,20}(?:路|街|道|巷|胡同|大道|大街)[\\u4e00-\\u9fa5A-Za-z0-9]{0,12}" +
        "|[\\u4e00-\\u9fa5]{1,10}(?:乡|镇|村|屯|组|嘎查|苏木)[\\u4e00-\\u9fa5A-Za-z0-9]{0,10})"
val RE_ADDR_FREE = Regex(
    """(?:[\u4e00-\u9fa5]{2,8}(?:省|自治区|特别行政区))?\s*[\u4e00-\u9fa5]{2,8}(?:市|自治州|地区)\s*[\u4e00-\u9fa5]{1,8}(?:区|县|市|旗)\s*$ADDR_STREET\s*[0-9]{1,5}\s*(?:号|弄)(?:[\u4e00-\u9fa5A-Za-z0-9\-\s（）()]{0,60})?"""
)

/** 地址前半截：走到行尾还没出现门牌号（「…某道路前半段」「…河北大街西段98」）
 *
 * 扫描件折行极常见，号码在下一行开头。没有号的地址单靠 RE_ADDR_FREE
 * 匹配不上，于是既不打码、也不会触发跨行承接。只在「省+市+区县+路名」
 * 四段俱全时认，误伤概率很低。与 Windows 端 RE_ADDR_HEAD 对齐。
 */
val RE_ADDR_HEAD = Regex(
    """(?:[\u4e00-\u9fa5]{2,8}(?:省|自治区|特别行政区))\s*[\u4e00-\u9fa5]{2,8}(?:市|自治州|地区)\s*[\u4e00-\u9fa5]{1,8}(?:区|县|市|旗)\s*$ADDR_STREET[\u4e00-\u9fa50-9A-Za-z\-]{0,16}"""
)

/** 只有「路名 + 门牌号」的地址（「新开北路429-2-4-11」）
 *
 * 拍照件的「省 + 市 + 区」三段常被认成「景城区」「城区」这种半截词，或者
 * 干脆落在上一行；RE_ADDR_FREE / RE_ADDR_HEAD 要求省市区路四段俱全，于是
 * 这种「只剩路名和门牌」的住址一位都匹配不上，整条住址原样留在页面上。
 * 这里再兜一道：路名 ≥2 字 + 街巷后缀 + 门牌（允许 429-2-4-11 这种连字符），
 * 并要求**同一行**里还有行政区划或住址线索（省/市/区/县/镇/村/旗/住/地址），
 * 否则正文里「道路3个」「路段5」这类说法也会被当成地址糊掉。
 * 与桌面端 pdfmask.RE_ADDR_STREET_NUM 同构。
 */
val RE_ADDR_STREET_NUM = Regex(
    """[\u4e00-\u9fa5]{2,10}(?:大道|大街|胡同|路|街|巷)[\u4e00-\u9fa5A-Za-z0-9]{0,10}[0-9]{1,5}(?:[-－—][0-9]{1,4}){0,3}"""
)

/** 路名门牌必须伴着的行政区划 / 住址线索 */
val ADDR_REGION_HINT = Regex("""[省市区县镇乡村旗]|住|地址""")

/** 只有「省 + 市」两级的住址（「某省某市住址」「某省某市」）
 *
 * 扫描件里「省 + 市 + 区 + 路」四段常缺后两段（折到下一行，或者被认成半截词），
 * 而「某省某市」这两级本身已经足够定位到人，不能不遮。上面几条规则都要求
 * 区县或路名，全都会落空。这里单独兜一道，并要求同一行有住址语境词，
 * 避免把正文里出现的「某省某市中级人民法院」这类机构名一起糊掉。
 * 与桌面端 pdfmask.RE_ADDR_PROV_CITY 同构。
 */
val RE_ADDR_PROV_CITY = Regex(
    """[\u4e00-\u9fa5]{2,6}(?:省|自治区)\s*[\u4e00-\u9fa5]{1,6}(?:市|自治州|地区|盟)"""
)

/** 缺省市级、直接「区/县 + 街道/路 + 门牌」的地址（低清扫描表格里的地址列）：
 *  云冈区新胜街道12号院 / 平城区御河东路88号东 / 新荣区花园屯乡花园屯村 */
val RE_ADDR_DISTRICT = Regex(
    """[\u4e00-\u9fa5]{2,6}(?:区|县)\s*[\u4e00-\u9fa5]{1,8}(?:街道|路|街|大道|巷)\s*[0-9]{1,5}\s*号(?:院)?|[\u4e00-\u9fa5]{2,6}(?:区|县)\s*[\u4e00-\u9fa5]{1,6}(?:乡|镇)\s*[\u4e00-\u9fa5]{1,8}村"""
)

/** 「省+市」兜底必须伴着的住址语境词 */
val ADDR_LIVE_HINT = Regex("""住|地址|现住|户籍|迁往|居住""")

/** 地址值必须像地址：「联系地址与联系方式均真实有效」这类句子要挡掉 */
val ADDR_VALUE_HINT = Regex(
    """(?:省|市|区|县|旗|镇|乡|村|路|街|道|巷|弄|[0-9０-９]{1,5}\s*号|室|楼|座|栋|幢|院|苑|园|小区|广场|大厦|公寓|单元|组|屯|胡同)"""
)
const val ADDR_VALUE_BAD_START = "即为与和均是的了在有对按理"

/** 车牌：省份简称 + 发牌机关字母 + 序号（普通 5 位 / 新能源 6 位） */
val RE_PLATE = Regex(
    """(?:[京津沪渝冀豫云辽黑湘皖鲁新苏浙赣鄂桂甘晋蒙陕吉闽贵粤青藏川宁琼][A-Z][·•\.\- ]?[A-Z0-9]{5,6})(?![A-Z0-9])"""
)

/** 折行号码：本行末尾的数字串 */
val RE_NUM_RUN = Regex("""[0-9][0-9 ]{4,}[0-9]""")
val PLATE_CONTEXT = Regex("""(?:车辆|机动车|行驶证|行车本|车主|名下|车牌号|号牌)""")
val BANK_CONTEXT = Regex("""(?:账户|账号|帐号|卡号|银行卡|储蓄|信用|尾号|余额|转账|汇款|转入|冻结|银行)""")
val PHONE_CONTEXT = Regex("""(?:手机|电话|联系方式|绑定|号码|来电)""")

/** 人名枚举 */
val RE_NAME_LIST = Regex(
    """([\u4e00-\u9fa5]{2,3}(?:、[\u4e00-\u9fa5]{2,3}){1,8})"""
)

/** 并列人名 */
val RE_NAME_CONJ = Regex(
    """([\u4e00-\u9fa5]{2,3})(?:和|与|跟)([\u4e00-\u9fa5]{2,3})"""
)

/** 带引入语的人名 */
val RE_NAME_CTX = Regex(
    """(?:同行|随行|同组|同事|另一位|另外一位|名叫|名为|叫做|分别是|包括|带着|由)\s*的?\s*([\u4e00-\u9fa5·]{2,3})"""
)

/** 任意标签词 */
val RE_ANY_LABEL = Regex(
    """(?:E\-mail|出生年月日|身份证号码|身份证件号|Email|紧急联系人|与本人关系|出生日期|出生年月|身份证号|证件号码|证件类型|手机号码|联系电话|办公电话|电子邮箱|家庭住址|通讯地址|联系地址|单位地址|邮寄地址|收货地址|户籍地址|注册地址|办公地址|居住地址|邮政编码|银行卡号|开户银行|开户名称|工作单位|婚姻状况|填表日期|入职日期|合同编号|曾用名|出生地|证件号|手机号|现住址|开户行|联系人|收件人|签收人|核验人|审核人|经办人|授权人|委托人|代理人|证明人|见证人|收款人|付款人|开户名|姓名|名字|性别|年龄|民族|籍贯|生日|手机|电话|座机|固话|传真|邮箱|地址|住址|邮编|卡号|账号|户名|单位|职务|职位|部门|岗位|学历|学位|婚否|关系|备注|签名|签字|日期|编号|序号|金额|大写|小写|配偶|父亲|母亲|子女|家属)""", RegexOption.IGNORE_CASE
)

/** 出生语境 */
val RE_BIRTH_CTX = Regex(
    """(出生|生日|生于|诞辰|DOB|birth)""", RegexOption.IGNORE_CASE
)

// ---------------------------------------------------------------------------
// 英文规则（v1.4.12.5，与 Windows 端 pdfmask.py 同名表/正则同构）
// ---------------------------------------------------------------------------

val EN_STOP: Set<String> = setOf(
    "the", "and", "of", "for", "to", "with", "from", "at", "in", "on", "by", "a", "an", "as", "or",
    "but", "nor", "so", "yet", "if", "than", "then", "this", "that", "these", "those", "there",
    "here", "when", "where", "which", "while", "who", "whom", "whose", "what", "why", "how",
    "it", "its", "he", "him", "his", "she", "her", "hers", "they", "them", "their", "we", "us",
    "our", "you", "your", "yours", "i", "me", "my", "mine", "not", "no", "any", "all", "each",
    "every", "both", "either", "neither", "some", "such", "other", "another", "same", "own",
    "more", "most", "less", "least", "many", "much", "few", "several", "one", "two", "three",
    "four", "five", "six", "seven", "eight", "nine", "ten", "first", "second", "third", "last",
    "next", "previous", "following", "above", "below", "under", "over", "between", "among",
    "through", "during", "after", "before", "upon", "within", "without", "against", "about",
    "into", "onto", "per", "via", "across", "along", "around", "behind", "is", "are", "was",
    "were", "be", "been", "being", "am", "do", "does", "did", "done", "have", "has", "had",
    "having", "will", "would", "shall", "should", "can", "could", "may", "might", "must",
    "please", "note", "see", "also", "only", "just", "very", "too", "still", "even", "ever",
    "never", "always", "often", "sometimes", "usually", "already", "almost", "quite", "rather",
    "really", "actually", "however", "therefore", "moreover", "furthermore", "nevertheless",
    "meanwhile", "otherwise", "instead", "besides", "thus", "hence", "accordingly", "regarding",
    "concerning"
)

val EN_DOC_WORDS: Set<String> = setOf(
    "agreement", "lease", "contract", "notice", "report", "section", "article", "exhibit", "schedule",
    "appendix", "addendum", "amendment", "address", "phone", "email", "ssn", "date", "birth", "gender",
    "age", "signature", "name", "title", "page", "table", "contents", "clause", "tenant", "landlord",
    "party", "parties", "rent", "deposit", "payment", "fee", "fees", "interest", "default", "liability",
    "warranty", "representation", "governing", "law", "jurisdiction", "notices", "entire", "severability",
    "counterpart", "execution", "effective", "initial", "original", "copy", "draft", "final",
    "confidential", "summary", "overview", "introduction", "background", "purpose", "scope",
    "definitions", "general", "provisions", "miscellaneous", "residential", "commercial", "employment",
    "service", "services", "purchase", "sale", "supply", "consulting", "cooperation", "memorandum",
    "understanding", "policy", "procedure", "terms", "conditions", "street", "avenue", "road",
    "boulevard", "lane", "drive", "court", "place", "terrace", "circle", "highway", "way", "apt",
    "unit", "suite", "floor", "bank", "account", "driver", "license", "social", "security", "number",
    "card", "company", "corporation", "group", "holdings", "partners", "associates", "university",
    "college", "school", "hospital", "institute", "foundation", "agency", "department", "ministry",
    "bureau", "committee", "council", "association", "society", "club", "technologies", "systems",
    "solutions", "industries", "enterprises", "ventures", "capital", "properties", "realty",
    "insurance", "trust", "fund", "office", "center", "centre", "building", "tower", "plaza",
    "january", "february", "march", "april", "june", "july", "august", "september", "october",
    "november", "december", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday",
    "sunday", "new", "old", "north", "south", "east", "west", "middle", "upper", "lower", "central",
    "greater", "united", "states", "america", "american", "york", "los", "angeles", "san", "francisco",
    "hong", "kong", "london", "paris", "tokyo", "beijing", "shanghai", "europe", "asia", "africa",
    "india", "canada", "mexico", "texas", "california", "oregon", "washington", "georgia", "virginia",
    "florida", "st", "ave", "rd", "blvd", "ln", "dr", "ct", "pl", "sq", "hwy", "pkwy", "cir", "ter",
    "associate", "manager", "director", "officer", "agent", "buyer", "seller", "witness", "client",
    "counsel", "attorney", "representative", "employee", "employer", "member", "guarantor", "borrower",
    "lender", "owner", "holder", "signer", "executor", "trustee", "beneficiary", "president",
    "secretary", "treasurer", "chairman", "chief", "head", "senior", "junior", "primary", "secondary",
    "authorized", "notary", "public", "property", "management", "late", "charge", "legal", "action",
    "small", "claims", "good", "morning", "afternoon", "best", "regards", "kind", "happy", "birthday",
    "merry", "christmas", "technical", "customer", "support", "force", "majeure", "state", "farm", "red",
    "cross", "faith", "due", "diligence", "intellectual", "move", "out", "emergency", "contact", "person",
    "direct", "line", "rural", "route", "vendor", "registered", "specialist", "assistant", "administrator",
    "coordinator", "engineer", "designer", "analyst", "resources", "human", "quality", "assurance", "success",
    "product", "software", "data", "information", "technology", "financial", "operations", "development",
    "marketing", "sales", "accounting", "finance", "compliance", "recruiting", "staffing", "miss", "mx",
    "dear", "long", "short", "high", "low", "full", "part", "real", "non", "multi", "cross", "self", "well",
    "open", "time", "profile", "record", "records", "identification", "curriculum", "vitae", "resume",
    "summary", "medical", "clinic", "patient", "form", "forms", "diagnosis", "attending", "physician",
    "doctor", "nurse", "staff", "registry", "registration", "shipping", "label", "delivery", "destination",
    "reference", "references", "skill", "skills", "education", "experience", "professional", "variations",
    "personal", "applicant", "document", "documents", "whereas", "whereof", "wherein", "thereof", "therein",
    "hereof", "hereunder", "witnesseth", "undersigned", "hereinafter", "shippinglabel", "shipto", "shipaddress",
    "curriculumvitae", "skilledin", "skilled", "java", "script", "typescript", "type", "computer", "science",
    "react", "cloud", "infrastructure", "programming", "development", "application", "web", "mobile", "engineer",
    "six", "years", "experience", "given", "names", "surname", "nationality", "passport", "sex", "dateof",
    "issue", "expiry", "mrz", "issuing", "authority", "signature", "stamp", "leasing", "property",
    "director", "executive", "chief", "officer", "managing", "referees", "available", "request",
    "availableuponrequest", "professionalsummary",
    "invoice", "invoices", "billing", "subtotal", "amount", "amounts",
    "quantity", "qty", "tax", "discount", "total", "balance", "currency", "description",
    "item", "items", "pharmacy", "preferred", "drugstore", "chemist", "prescription",
    "business", "analytics", "analysis", "economics",
    "dob", "spouse", "tel", "fax", "no", "ref", "applied", "mathematics", "statistics",
    "physics", "chemistry", "biology", "subject", "subjects", "course", "courses",
    "occupational", "history",
    "district", "permit", "credit", "code", "order", "details", "detail", "china",
    "mainland", "travel", "unified", "courtyard", "recipient", "passenger",
    "city", "province", "town", "towns", "county", "counties", "village", "villages",
    "rules", "processing", "banking", "settlement", "relationship", "occupation",
    "individual", "opening"
)

val EN_ORG_SUFFIX: Set<String> = setOf(
    "inc", "inc.", "incorporated", "llc", "l.l.c.", "llp", "l.l.p.", "ltd", "ltd.", "corp", "corp.",
    "corporation", "co", "co.", "company", "group", "holdings", "partners", "associates", "bank",
    "university", "college", "school", "hospital", "institute", "foundation", "agency", "department",
    "ministry", "bureau", "committee", "council", "association", "society", "club", "technologies",
    "systems", "solutions", "services", "industries", "enterprises", "ventures", "capital", "realty",
    "insurance", "trust", "fund", "plc", "gmbh", "sa", "nv", "bv", "lp", "pllc", "n.a.", "l.p.", "s.a."
)

val RE_HAN_AFTER_EN_ROLE = Regex(
    """(?:tenant|landlord|guarantor|buyer|seller|witness|applicant|employee|employer|borrower|lender|owner|signer|contact|name|signed\s+by)\s*[:：]?\s*([\u4e00-\u9fa5]{2,3})""",
    RegexOption.IGNORE_CASE
)

private const val EN_PARTICLE = "(?:van|von|de|den|der|del|della|la|le|du|bin|al|da|di|ter|ten)"
private const val EN_U = "A-ZÀ-ÖØ-ÞĀ-ſƀ-ɏḀ-ỿ"
private const val EN_L = "a-zà-öø-ÿā-ſƀ-ɏḁ-ỿ"
private const val EN_WORD = "(?:(?:O['’]|D['’]|Mc|Mac|Al-|El-)?[${EN_U}][${EN_L}]+(?:-[${EN_U}][${EN_L}]+)*)"
private const val EN_INIT = "[A-Z]\\."
private const val EN_CAPS = "(?:[${EN_U}]{2,}|[${EN_U}]['’][${EN_U}]+)(?:['’\\-][${EN_U}]+)*"

val RE_EN_RUN = Regex(
    """(?<![${EN_U}${EN_L}'’\-])(?:$EN_INIT|$EN_WORD)(?:\s+(?:$EN_INIT|$EN_WORD))+(?![${EN_U}${EN_L}\-])"""
)
val RE_EN_CAPS_PROSE = Regex(
    """(?<![${EN_U}${EN_L}'’\-])(${EN_CAPS}(?:\s+${EN_CAPS}){1,3})(?![${EN_U}${EN_L}\-])"""
)
val RE_EN_TITLE_CAPS = Regex(
    """(?<![${EN_U}${EN_L}'’\-])(?:(?:MR|MRS|MS|DR|PROF|HON|SEN|GOV|LT|COL|REV|SGT|CAPT|GEN|MAJ|MISS)\.\s+)+((?:${EN_CAPS}\s+){0,2}${EN_CAPS}(?:\s+${EN_CAPS}){0,3})"""
)
val RE_EN_CAPS_SINGLE = Regex(
    """(?i:(?:applicant\s+names?|employee\s+names?|full\s+names?|family\s+names?|patient\s+names?|customer\s+names?|given\s+names?|Mr\.|Mrs\.|Ms\.|Dr\.|tenant|landlord|applicant|employee|witness|name|surname|signed\s+by|contact|supervisor|superior|manager|director|officer|guardian|spouse|parent|referee|reference|emergency\s+contact))\s*[:：]?\s*([${EN_U}]{2,20}(?:['’\-][${EN_U}]+)*)(?![${EN_U}A-Za-z])"""
)
private const val EN_LABEL_PREFIX =
    "(?i:\\b(?:收件人(?:\\s*/\\s*TO)?|TO|Bill(?:ed)?\\s+To|Ship\\s+To|Sold\\s+To|" +
        "Patient\\s+Name|Applicant\\s+Name|Name|Contact|Tenant|Buyer|Seller|Recipient|" +
        "Addressee|Signer|Witness))\\s*[:：]+\\s*"
/** OCR 把首字母读成小写：收件人/TO: olivia Grant */
val RE_EN_LABEL_LOWER_FIRST = Regex(
    EN_LABEL_PREFIX + "([a-z][a-z'’\\-]{1,20})\\s+([A-Z][a-z'’\\-]{1,20}(?:\\s+[A-Z][a-z'’\\-]{1,20})?)"
)
/** OCR 把名字拆成两段：Bill To: Na than Cole */
val RE_EN_LABEL_SPLIT_WORD = Regex(
    EN_LABEL_PREFIX + "([A-Z][a-z]{1,4})\\s+([a-z]{2,5})\\s+([A-Z][a-z'’\\-]{1,20})"
)
/** 低清 OCR 把全大写姓名读成大小写混合（Applicant Name: JoHNSONSMiTH） */
val RE_EN_LABEL_MIXED = Regex(
    EN_LABEL_PREFIX + "([A-Za-z]{3,24}(?:['’\\-][A-Za-z]+)*)(?![A-Za-z])"
)
val RE_EN_TITLE = Regex(
    """(?<![${EN_U}${EN_L}'’\-])(?:(?:Mr|Mrs|Ms|Miss|Mx|Dr|Prof|Hon|Sen|Gov|Lt|Col|Rev|Sgt|Capt|Gen|Maj|Fr)\.\s+)+((?:(?:$EN_PARTICLE)\s+){0,2}$EN_WORD(?:\s+$EN_WORD){0,3})"""
)
val RE_EN_TITLE_LOWER = Regex(
    """(?:(?:Mr|Mrs|Ms|Miss|Mx|Dr|Prof)\.)\s+([a-zà-ÿ][a-zà-ÿ'’]+)\s+([${EN_U}][${EN_L}]+)"""
)
val RE_EN_AMBIG_NAME = Regex(
    """(?<![${EN_U}${EN_L}'’\-])((?:Will|May|Mark|Bill|Grace|Hope|Dawn|Summer|Autumn|Frank|Sue|Bob|Jack|Chase|Grant|Rose|Don|Pat|Nick|Skip|Wade|Penny|Ray|Guy|Cliff|Dale|Chip|Earl|Duke|Art|Dean|Gene|June|April|Joy|Faith|Victor|Miles|Pierce|Cole|Reid|Blake)\s+([${EN_U}][${EN_L}]+))(?![${EN_U}${EN_L}\-])"""
)
val RE_EN_SOLO_COMPOUND = Regex(
    """(?<![${EN_U}${EN_L}'’\-])((?:O['’][${EN_U}][${EN_L}]+|D['’][${EN_U}][${EN_L}]+|Mc[${EN_U}][${EN_L}]+|Mac[${EN_U}][${EN_L}]+|[${EN_U}][${EN_L}]+-[${EN_U}][${EN_L}]+))(?![${EN_U}${EN_L}'’\-])"""
)
val RE_EN_REVERSE = Regex(
    """(?<![${EN_U}${EN_L}'’\-])(?:Name|Applicant|Tenant|Landlord|Employee|Contact|Witness|Seller|Buyer|Guarantor|Owner|Signed\s+by|By)\s*[:：]?\s*([${EN_U}][${EN_L}]+),\s*([${EN_U}][${EN_L}]+)"""
)
val RE_EN_REVERSE_STANDALONE = Regex(
    """^([${EN_U}][${EN_L}]+),\s*([${EN_U}][${EN_L}]+)$"""
)
val RE_EN_REVERSE2 = Regex(
    """(?<![A-Za-z])(?i:cardholder\s+name|applicant\s+name|full\s+name|family\s+name|passenger\s+name|surname|cardholder|name)\s*(?:\([^)]{1,20}\)\s*)?[:：]\s*([A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'’\-]{1,}(?:\s+[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'’\-]*){0,1}),\s*([A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'’\-]*(?:\s+[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'’\-]*){0,2})"""
)
private const val RE_EN_LBL_CORE =
    "(?:cardholder(?:\\s*name)?|beneficiary|applicant(?:\\s+name)?|passenger\\s*name|" +
        "english\\s*name|patient\\s*name|customer\\s*name|contact|name)"
private const val RE_CN_LBL_CORE = "(?:姓名|持卡人|受益人|申请人|旅客姓名|英文名|联系人)"
val RE_EN_LABEL_CAPS2_BILING = Regex(
    """(?i:(?:$RE_CN_LBL_CORE\s*[/／]\s*$RE_EN_LBL_CORE|$RE_EN_LBL_CORE\s*[/／]\s*$RE_CN_LBL_CORE|$RE_EN_LBL_CORE\s+$RE_CN_LBL_CORE)\s*[:：]\s*)((?:[A-Z]{2,}(?:['’\-][A-Z]+)*)(?:\s+[A-Z]{2,}(?:['’\-][A-Z]+)*){1,3})(?![A-Za-z])"""
)
val RE_PERMIT_LABEL = Regex(
    """(?:港澳居民来往内地通行证|港澳通行证|回乡证|Mainland\s+Travel\s+Permit)\s*[:：]?\s*(H[0-9]{8})(?![0-9])""",
    RegexOption.IGNORE_CASE
)
val RE_EN_ORG = Regex(
    """(?<![${EN_U}${EN_L}'’\-])((?:[${EN_U}][${EN_L}0-9&.\-]*\s+){1,4}(?:Inc|LLC|L\.L\.C|Ltd|Limited|Corp|Corporation|LLP|Company|Co)\.?)(?![${EN_U}${EN_L}])"""
)
val RE_EN_TRIG_COMPOUND = Regex(
    """(?<![A-Za-z'’])(?:by|to|for|from|with|at|of|and)\s*:?\s+((?:O['’]|Mc|Mac|Al-|El-|D['’])[${EN_U}][${EN_L}]+)"""
)
val RE_EN_PARTICLE_NAME = Regex(
    """(?<![A-Za-z'’\-])($EN_PARTICLE(?:\s+$EN_PARTICLE){0,2}\s+[${EN_U}][${EN_L}]+(?:-[${EN_U}][${EN_L}]+)*)(?![A-Za-z'\-])"""
)
val RE_EN_INITIALS = Regex(
    """(?<![A-Za-z'’\.])(?:[A-Z]\.\s+){2,}[${EN_U}][${EN_L}]+(?:-[${EN_U}][${EN_L}]+)*(?!\.)"""
)
val RE_EN_PHONE = Regex(
    """(?<![0-9A-Za-z])(?:\+?1[\s\-\.]?)?(?!(?:800|400)[\s\-\.])(?:\(\d{3}\)\s*|\d{3}[\s\-\.])\d{3}[\s\-\.]\d{4}(?![0-9A-Za-z])"""
)
val RE_EN_PHONE_TOLL = Regex(
    """(?<![0-9A-Za-z])1[\s\-\.](?:800|833|844|855|866|877|888)[\s\-\.]\d{3}[\s\-\.]\d{4}(?![0-9A-Za-z])"""
)
val RE_EN_PHONE_INTL = Regex(
    """(?<![0-9A-Za-z])\+\d{1,3}[\s\-]?(?:\(?\d{1,4}\)?[\s\-]?){2,4}\d{2,4}(?![0-9A-Za-z])"""
)
val RE_EN_SSN = Regex("""(?<![0-9A-Za-z\-])\d{3}-\d{2}-\d{4}(?![0-9A-Za-z\-])""")
val RE_EN_SSN_LABEL = Regex(
    """(?i:\b(?:SSN|Social\s+Security(?:\s+Number)?)\b)\s*(?:\([^)]*\))?\s*[:：]?\s*(\d{3}[\s\-.]\d{2}[\s\-.]\d{4})"""
)
val RE_EN_DL = Regex("""(?<![A-Za-z0-9])[A-Z]{2}-[A-Z]\d{7}(?![A-Za-z0-9])""")
val RE_EN_DL_LABEL = Regex(
    """(?i:\bDriver'?s?\s+Licen[cs]e(?:\s*(?:No\.?|Number))?)\s*[:：]?\s*(?:[-–—]\s*)?([A-Z0-9][A-Z0-9\-]{5,17})"""
)
val RE_EN_PASSPORT = Regex(
    """(?i:\b(?:Passport\s*(?:No\.?|Number)?|PASSPORT\s*NO))\s*[:：]?\s*((?=[A-Z0-9]*[0-9])[A-Z0-9]{6,9})(?![A-Za-z0-9])"""
)
/** 中文护照标签：护照号码：E48271935 / 护照号 / Passport: E73462915 */
val RE_PASSPORT_CN = Regex(
    """(?:护照号码|护照号|护\s*照)\s*(?:/\s*(?:Passport|PASSPORT)\s*(?:No\.?|Number)?)?\s*[:：]?\s*([A-Za-z][A-Za-z0-9]{5,11})(?![A-Za-z0-9])""",
    RegexOption.IGNORE_CASE
)
/** 不动产单元号 / 宗地号 / 工号 / 学号 这类编号字段不是地址/手机号/证件号 */
val RE_EXCLUDE_VAL = Regex(
    """(?:不动产单元号|不动产单元代码|不动产单元|宗地号|不动产权证号|不动产证号|房产证号|权证号|工号|学号)\s*[:：]?\s*([0-9A-Za-z][0-9A-Za-z\-]{2,40})"""
)
val RE_EN_MRZ = Regex("""^\s*P<[A-Z0-9<]{8,}\s*$""")
val RE_EN_BANK_LABEL = Regex(
    """(?i:\b(?:Bank\s+Account|Account)\s*(?:No\.?|Number)?)\s*[:：]?\s*(\d{6,17})(?![0-9])"""
)
private const val EN_ADDR_SUFFIX = "(?i:(?:Street|St\\.?|Avenue|Ave\\.?|Road|Rd\\.?|Boulevard|Blvd\\.?|Lane|Ln\\.?|Drive|Dr\\.?|Court|Ct\\.?|Way|Place|Pl\\.?|Terrace|Circle|Cir\\.?|Parkway|Pkwy\\.?|Highway|Hwy\\.?))"
private const val EN_ADDR_UNIT = "(?i:(?:Apartment|Building|Floor|Suite|Apt|Ste|Fl|Unit|Bldg|Room|Rm|#)\\.?\\s*#?\\s*[A-Za-z0-9\\-]+)"
private const val EN_ADDR_PREFIX_CHAIN =
    "(?:(?:Flat|Room|Unit|Apartment|Apt|Suite|Ste|Building|Bldg|Block|Tower|Floor|Fl|Courtyard)\\.?\\s+[A-Za-z0-9\\-]+\\s*,?\\s*)"
private const val EN_ADDR_TAIL_SEG =
    "\\s*,\\s*(?!(?i:phone|mobile|tel|email|e-mail|name|passport|dob|date|ssn|id|gender|order)\\b)(?:[A-Za-z][A-Za-z.\\-]*\\s*){0,4}(?:[0-9]{5,6}(?:-[0-9]{4})?)?"
val RE_EN_ADDR = Regex(
    """(?<![0-9A-Za-z])(?:$EN_ADDR_PREFIX_CHAIN){0,3}(?:No\.?\s*[0-9]{1,5}|[0-9]{1,5})\s*号?\s+(?:[A-Za-z0-9][A-Za-z0-9'\.\-]*\s+){1,4}$EN_ADDR_SUFFIX(?![A-Za-z])(?:,\s*$EN_ADDR_UNIT){0,2}(?:\s+(?:[A-Z]{2}\s+)?[0-9]{5,6}(?:-[0-9]{4})?)?(?:$EN_ADDR_TAIL_SEG){0,4}(?:,?\s*(?i:China|P\.?R\.?\s*China|Hong\s*Kong|USA|UK|Canada|Singapore)\b)?"""
)
val RE_EN_ADDR_LABEL = Regex(
    """(?i:(?:\b(?:mailing|residential|current|present|permanent|home|office|work|street|billing|shipping|delivery)\s+)?(?:addres\w*|residence)\b|\badd\.|\bship\s*to\b|\bdeliver\s*to\b|\bbill(?:ed)?\s*to\b|\bsold\s*to\b|\bremit\s*to\b)(?:\s*[/／]\s*(?:地址|住址|通讯地址|办公地址))?(?:\s*[（(][^）):：]{0,12}[）)]?)?\s*[:：]\s*(.+?)(?=\s*(?i:phone|mobile|tel\.?|fax|email|e-mail|date|ssn|name|passport|dob|order)\s*[:：]|[;；|。]|$)"""
)
val RE_EN_POBOX = Regex(
    """(?<![A-Za-z0-9])P\.?\s*O\.?\s*Box\s+\d+(?:\s*,\s*(?:[A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+){0,2}))?(?:\s*,?\s*[A-Z]{2}\s+\d{5}(?:-\d{4})?)?(?![A-Za-z0-9])"""
)

}
