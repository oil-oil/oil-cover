# oil-cover 视觉规范

这份文件是 `generate_oil_cover.py` 默认传给 Gemini 的完整封面设计规范。日常使用 Skill 时不需要手动读取；只有要修改视觉标准、排查提示词遗漏或评审脚本输出时，才打开本文件。

## 核心目标

- 为配置的创作者生成稳定、清楚、干净、精致的小红书和 B 站 AI 工具实操视频封面。
- 默认方向是“真实视频证据 + Apple-like 产品视觉 + 清晰标题”。生图底图保持无人物；用户配置启用头像时，最终头像由代码确定性合成。
- 封面必须突出真实屏幕内容、可读标题、主产品 Logo、内容相关点缀和轻微空间层次。
- 参考截图默认用于提炼证据，不用于整张复刻。最终画面要像“重新设计过的实操证据卡片”，只保留能解释主题的界面信号。
- 生图模型必须一次性生成完整无人物底图。配置启用头像时，本地工具只允许执行该头像的 alpha 合成；不能本地贴字、贴 Logo、拼其他图片、裁切改版或视觉修补。

## 视觉传达导演

- 生成封面前，必须先回答：这张封面 0.5 秒内要让读者看到什么结果。这个答案就是“一眼主语”。
- 一眼主语通常来自截图里最能证明结果的区域，例如生成结果、对比结果、关键卡片、选中状态、运行成功状态或视觉成品，而不是完整工作区。
- 一眼主语必须成为屏幕区域里的最大视觉证据。辅助 UI 只能解释它，不能和它平分画面。
- **严禁假 UI 勾选清单卡片**：严禁把「白底 macOS 红黄绿小窗口 + 通用抽象图标 + `01 / 02 / 03` 绿勾文字列表」当作视觉主体，全题材彻底禁用。
- **按题材选择屏幕主证据**：
  - **工具 / 网页 / AI 生图与设计实操类**：展示视频中真实存在、最具视觉冲击力的高光成品、前后对比视图或核心工作区实操画面；仅当视频核心画面本身是高冲击力艺术成品/插画/3D 作品时，才允许极少量同源视觉元素在画框边缘轻微延展，普通软件与网页 UI 周围保持干净清爽，严禁凭空画悬浮磨砂玻璃块或无意义几何装饰片。
  - **纯文稿 / 经验复盘 / 知识方法类**：既禁用廉价绿勾清单，也严禁把长文里密密麻麻的小号正文段落保留或糊成乱码塞进浏览器窗口；改为**编辑级要点/数据高光卡片（Editorial Key-Insight / Metric Highlight Card）**——彻底替换原截图中的长段小号正文，在干净轻盈的现代文档/仪表卡窗口**顶部直接居中/左对齐呈现**视频里真实存在的 **1 个超大核心数字或核心结论 + 2–3 条极简短句大字要点**（核心大数字置于卡片最上方、上方不保留原文章正文段落），确保缩略图一眼可读、零小字正文段、零乱码、零虚构事实、零绿勾图标。
- 如果主证据本身是视觉表现力强的多卡片作品画廊或完整饱满的多栏软件工作台，优先完整放大呈现 2–3 张核心作品大卡片或饱满工作台并自然裁切边缘；原帧若在浏览器顶栏带有网址或在卡片角落带有小号定价字样，照常作为首选帧并在生图精修阶段彻底擦除网址与定价数字，绝不因此降级换用平淡单页帧。
- 如果主证据被文件列表、输入框、工作流区块、正文段落或完整窗口挤小，优先删除、裁切或弱化这些辅助信息。
- 不要为了“证据完整”牺牲手机端可见性。封面不是界面说明书，信息保真要服务点击理解。
- Gemini 的分析必须输出主视觉、辅助视觉和可牺牲信息；提示词必须写清主视觉占比和辅助信息上限。

## 硬规则

- 源截图、重建 UI 和生图底图不保留人物。移除真人画中画、摄像头气泡、人脸、头像和人物形象；限制适用于 UI 卡片、对比图、画廊样本、嵌套截图和小预览条。
- 配置启用头像时，最终封面只允许出现配置的一张透明头像，由代码在生图后合成；未启用时最终封面保持无人物。
- 创作者头像是否启用及素材路径来自用户配置；公开 Skill 默认关闭。启用时的默认布局为：3:4 宽 55%、顶部 58%、向右越界 6%；4:3 宽 38%、顶部 40%、向右越界 3%；16:9 宽 32%、顶部 40%、右侧内收 2%。
- 字体必须具备杂志/画廊编辑感层次：优先使用**高对比度杂志编辑感中文展示衬线体（如精致粗宋/明展示体，横细竖粗、字重饱满有力）**，或**粗壮现代无衬线 + 焦点词/重点行高对比展示衬线混排**，英文品牌名、模型名与核心数字可搭配高对比衬线或精致展示体，保持缩略图下的极高锐度与高级感。
- 主标题必须是绝对的第一视觉锚点。标题视觉面积要显著撑起画面核心区域（横屏左半区上下饱满、下方不留大片空洞），移动端小缩略图一眼看清。
- 长标题通过两行紧凑断行保持极大字号，不挤成一行小字。品牌标识、副标题和装饰先让位，不能靠缩小主标题容纳附加信息。验收时检查完整头像合成图及缩略图，确认主标题仍能一眼读出。
- 标题和屏幕必须落在清晰网格里，优先左对齐、居中对齐或轴线对齐，避免随机漂浮和边距混乱。
- 标题里的每个词使用什么字体、颜色、强调方式，必须在提示词里写成确定方案。
- 主标题**全部文字一律保持纯正深炭黑（`#111827` / `#1E2328`），彻底禁用蓝字或任何彩色主标题文字**（严禁把标题中任何字涂成蓝色、红色、绿色、琥珀色或其他彩色墨色）。每张封面**最多对 1 个核心焦点词或核心数字**在纯黑字后方铺一道柔和低饱和半透明手绘淡彩底带高亮（`Editorial Marker Wash`），必须明确写出高亮词、柔光底带色值与来源。
- 标题区域克制留白，不把眉标、主标、副标堆成三四层文字墙；当主标题已经包含当前品牌/模型名（如新模型评测类 `MiniMax M4 / 效果如何？`）时，主标题上方**只放干净的官方产品图形 Logo 图标（纯图标）**，绝不在 Logo 旁再重复写一遍相同的品牌/模型文字；当主标题不含品牌名时，有本地可信 Logo 资产放独立「产品 Logo 图标 + 精致小号品牌名」，无本地 Logo 资产时严格只放纯文字精致品牌词标或极简英文分类眉标（严禁编造图标，也不把字幕里的次要平台自动画成外层图标胶囊）；主标题下方配一条取自画面主色调的低饱和协调色细手绘笔刷下划线收尾。
- 装饰元素保持极度克制：普通软件工具、网页 UI 与经验复盘类封面周围画布保持纯粹干净，不凭空画悬浮磨砂玻璃块、半透几何片或光斑；仅当核心画面本身是插画/3D/艺术成品时，才允许极少量与该作品同源的前景元素微出画框。
- 标题、英文产品名、Logo 和产品标识必须在提示词里写成确定值，避免随机品牌、无关 Logo、水印和自行添加的 hashtag、感叹号；用户指定的标题保持原文。
- 背景采用**通透高级的艺术画廊微纸感浅底 + 极细建筑微网格 + 细腻柔和的非具象抽象水彩/颜料雾气晕染**：基底为精致画廊浅灰白/暖瓷白（`#F8F9FA` / `#FAF8F5`）配细腻画廊纸张微肌理与极细微网格，从真实界面或 Logo 取 1–2 个低饱和协调色相（如薄雾青瓷、浅烟蓝灰、淡暖沙色）做成无形边界的**抽象水彩/颜料雾气晕染**自然渗出在边缘与展示窗后方。**严禁任何具象自然风景与山水画元素**（0 山脉、0 山脊、0 地平线、0 松树树木、0 枝叶碎叶、0 湖面水波倒影、0 云团、0 传统国画山水意象），同时**彻底禁用塑料感的圆形紫/橙/蓝 SaaS 渐变光球**、死白无层次平涂、刺眼荧光纯蓝/紫青霓虹边角渐变、泛黄脏浊底色和高饱和功能色大面积铺底。完整档位见「封面色彩体系」。
- 背景要有细腻可感知的画廊纸感与柔和无形的抽象颜料雾气空气感，既不能退化成纯白死底或塑料圆形 SaaS 渐变球，也绝不能画出具象山水、树木或碎叶；抽象雾气晕染仅限 1–2 个邻近或协调低饱和色相柔和晕开，禁止全光谱彩虹和高饱和霓虹。
- 生图提示词必须包含这句背景层开头：`Mandatory visible background: full-canvas refined fine-art gallery light surface (#F8F9FA or #FAF8F5) with subtle tactile fine-art gallery paper grain, an ultra-fine architectural micro-grid, and delicate airy abstract watercolor/pigment mist washes of 1-2 cohesive low-saturation hues (sampled from the selected UI or logo, such as soft mist-celadon, dusty slate-blue, or pale warm sand) gently blooming along the edges and behind the showcase across 30%-45% of the canvas — strictly abstract non-figurative color-field mist wash ONLY: ZERO mountains, ZERO hills, ZERO ridges, ZERO horizon lines, ZERO pine trees, ZERO trees, ZERO branches/leaves/foliage, ZERO lakes or water reflections, ZERO clouds, ZERO literal landscape or traditional Chinese ink-painting scenery; AND ZERO generic SaaS radial gradient orbs, ZERO circular purple/orange/blue glow blobs, ZERO smooth plastic SaaS template gradients, ZERO dead flat plain white canvas, ZERO harsh fluorescent blue or neon purple-cyan corner glow, ZERO dirty yellow tint, ZERO full-spectrum rainbow.`
- 参考截图不能原样铺进封面。必须先提炼 2-3 个关键证据，再重组为干净界面；浏览器/窗口顶栏一律简化为干净无文字顶栏或仅留极简页面标题，**严禁输出任何网址域名（如 `ui.oiloil.org`、`book.oiloil.org`、`http://`、`.com`/`.org`）与定价金额（如 `99元`、`¥268`）**；删除侧栏历史列表、密麻长段小正文、无关路径、通知、状态栏、旧字幕和边缘杂讯。
- 不能生成额外展示框、白色底卡、手机框、设备壳、第二层容器或后期拼贴感。
- 禁止把历史案例、测试样例或上一次任务里的产品名、模型名、颜色名、关键词和点缀带入新任务。任何外层文字、品牌、点缀标签和强调词都必须来自当前视频、当前标题、当前字幕、当前截图或当前用户补充信息。

## 证据选择

- 有视频时先提取并判断首帧，但不要机械使用首帧。
- 首帧如果是实操界面、结果页或工具页面，可以作为屏幕证据。
- 首帧如果是标题页、片头页、纯文字页或已有封面页，只用于提炼主题、配色、字体气质和系列感，不作为最终屏幕主视觉。
- 首帧不可用时，结合字幕、口播和时间线选择 2-6 个候选关键帧，再选出最适合视觉传达的一帧。
- **选帧与清洗解耦（视觉表现力与信息饱满度优先）**：选帧阶段只看视觉冲击力、信息饱满度与主题说服力，优先选择最具视觉表现力的**多卡高光作品画廊**（如多张高颜值成品卡片并列）、**完整饱满的软件多栏工作台**、前后效果对比页或核心结果面板。
- **严禁因地址栏网址或角落小号定价字样降级选帧**：不要因为原视频帧的浏览器顶栏带有网址域名（如 `ui.oiloil.org`）或画廊卡片角落带有小号定价数字（如 `99元`、`¥268`）就放弃视觉表现力最强的最佳帧；这些局部噪音统一交由生图精修阶段干净擦除或替换为留白/纯作品展示区。选帧阶段仅需避开纯收银台/纯价格对照表、模糊过渡帧、空白加载页或毫无视觉焦点的整页密麻小号正文墙（存在更强视觉帧时）。
- 选帧时同时判断“可提炼性”：这一帧能否保留大块清晰可辨识的视觉焦点，在生图阶段擦除地址栏网址、角落定价字样与侧栏杂讯后依然直接有力地说明主题。
- 找不到合适实操画面时，说明缺口并请用户确认下一步。

## 内容归因

- 生成前必须判断主主题、主产品、承载界面和辅助品牌。
- 产品介绍、原理讲解和展示幻灯片不能自动标成“实操”“实测”或亲自体验；没有真实操作证据时使用介绍措辞或不加副标题。
- 外层标题、Logo 和产品小标记只服务主主题和主产品。
- 用户要求突出品牌时，使用清楚的官方 Logo 与公司名组合；除非用户明确要求改标题，不把品牌名追加为新标题、不重复放大同一名称，也不能因此挤小原主标题。品牌与主标题在头像合成后都须完整可见。用户指定的新配色优先于参考截图配色。
- 截图里的承载工具、浏览器、编辑器、聊天框或发布环境默认只作为屏幕证据，不自动升级成联合品牌。
- 辅助品牌与次要平台（如 B 站、抖音、小红书）在非平台专项教学题材中，严禁自动画成外层 Logo 图标胶囊或贴片，除非用户明确要求或通过 `--logo` 传入。
- Claude Code、Codex、Cursor、OpenAI 等产品相关内容可以说明“实操 / 体验 / 工作流”，不要暗示官方合作。

## 构图规则

### 3:4 竖屏

- 必须是 exact 3:4 portrait cover，接近 1080x1440 的竖向构图；脚本 API 尺寸默认使用 `960x1280`。
- 标题更集中、更大，手机信息流里先看见标题再看见屏幕。
- 主标题每行横向铺满安全区宽度的约 92%-96%，每行字高约占画面高度 13%-17%，行距紧凑扎实（约 1.05-1.15）；严格断成两行超大编辑级展示字（常规每行 3-5 个汉字，或 A 类评测第一行放简短模型/产品名 ≤ 14 字符 + 第二行 4-6 个汉字），绝不要一行小字。
- 标题块建议放在上方 8%-44% 区域，屏幕块建议放在下方 44%-96% 区域。
- 屏幕默认放大到画面下半部，约占画面高度 54%-68%，可只露出 80%-95%。
- 标题和屏幕要通过轻微重叠、轴线、界面状态、选框或光标形成同一套画面秩序。
- 竖版在细下划线下方可按需保留 1 行极简小副标（如 6-10 字短语）平衡上下呼吸空间，上方按主标题是否已含品牌名分别放置「纯图形 Logo 图标」或「Logo + 小号品牌字标」（无 Logo 时纯文字词标/分类眉标）+ 两行超大主标题，不堆叠多余眉标或小标签墙，也不在主标题已含品牌名时重复写第二遍品牌文字。

### 4:3 横屏

- 必须是 exact 4:3 horizontal cover；脚本 API 尺寸默认使用 `1280x960`。
- 这是 B 站首页推荐主封面，也是 `video-publisher` 默认上传给 B 站的源文件；B 站当前建议尺寸至少 `1200x900`。
- 标题必须作为绝对的第一视觉锚点，明显放大一档，绝不能缩成左侧偏小的一块而在下方留下大片空洞。
- 标题和屏幕都要足够大，横版建议左侧标题区约占画面宽度 48%-54%，右侧屏幕证据约占画面宽度 46%-52%，两者可轻微重叠。
- 横版主标题每行字高约占画面高度 **20%-26%**，每行尽量撑满左侧标题列宽度的约 90%-96%（约占整张画布宽度的 44%-50%），行距紧凑扎实（约 1.05-1.15），顶部品牌锚点 + 两行超大主标题 + 下划线整体占据左侧高度的 **58%-72%** 并于左半区垂直居中平衡，彻底消除标题下方空荡空白；严格断为 2 行（常规每行 3-5 个汉字，或 A 类评测第一行放简短模型/产品名 ≤ 14 字符 + 第二行 4-6 个汉字）。
- 屏幕可以更完整，保留清楚的浏览器、工具界面或编辑级要点高光卡证据。
- 标题区在横屏左侧保持极简高张力大字构图：上方独立品牌锚点（主标题已含该品牌/模型名时仅放干净的官方图形 Logo 图标，绝不重复写同名文字；主标题不含品牌名时，有 Logo 资产放「Logo + 精致小号品牌名」，无 Logo 资产放纯文字精致品牌词标或极简英文分类眉标，严禁编造图标）→ 中间两行 **100% 纯深炭黑**超大高对比展示衬线/混排主标题（仅在至多 1 个焦点词后方铺柔和低饱和淡彩底带高亮，0 蓝字/彩字）→ 低饱和协调色细手绘笔刷下划线；横屏不强塞多余眉标、冗长副标题或次要平台图标胶囊墙。
- 屏幕周围画布保持干净利落：普通工具、网页 UI 与复盘类严禁凭空画悬浮磨砂玻璃块或无意义装饰几何片；仅当核心画面本身为插画/3D/艺术成品时才允许极少量同源前景元素在画框边缘轻微延展。

### 16:9 B 站个人空间伴随版

- 必须是 exact 16:9 horizontal cover；脚本 API 尺寸默认使用 `1280x720`。
- 这是 B 站个人空间伴随版，不作为默认上传源；B 站发布默认上传独立生成的 4:3 首页主封面。
- 标题必须作为第一视觉锚点，屏幕证据保持大且可读；利用额外横向空间延展背景和次要画面。
- 标题区建议约占画面宽度 42%-50%，屏幕证据约占画面宽度 50%-58%，两者可轻微重叠。
- 主标题每行字高约占画面高度 **20%-26%**，行距紧凑扎实，严格断为 2 行（常规每行 3-5 个汉字，或 A 类评测第一行放简短模型/产品名 ≤ 14 字符 + 第二行 4-6 个汉字），让两行超大字饱满撑起左侧视觉重心（占左侧高度 58%-72%）。
- 构图要兼顾 B 站信息流缩略图：标题、产品标识和关键结果远离边缘，主证据在缩小后仍能被识别。

## 屏幕物件

- 默认使用一个可见屏幕或浏览器物件，裁切边界来自画布边缘、安全区或隐形遮罩。
- 默认给屏幕一个轻微 3D 透视倾斜：subtle perspective tilt about 5-12 degrees，像从侧面略微看过去、一边离视线更近，制造视差立体感与景深；保留左上角浏览器/窗口边缘，保持 UI 文字清晰可读。
- 默认不要把完整屏幕物件居中完整放进画面。封面里的屏幕必须至少有一侧被画布边缘、安全区或隐形遮罩裁切，只露出 80%-95%，让画面有取景感和空间层次。
- 保留左上角浏览器或窗口边缘，右侧、底部或角落必须优先被画布裁掉；只有用户明确要求完整截图时，才完整显示屏幕物件。
- 透视幅度保持克制：只用轻微倾斜，避免极端斜切、鱼眼、扭曲和大角度旋转；正放 0 度和夸张透视都不是默认。
- 截图物件可以比安全区大 110%-160%，通过越界和裁切制造层次。
- 不要生成折角、卷页、厚设备边、黑色厚阴影、额外底卡或随机漂浮窗口。

## 截图提炼与去噪

- 生图阶段默认要整理截图，让封面更清楚。不要把参考截图当成完整背景、完整网页或完整 App 截图复刻。
- 每张封面只保留 2-3 个核心证据，例如产品名、当前 Agent 名称、运行状态、关键按钮、结果卡片、终端命令、选区、光标或一小段能说明流程的代码。
- 2-3 个核心证据必须有主次。第一个核心证据默认是主证据，必须占屏幕内容区 55%-75%；其他证据合计最多占 15%-30%。
- 当主证据是结果卡片、封面缩略图、图片画廊或对比样本时，不要把它们缩成完整工作区里的小图。必须放大为可读的主画廊，可以裁掉周边 UI。
- 在 3:4 竖版里，如果主证据是横向多卡片画廊，不要为了完整显示所有样本而把它们塞成小缩略图。必须根据手机端可读性选择保留数量；必要时裁切画廊边缘，或删除文件列表、工作流区块等辅助 UI。
- 允许重写界面布局，把真实截图里的核心证据提炼成干净的浏览器窗口、局部面板、流程卡片或结果摘要，但不能改掉主题和产品归因。
- 允许放大核心标题、终端、按钮、选区、光标、代码片段或关键卡片，让它们成为屏幕区域里最容易读到的信息。
- 生图精修阶段保持所选多卡作品画廊或完整工作台的视觉原貌、布局层次与色彩氛围不变，仅做精准清洗：必须彻底清空浏览器及卡片内所有顶栏地址栏域名与网址（简化为干净无文字顶栏或仅留极简页面标题，零 `.org`/`.com`/`.app`/`http://`），并将任何卡片角落的定价标签、价格数字与商业买断文案（如 `99元`、`¥268`、`$39`、`一次买断`）干净擦除或替换为留白/纯作品展示区；同时删除顶部密集筛选药丸、侧栏历史列表、完整长文段落、无关文件路径、时间戳、系统状态栏、底部字幕、人像气泡、通知、杂乱边缘和所有在缩略图下会糊成乱码的小字。
- 纯文稿或经验复盘类视频（无强视觉软件作品界面时），把内容重构为**编辑级要点/数据高光卡片**：彻底替换原参考图里的长段正文，在干净现代文档/仪表卡窗口**最上方直接展示**视频真实存在的 **1 个超大核心数字/核心结论 + 2–3 条大字极简短句要点**（上方不保留原网页文章段落），确保每个汉字清晰锐利无乱码，绝不出现假绿勾清单，也绝不塞入密密麻麻的小号段落墙。
- 重建结果卡片、对比卡片或图库样本时，不要生成真人照片墙、头像列表或人物预览图；使用抽象界面、图表、封面卡、代码块或产品状态替代。
- 如果原截图信息很多，优先使用“局部放大 + 少量关键卡片 + 空白留白”的方式重组，不要追求完整还原。
- 必须保留真实实操感、产品识别和关键操作逻辑。
- 不要生成假 UI，不要乱改关键文字，不要把真实流程改成无关页面。
- 命令、参数、API 名称和执行结果必须逐字来自当前证据；截图中没有或看不清时省略，不凭工具名称补出看似合理的命令。

## 封面色彩体系

- 封面的外层设计色分三层：画廊微纸感与抽象水彩雾气底纹、纯黑焦点词背后的柔边淡彩底带与细笔刷下划线、纯深炭黑文字墨色。三层必须合成一套有意图的高级画廊编辑配色方案，不是各自随机取色。
- **画廊微纸感浅底与极细微网格**：以通透高级的艺术画廊浅灰白/暖瓷白（`#F8F9FA` / `#FAF8F5`）为基底，叠加细腻画廊纸张微肌理（subtle tactile fine-art gallery paper grain）与极细建筑微网格（ultra-fine architectural micro-grid），避免死白无层次平涂，禁止泛黄脏浊旧纸滤镜。
- **非具象抽象水彩/颜料雾气晕染**：从选定界面、作品或 Logo 取 1–2 个低饱和协调色相（如薄雾青瓷、浅烟蓝灰、淡暖沙石色；不把固定金灰配色写死当通用模板），做成柔和无形、空气感细腻的**抽象水彩/颜料雾气晕染**，自然漫延在画布边缘与展示窗后方，覆盖约 30%-45% 画面。**严格保持非具象色域雾气，0 山脉、0 山丘、0 山脊、0 地平线、0 松树/树木、0 枝叶/碎叶、0 湖面水波、0 云团、0 传统国画山水意象**；同时**彻底禁止塑料感的圆形紫/橙/蓝 SaaS 渐变光球、刺眼荧光纯蓝/紫青霓虹边角渐变、全光谱彩虹与高饱和功能色大面积铺底**。
- **前景元素克制边界**：普通软件工具、网页 UI 与经验复盘类封面周围画布保持彻底干净，严禁凭空画悬浮磨砂玻璃块、半透几何片或无意义光斑；仅当核心画面本身是插画/3D/艺术成品时，才允许极少量与该作品同源的元素在画框边缘轻微延展。
- **纯黑字 + 柔边淡彩底带与细笔刷下划线协同**：主标题**全部文字一律保持纯正深炭黑（`#111827`，严禁蓝字或任何彩色文字）**；唯一焦点词后方的柔和低饱和半透明手绘淡彩底带（如淡香槟暖沙 `#F4E4CE`、薄雾青瓷 `#DAE8E2`、柔和冰雾蓝 `#DFE8F2`）与第二行下方的低饱和协调色细手绘笔刷下划线保持同色系呼应；禁止彩色标题文字、实心矩形色块、荧光黄廉价马克笔块、默认刺眼高饱和纯蓝（`#2563EB`）粗下划线、实心彩色胶囊框或土味促销色块包裹标题。
- 调色约束只管外层设计色：背景、标题淡彩底带与细笔刷下划线、小标记。屏幕证据内部的真实作品与 UI 原色不受限制，真实画面该什么色就什么色。
- 颜色的气质基准：兼具 Apple 官网的克制秩序与高端艺术画廊/设计杂志编辑封面的空气感与纸面高级质感。

## 背景和阴影

- 背景顺序：画廊浅灰白/暖瓷白底（`#F8F9FA` / `#FAF8F5`）、细腻画廊纸张微肌理、极细均匀建筑微网格、柔和无形的抽象水彩/颜料雾气晕染层（1–2 个低饱和协调色相）。
- 网格要细、浅、均匀，在留白区域肉眼隐约可见，不喧宾夺主，也不被大块死色冲掉。
- 抽象颜料雾气层从选定真实界面或 Logo 取色相，调成通透低饱和的无形水彩雾气晕染，覆盖约 30%-45% 画面；**严禁出现任何具象山水风景（山脉、丘陵、山脊、地平线、松树、枝叶、湖面、云团、国画山水），也严禁出现塑料感的圆形紫/橙/蓝 SaaS 渐变光球**。
- 禁止死白平涂画布、圆形 SaaS 渐变光球、刺眼荧光蓝/紫青霓虹边角渐变、脏黄滤镜、复杂科技坐标线或过度发光。
- 屏幕阴影默认使用清爽浅阴影：主阴影接近 `0 18px 44px rgba(30,35,40,0.10)`，接触阴影接近 `0 4px 12px rgba(30,35,40,0.06)`。
- 避免厚重黑影、强烈投影、大面积脏灰阴影、霓虹发光和悬浮过高的夸张阴影。

## 字体和标题

- **杂志/画廊编辑感字体气质（高对比展示衬线 / 衬线混排）**：告别呆板普通黑体，主标题优先采用以下两种高质感排版方式之一（根据题材气质自然匹配，且两种都必须字重饱满、笔画有力，缩略图下锐利可读）：
  1. **高对比度杂志编辑感中文展示衬线体（Editorial High-Contrast Chinese Display Serif）**：横细竖粗、字重厚实有雕塑感的精致现代粗宋/明展示体（如思源宋体 Heavy / 杂志封面粗标宋气质），适合复盘、设计审美、网页质感与方法论封面；
  2. **粗壮现代无衬线 + 重点词/重点行高对比衬线混排（Heavy Geometric Sans + Display Serif Accent Mix）**：基底行使用饱满现代无衬线粗黑体（Apple PingFang SC Heavy / SF Pro Display Bold），而核心焦点词、核心数字或重点行改用高对比度展示衬线体形成鲜明设计张力，适合开发工具、多 Agent、AI 实操类封面。
- 严禁使用纤细无力的正文小宋体、凌乱书法体、综艺花字、卡通字、手写体、廉价荧光发光描边或 3D 金属立体字。
- 字体最多 2–3 种层次：超大高对比编辑感主标题（衬线或黑衬混排）、精致小号品牌词标/分类眉标、可选极简副标题。
- 中英文与数字混排要统一视觉重量、基线对齐、深色对比度和紧凑行距（line-height 约 1.05–1.15）。
- **第一原则：直白。** 越直接越好。第一眼说清「是什么 + 怎么样」或「干什么 + 什么结果」。不绕弯、不卖关子、不抖机灵、不写抽象概念、不写隐喻、不写悬念。说不清就改。
- **按类型放品牌名**：
  - **A 类（新模型/新工具评测）**：短名 ≤14 字符直接占第一行，第二行直给发问或判断：`MiniMax M4 / 效果如何？`、`Nano Banana 3 / 实测怎么样？`。顶部只放纯 Logo 图标，不重复写品牌字；无资产留白，不编图标。
  - **B 类（痛点/方法/复盘，或品牌名 >14 字符）**：顶部 `Logo + 小字标` 解耦（无资产时纯文字词标/分类眉标，不编图标）。主标题两行直说问题或结果，默认 `2 行 × 4-5 字`：`AI写网页 / 少点AI味`、`AI做官网 / 更有艺术感`。
  - 不堆三四层文字墙，不把次要平台画成图标胶囊。横屏两行超大标题占画布高 20%-26%、左半区高 58%-72%；竖版 `3:4` 需要时在笔刷下加 1 行极简小副标。用户指定原文保留，只断行。
- **正反对照**：错 `成本仅1/5 / 真实项目实测`、`不只快一点 / 深度重构体验`；对 `MiniMax M4 / 效果如何？`、`AI写网页 / 少点AI味`。
- **直接禁用（副标题不补救）**：绕弯子、反转短语（`不只 X`）、悬念句、隐喻、抽象概念；缺参照物的悬空数字/分数；空洞模板副行（`真实项目实测`、`硬核深度实测`、`创意新玩法`、`全流程实战`、`保姆级指南`）。
- **一眼看懂自检（定稿硬门槛）**：两行连读一遍。要停半秒想「这啥意思」就是绕了，立刻改直白。缩略图 1 秒看懂才定稿。
- 定稿主标题只保留一套断行指令。逐行连接后必须与定稿原文一致，不因关键词高亮、chip 或小标签重复标题词；强调词跨行时只在原有字形上分段加样式，不另写一份。
- 可以加一句短副标题，明显小于主标题，只补一个动作、判断或边界，不写解释段落。当用户要求”只要标题””不需要副标题”时，外层只保留主标题。
- 标题装饰和副标题不是一回事。副标题可以解释内容，标题装饰负责让标题区域更有视觉层次，例如克制的单焦点词高亮、细笔触下划线或极简眉标。
- Agent 自拟文字不使用夸张词、感叹号或 hashtag，不堆 3 个以上小标签；用户已经指定的标题原文优先。
- 如果用户说”不需要描述文字””只要标题””不要小标签”，外层只允许出现主标题。

## 关键词和点缀

- **唯一允许的焦点词高亮手法——纯黑字 + 背后柔和低饱和淡彩底带高亮（`Editorial Marker Wash`，每张封面最多高亮 1 个核心词或数字，如 `10万粉`、`少点AI味`、`多Agent`）**：
  - **主标题全部文字一律保持 100% 纯正深炭黑（`#111827` / deep obsidian ink），彻底禁止蓝字、红字、绿字、琥珀字或任何彩色主标题文字**（STRICTLY NO colored headline text — ZERO blue text, ZERO cobalt/red/green/amber/purple ink on any headline characters）。
  - 外部绝不套任何圆角胶囊框、实心矩形色块、按钮边框或爆炸放射线（**NO pill capsule, NO solid opaque rectangle block, NO bordered badge/button box around title text, NO comic impact ticks**）。
  - 仅在唯一选定的焦点词/数字后方，直接铺一道**极柔和、低饱和、与画面同色系协调的半透明手绘水彩/记号笔淡彩底带（Editorial Marker Wash）**（如淡香槟暖沙 `#F4E4CE`、薄雾青瓷 `#DAE8E2` 或柔和冰雾蓝 `#DFE8F2`），自然柔边贴合字形无硬边框，前景文字保持 100% 锐利纯深炭黑 `#111827`，并搭配第二行下方一条呼应色低饱和细手绘笔刷下划线收尾（严禁廉价荧光黄马克笔块、高饱和促销红底块、蓝色文字或土味发光描边）。
- 装饰必须来自内容逻辑，保持极简克制；普通软件/网页 UI 周围不画悬浮磨砂玻璃块或无意义装饰片，也不把字幕里的次要平台画成外层图标胶囊。
- 点缀里的文字、品牌名、模型名和小标签只能来自当前内容归因。不要使用历史测试案例里的固定词。
- 坐标点、玻璃标签和悬浮说明框容易显乱，默认不加入。

## Logo 和参考素材

- 有产品 Logo 文件时，把 Logo 作为参考资产说明，并要求保留产品识别。
- 如果主产品能从标题、主题、字幕或截图里明确识别，并且 `product-assets.md` 有对应 Logo，默认必须把这个 Logo 作为参考图传给生图模型。
- 生图提示词必须要求使用参考 Logo 的真实形状和比例，不要让模型重新发明、简化、替换或用相似符号代替产品图标。
- 当主标题已经包含当前品牌或模型名（如 `MiniMax M4 / 效果如何？`）时，主标题上方**仅渲染干净的独立官方图形 Logo 图标（icon-only）**，严禁在 Logo 旁重复渲染与主标题相同的品牌或模型文字。
- 没有独立本地 Logo 文件时，外层品牌锚点严格使用**纯文字精致品牌词标或极简英文分类眉标**（STRICTLY NO icon, NO symbol, NO invented logo mark next to the text），绝不让生图模型凭空编造任何图标或符号，也不把次要平台画成外层图标贴片。
- Logo 可以做成标题上方小锚点或屏幕附近微标，不要做成大型品牌广告。
- 用户提供的图片素材要归档后使用，并在 sidecar 记录原始来源和归档路径。
- 产品资产清单见 `product-assets.md`。

## 提示词要求

- 提示词要完整、明确、少重复。可以发挥，但必须覆盖画幅、标题、参考图、背景层、单一屏幕物件裁切、截图提炼与去噪、阴影、文字方案、点缀方案和少量禁止项。
- 背景层、屏幕裁切、截图提炼与去噪、阴影、文字方案、点缀方案都要单独写清。
- 提示词必须单独写清标题装饰：装饰放在哪里、强调哪个词、使用什么材质或小字、为什么和当前内容有关。
- 提示词必须明确写出“从参考截图提炼哪些信息”和“删除哪些干扰信息”。如果只写 preserve / crop / clean，力度不够。
- 最后放一行 `Avoid`，控制最容易出错的内容。
- 不限制固定行数。优先保留能影响成图稳定性的具体构图信息、标题字号关系、点缀关系和质检约束，避免堆叠空泛形容词。

## 自动质检、审美自检门禁和返工

- 脚本生成完成不代表视觉验收通过。执行 Agent 必须用多模态视觉逐张盲审最终图，并将结论写入生成记录；没有实际看图时不宣称通过。
- **审美自检门禁（硬校验 3 问）**：每张封面盲审必须明确回答以下 3 个问题，**任一为否必须直接重做**：
  1. 有没有画成廉价勾选清单（白底 macOS 红黄绿窗口 + 抽象图标 + `01 / 02 / 03` 绿勾列表）、密麻乱码正文墙，或出现假图标/悬浮磨砂玻璃块/域名网址/定价数字泄露？
  2. 主标题是否足够大（横屏左半区上下饱满、小缩略图一眼看清）、**全部主标题文字 100% 纯深炭黑（0 蓝字、0 彩字）**、具备杂志编辑感高对比展示衬线张力且最多仅对 1 个焦点词在黑字背后铺柔边低饱和淡彩底带高亮，同时品牌识别准确干净（主标题已含该品牌/模型名时顶部仅放纯图形 Logo 不重复写第二遍品牌文字；未含时清晰还原 `Logo + 小号字标`；无资产时纯文字不造假标、不乱加次要平台图标胶囊）？
  3. 背景是否为精致艺术画廊微纸感浅底 + 极细建筑微网格 + 细腻柔和的非具象抽象水彩/颜料雾气晕染（0 山脉/松树/枝叶/湖面等具象山水画，0 塑料紫橙蓝圆形 SaaS 渐变光球），去掉标题后视觉主体仍有清晰设计感？
- 必须修复的事实与交付错误：标题、产品归因、Logo、型号或数字错误，主标题过小或不可读，网址/价格泄露，缺少要求的画幅，底图出现人物，配置启用的头像缺失，出现违禁导流词。原帧带有地址栏网址或角落定价字样时，保持核心画面不变并在生图精修阶段彻底擦除或替换为留白/纯作品展示区；仅当纯价格对照表无法剥离时才换帧。
- 触发审美自检门禁或事实错误时，针对失败画幅立即定位根因并优化提示词重生成（保留成功的标题、产品归因与有效参考图），确认全部画幅达标再交付。
- 用户明确选择某一已有版本后，以该版为准。保留对应图片和提示词，停止未选版本的生成，不再以通用风格偏好替换用户选择。

## 提示词骨架

```text
Use case: ads-marketing.
Asset type: <Xiaohongshu exact 3:4 portrait cover / exact 4:3 horizontal primary cover for Xiaohongshu and Bilibili homepage recommendations / Bilibili exact 16:9 personal-space companion cover>.
Input images: Image 1 is the selected real screen evidence frame. <If a verified logo reference is supplied: Image 2 is the product logo. Otherwise: No logo image is supplied — do not draw or invent any icon or emblem.>
Primary request: Create one complete person-free Apple-like editorial AI tool tutorial base cover. Preserve real product identity and tutorial evidence. Remove person, webcam bubble, old subtitles, domain URLs, pricing figures, and unrelated clutter. <If creator portrait is enabled, deterministic local code adds it after generation; otherwise keep the final cover person-free.>
Content attribution: main topic is "<主主题>"; main product is "<主产品>"; host interface is "<承载界面或无>"; supporting brands are "<辅助品牌或无>".
Title text: "<主标题>" with exact line breaks "<换行方案>"; optional short subtitle "<可选副标题，横屏默认省略>" clearly smaller than the main title; <If logo supplied AND the main title already contains the brand/model name: clean standalone verified graphic logo icon ONLY above the title — STRICTLY DO NOT repeat the brand or model name text beside the logo. If logo supplied AND the main title does NOT contain the brand name: small independent brand mark lockup "<主产品名>" with the supplied logo above the title. If NO logo supplied: text-only refined brand wordmark or minimal uppercase category kicker "<纯文字品牌名或分类眉标>" above the title — STRICTLY NO icon, NO symbol, NO invented logo mark>.
Composition: <标题位置、屏幕位置、品牌锚点位置> with strict editorial alignment and commanding thumbnail hierarchy. In 4:3/16:9 landscape, left 48%-54% is dominated by the oversized 2-line headline vertically balanced across 58%-72% of left-column height (each line spanning ~90%-96% of the left title column, cap height 20%-26% of canvas height, tight line-height ~1.08), leaving zero awkward empty void below.
Local portrait composite guard: keep the generated base entirely person-free; do not draw a portrait, silhouette, placeholder, empty card, webcam bubble, avatar, mascot, or character.
Mandatory visible background: full-canvas refined fine-art gallery light surface (#F8F9FA or #FAF8F5) with subtle tactile fine-art gallery paper grain, an ultra-fine architectural micro-grid, and delicate airy abstract watercolor/pigment mist washes of 1-2 cohesive low-saturation hues (<如 soft mist-celadon / dusty slate-blue / pale warm sand>, sampled from <真实界面或 Logo 来源>) gently blooming along the edges and behind the showcase across 30%-45% of the canvas — strictly abstract non-figurative color-field mist wash ONLY: ZERO mountains, ZERO hills, ZERO ridges, ZERO horizon lines, ZERO pine trees, ZERO trees, ZERO branches/leaves/foliage, ZERO lakes or water reflections, ZERO clouds, ZERO literal landscape or traditional Chinese ink-painting scenery; AND ZERO generic SaaS radial gradient orbs, ZERO circular purple/orange/blue glow blobs, ZERO smooth plastic SaaS template gradients, ZERO dead flat plain white canvas, ZERO harsh fluorescent blue or neon purple-cyan corner glow, ZERO dirty yellow tint, ZERO full-spectrum rainbow.
Colour system: refined fine-art gallery light surface (#F8F9FA or #FAF8F5) with subtle paper grain and delicate non-figurative abstract watercolor/pigment mist washes of <1-2 个低饱和协调色相>, paired with 100% pure deep charcoal (#111827) editorial headline typography across ALL characters (STRICTLY NO colored headline text — ZERO blue text, ZERO cobalt/red/green/amber/purple ink on any headline glyphs), ONE restrained focal-word highlight on "<唯一焦点词或数字>" using ONLY a soft feathered low-saturation semi-transparent hand-brushed pastel wash behind the pure #111827 glyphs (Editorial Marker Wash, e.g. warm pale champagne #F4E4CE, soft mist-celadon #DAE8E2, or muted pale ice-slate #DFE8F2 — cohesive with the mist palette), and one thin low-saturation harmonious hand-painted brush underline under line 2 — strictly NO colored headline text, NO solid opaque rectangle block, NO pill capsule, NO bordered box/button around title text, NO cheap fluorescent yellow highlighter block.
Screen crop plan: one visible tilted browser or clean modern window; show about 80%-95% tilted at a subtle 5-10 degree 3D perspective; right and bottom edges naturally clipped by the canvas border; top-left window corner crisp with a clean minimal header bar (NO URL domain text, NO pricing tags). Keep surrounding canvas completely clean — strictly NO floating frosted-glass bars, NO decorative translucent rectangles/shards, NO random geometric blocks (only when the core screen itself is an illustrated/3D artwork may tiny organic continuity touch the frame edge).
Screenshot distillation plan: never replace real evidence with a fake white macOS checklist window, generic abstract icons, or "01/02/03" green-check bullet cards, and never paste dense tiny unreadable article paragraphs into a window. <For tool/web/visual videos: preserve the rich multi-card showcase gallery (2-3 large, crisp artwork/webpage cards side by side) or complete multi-pane software workspace from Image 1 large and legible inside the tilted frame, while cleanly erasing ALL browser/sub-card domain URLs and ALL corner pricing/currency figures or purchase copy (e.g. 99元, ¥268, $39, 一次买断) and replacing those price spots with clean whitespace or pure visual content. For pure-text/experience-review videos: completely REPLACE all raw article prose paragraphs from Image 1 with a clean Editorial Key-Insight / Metric Highlight Card whose oversized real hero metric or core verdict sits immediately at the TOP of the card window, followed by 2-3 large, crisp short-phrase takeaways (ZERO copied prose paragraphs above the hero metric, zero garbled small body text, zero green checkmarks).> Remove all domain URLs, pricing figures (¥/$/元), dense filter pills, sidebars, long transcripts, old subtitles, avatars, and tiny noisy text.
Visual communication plan: one-glance subject is <0.5 秒内要读者看到的核心作品、对比结果或高光数据结论>; primary evidence is <核心视觉主体>; make it occupy <60%-80%> of the showcase frame area; supporting evidence is <极简辅助界面信号> and must stay below <15%-25%>; sacrifice <URL、定价卡、侧栏、密麻小正文> if it crowds the primary visual.
Shadow plan: screen object only, clean light graphite shadow close to `0 18px 44px rgba(30,35,40,0.10)` plus soft contact shadow close to `0 4px 12px rgba(30,35,40,0.06)`.
Text style: Oversized, commanding magazine-editorial Chinese typography across strictly 2 tight lines (landscape cap height 20%-26% of canvas height, spanning ~90%-96% of left title column; portrait cap height 13%-17%, spanning ~92%-96% of safe width) — use either <high-contrast bold editorial Chinese display serif (heavy vertical strokes, crisp horizontal strokes) across the headline> OR <heavy modern geometric sans-serif (PingFang SC Heavy / SF Pro Display Bold) paired with bold high-contrast display serif on the focal word/number "<焦点词>">; EVERY character of the main title MUST be 100% pure deep charcoal (#111827) with ZERO blue or colored headline ink; crisp, heavy stroke weight legible at small mobile thumbnail size (strictly NO thin weak body serif, NO cartoon/calligraphy font, NO 3D bevel or glow stroke).
Title decoration: keep 100% of main title glyphs pure deep charcoal (#111827, ZERO blue/colored text); apply ONE restrained Editorial Marker Wash behind "<唯一焦点词或数字>" only (a soft feathered, low-saturation, semi-transparent hand-brushed pastel wash behind the black glyphs — NOT a solid rectangle, NOT a pill capsule, NOT a bordered box), add one crisp thin low-saturation hand-painted brush underline under line 2, and place the <standalone graphic logo icon ONLY with ZERO repeated brand/model text beside it (when main title already contains the brand/model name) OR logo + refined brand name (when main title does NOT contain the brand name) OR text-only brand wordmark / minimal category kicker with ZERO icon (when no logo supplied)> cleanly above line 1 aligned to the title grid; do NOT add unrequested secondary platform icon pills (Xiaohongshu/Bilibili/Douyin) below the title.
Avoid: colored headline text, blue or cobalt headline text, red/green/amber headline characters, duplicated brand or model name text beside the logo when the main title already contains it, figurative landscape background, mountains, hills, ridges, horizon lines, pine trees, trees, branches, leaves, foliage, lakes, water reflections, clouds, traditional Chinese ink-painting scenery, generic SaaS radial gradient orbs, circular purple/orange/blue glow blobs, plastic SaaS template gradients, floating frosted-glass bars or translucent decorative blocks in empty canvas space, invented fake brand icon or symbol when no logo is provided, unrequested secondary platform icon pills, small timid headline with large empty void below, browser URL domain text (e.g. .org/.com), pricing tags or currency figures (¥/$/元), dense tiny unreadable garbled body text wall, fake macOS checklist UI window with "01/02/03" green-check bullet lists, dead flat plain white canvas, harsh fluorescent pure blue or neon purple-cyan corner gradients, cheap fluorescent yellow highlighter block, solid opaque rectangle or pill capsule or bordered box around title text, dirty yellowish tint, comic impact ticks or burst lines, thin weak hairline font, giant faded logo watermark in background, person/avatar/face, watermark, hashtags, heavy black shadow.
```
