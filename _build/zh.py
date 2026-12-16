"""
Chinese (Simplified, Singapore) pages: /zh/, /zh/emergency-locksmith/ and the ZH_PAGES at the bottom
Wording follows what Chinese speakers in Singapore type (Search Console + Google Trends, 12 Dec 2026):
开锁 is searched far more than 锁匠, mostly as 新加坡开锁, 开锁服务, 新加坡开锁多少钱, 开锁师傅, 开锁匠, 上门开锁.
Safes: 保险箱 (保险柜 sometimes). Digital locks: 密码锁, 智能锁 and 电子锁 are all used. Full-width punctuation, no " — ".

FILL: a native Chinese speaker must review all text on these pages before launch.
"""

ZH_NAMES = {
    "emergency-locksmith/": "紧急开锁",
    "digital-lock-opening/": "电子锁、智能锁开锁",
    "digital-lock-installation/": "电子锁安装",
    "safe-opening/": "保险箱开锁",
    "car-locksmith/": "汽车开锁",
    "lock-replacement/": "换锁（门锁 / 铁门锁）",
    "letterbox-lock-replacement/": "信箱锁更换",
    "commercial-locksmith/": "办公室、店铺开锁",
    "prices/": "开锁价格",
}

ZH_PRICES = [
    ("白天开锁（上午9点至傍晚6点）", "zh/emergency-locksmith/", "S$70 起"),
    ("晚上、周末和公共假期开锁", "zh/emergency-locksmith/", "S$90 起"),
    ("电子锁、智能锁开锁", "digital-lock-opening/", "S$150 起"),
    ("电子锁安装（人工费）", "digital-lock-installation/", "S$150 起"),
    ("汽车开锁", "car-locksmith/", "S$80 起"),
    ("大门 / 铁门换锁（包新锁和安装）", "lock-replacement/", "S$100 起"),
    ("信箱锁更换", "letterbox-lock-replacement/", "S$60 起"),
    ("保险箱 / 保险柜开锁", "safe-opening/", "S$120 起"),
]

REVIEW_NOTE = "<!-- FILL: 中文内容须由母语人士审核后才正式上线 (a native Chinese speaker must review this page before launch). -->"

ID_ZH = "为了您的安全，我们在开任何门、车或保险箱之前，都会先核对您的身份证、Singpass 或其他身份证明，以及居住或拥有证明，例如附有地址的身份证、租约、水电账单或车辆登记文件。"
WARRANTY_ZH = "我们安装的锁如果有故障，最长2年内可一对一更换。"


def price_table():
    rows = "".join(f'<tr><td><a href="~/{("zh/" + p) if p in ZH_PAGES else p}">{label}</a></td><td>{v}</td></tr>' for label, p, v in ZH_PRICES)
    return ('<div class="price-wrap"><table class="price-table"><thead><tr><th scope="col">服务</th><th scope="col">价格</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


HOME_FAQS = [
    ("你们真的24小时服务吗？", "是的。Uncle Thomas Locksmith 全年无休，每天24小时提供服务，包括周末和公共假期，覆盖新加坡全岛。"),
    ("开锁要多少钱？", "白天（上午9点至傍晚6点）开锁 S$70 起，非办公时间、周末及公共假期 S$90 起。电子锁开锁 S$150 起，保险箱开锁 S$120 起，汽车开锁 S$80 起。开工前一定先确认价格。"),
    ("开门前会核对身份吗？", "会。" + ID_ZH),
    ("会不会弄坏我的门？", "我们尽可能使用无损方法开锁，大多数情况下不会损坏门锁。如果无法无损开锁，会先向您说明方案和价格，经您同意才进行。"),
    ("你们多久能到？", "接到电话立即出发，通常25至30分钟内到达，24小时、全岛任何地方都去。"),
    ("附近有开锁店吗？", "您不用找店。我们没有门市，开锁师傅直接上门到您的位置，新加坡全岛都去。告诉我们地址，就会给您预计到达的时间。"),
    ("你们会说华语吗？", "会。我们说华语、福建话、广东话、马来语和英语，您用最方便的语言跟我们沟通就可以。"),
    ("怎么付款？", "工作完成后用 PayNow 付款，每项工作都开发票，家庭和公司都一样。"),
    ("你们配钥匙或修锁吗？", "不提供配钥匙服务，唯一例外是汽车钥匙（遥控钥匙和智能钥匙）复制。修锁要看锁的型号和故障：请发照片给我们报价，不值得修的我们会建议换新锁。我们专门开门锁、电子锁/智能锁、保险箱和汽车，以及换锁和安装新锁。"),
]

EMERGENCY_FAQS = [
    ("锁匠多久能到？", "接到电话我们立即出发，全天24小时，通常25至30分钟内到达。偏远地区或交通繁忙时可能稍久，我们会在电话中给您一个诚实的预计时间。"),
    ("开门前需要出示什么证明？", "需要证明您住在那里，例如附有地址的身份证、租约或水电账单。如果证件在屋内，请告诉我们，开门后可以当面核对。"),
    ("晚上开锁会贵一些吗？", "白天（上午9点至傍晚6点）开锁 S$70 起，非办公时间、周末及公共假期 S$90 起。开工前一定先确认价格。"),
    ("忘记带钥匙，可以自己开门吗？", "先问问家人或室友有没有后备钥匙，再看看其他门是否没锁。请不要硬撬或踢门，门框和锁一旦坏了，修起来比开锁贵。都没办法的话，就打电话给我们。"),
    ("租客可以叫锁匠开门吗？", "可以，只要能证明您住在那里，例如出示租约或寄到该地址、写有您名字的信件。"),
]


def build(x):
    C = x["C"]
    cta, band, faq_html = x["cta_buttons"], x["cta_band"], x["faq_html"]

    zh_has = set(ZH_PAGES) | {"emergency-locksmith/"}
    svc_cards = "".join(
        (f'<a class="card" href="~/zh/{p}"><h3>{n}</h3><span class="more">了解更多 →</span></a>' if p in zh_has else
         f'<a class="card" href="~/{p}"><h3>{n}</h3><span class="more">了解更多（英文）→</span></a>')
        for p, n in ZH_NAMES.items())

    # ------------------------------------------------------------ /zh/
    title = "新加坡开锁服务 | 24小时上门开锁 S$70起 | Uncle Thomas"
    desc = ("被锁在门外？开锁师傅 Uncle Thomas 24小时上门开锁：大门、电子锁、保险箱和汽车。白天 S$70 起，晚上和周末 S$90 起，"
            "先报价，通常25至30分钟到。电话 9224 9224。")
    body = f"""{REVIEW_NOTE}
<section class="hero">
  <div class="container hero-inner">
    <div>
      <p class="eyebrow">新加坡开锁师傅 · 自{C.FOUNDED}年</p>
      <h1>新加坡开锁服务，<span class="hl">24小时上门开锁</span></h1>
      <p class="hero-sub">被锁在门外？打电话给 Uncle Thomas。大门、铁门、电子锁、保险箱和汽车都能开，尽可能不损坏门锁。出发前先报价，通常25至30分钟内到达。</p>
      {cta(lang="zh")}
      <ul class="badges"><li>24小时，包括公共假期</li><li>全岛服务</li><li>美国受训，专开保险箱</li><li>核对身份</li><li>最长2年一对一更换</li></ul>
    </div>
    <div class="hero-art"><picture><source srcset="~/assets/img/logo-badge-v5-320.webp 320w, ~/assets/img/logo-badge-v5-640.webp 640w" sizes="340px" type="image/webp">
      <img src="~/assets/img/logo-badge-v5-640.jpg" alt="Uncle Thomas 锁匠吉祥物手拿钥匙" width="340" height="340" fetchpriority="high"></picture></div>
  </div>
</section>

<section class="trust" aria-label="重点">
  <div class="container trust-inner">
    <div class="trust-item"><strong>自{C.FOUNDED}年</strong><span>{C.YEARS}年以上经验</span></div>
    <div class="trust-item"><strong>24小时</strong><span>夜间、周末、公共假期</span></div>
    <div class="trust-item"><strong>全岛服务</strong><span>新加坡每个地区</span></div>
    <div class="trust-item"><strong>一对一更换</strong><span>新锁有故障，最长2年</span></div>
  </div>
</section>

<section class="section" id="services">
  <div class="container">
    <h2 class="section-title">我们的开锁服务</h2>
    <p class="section-lead">组屋、公寓、有地住宅、办公室和店铺：门锁、电子锁、保险箱和汽车都能开。</p>
    <div class="grid g4 zh-svc">{svc_cards}</div>
    <p class="note">我们专门开锁、换锁和安装新锁，<strong>不</strong>提供配钥匙服务（汽车钥匙复制除外）；修锁视故障报价。</p>
  </div>
</section>

<section class="section section-alt" id="how">
  <div class="container">
    <h2 class="section-title">上门开锁流程</h2>
    <p class="section-lead">先知道价格，再决定要不要叫我们。</p>
    <div class="grid g4 steps">
      <div class="card step"><h3>致电或 WhatsApp</h3><p>致电 {C.PHONE}，或用 WhatsApp 发送锁的照片和您的位置。</p></div>
      <div class="card step"><h3>先报价</h3><p>出发前先告诉您价格。</p></div>
      <div class="card step"><h3>立即出发</h3><p>Uncle Thomas 或他的团队马上出发，24小时服务。</p></div>
      <div class="card step"><h3>核对身份后开锁</h3><p>确认是您的住所、车辆或保险箱后，尽可能无损开锁。</p></div>
    </div>
  </div>
</section>

<section class="section" id="pricing">
  <div class="container narrow">
    <h2 class="section-title">新加坡开锁多少钱？</h2>
    <p class="section-lead">以下是起价。出发前我们会先告诉您最终价格。</p>
    {price_table()}
    <p class="price-foot">价格视锁的种类和地点而定。WhatsApp 锁的照片至 {C.PHONE} 即可获得准确报价。更多说明请看<a href="~/zh/prices/">开锁价格</a>。</p>
  </div>
</section>

<section class="section shifu" id="shifu">
  <div class="container">
    <h2 class="section-title">由同行口中的“师傅”带领</h2>
    <p class="section-lead">Uncle Thomas 自{C.FOUNDED}年起在新加坡做锁匠。如今，其他锁匠都叫他“师傅”，遇到难开的锁就来找他。</p>
    <div class="shifu-grid">
      <div class="shifu-item"><strong>在美国受训</strong><p>1999年在洛杉矶参加锁匠大会，修读 ALOA 锁匠基础课程，以及 SAVTA 的保险箱密码锁开启和故障锁课程。</p></div>
      <div class="shifu-item"><strong>2000年就开宝马</strong><p>他是新加坡最早能打开宝马和大众甲壳虫的锁匠之一，用的是自己做的工具。</p></div>
      <div class="shifu-item"><strong>船上与海外经验</strong><p>曾在船只和邮轮上，以及泰国、马来西亚、中国和香港为客户开保险箱。</p></div>
      <div class="shifu-item"><strong>专开电子锁</strong><p>自己研究出不损坏电子锁的开锁方法。</p></div>
    </div>
    <div class="cta-row"><a href="~/about/" class="btn btn-light">Uncle Thomas 的故事（英文）</a></div>
  </div>
</section>

<section class="section" id="faq">
  <div class="container narrow">{faq_html(HOME_FAQS, "常见问题")}</div>
</section>
{band(lang="zh")}
"""
    crumbs = [("首页", "zh/")]
    nodes = x["page_schema"]("zh/", title, desc, crumbs, faqs=HOME_FAQS, lang="zh-SG")
    nodes[0]["inLanguage"] = "zh-SG"
    x["render"]("zh/", title, desc, body, nodes, priority="0.8", lang="zh",
                alternates={"en-SG": "", "zh-SG": "zh/"})

    # ------------------------------------------------------------ /zh/emergency-locksmith/
    path = "zh/emergency-locksmith/"
    title = "24小时紧急开锁 新加坡 | 上门开锁 S$70起 | Uncle Thomas"
    desc = ("忘记带钥匙、房门反锁或门锁打不开？Uncle Thomas 24小时上门开锁，组屋、公寓、有地住宅和办公室都去。"
            "白天 S$70 起，先报价再开工。电话 9224 9224。")
    crumbs = [("首页", "zh/"), ("紧急开锁", path)]
    body = (REVIEW_NOTE + x["page_hero"](crumbs, "新加坡24小时紧急开锁",
            "忘记带钥匙、房门反锁，或门锁坏了打不开？白天、半夜、周末或公共假期都可以打电话。Uncle Thomas 接到电话立即出发，尽可能不损坏门锁。",
            ["1998年至今", "24小时全岛服务", "核对身份，保障安全"], lang="zh") +
            f'''<section class="section"><div class="container narrow prose">
<div class="callout"><p><strong>屋里有小孩、老人或病人可能有危险？</strong>请先拨打 995，再找开锁师傅。</p></div>

<h2>被锁在门外怎么办？上门开锁流程</h2>
<ol>
<li><strong>致电或 WhatsApp {C.PHONE}。</strong>告诉我们地址和锁的种类。发一张锁的照片，师傅就能带对工具。</li>
<li><strong>先报价。</strong>出发前先告诉您价格，到了门口不会再加价。</li>
<li><strong>立即出发。</strong>Uncle Thomas 或他的团队马上上门，通常25至30分钟内到达。</li>
<li><strong>核对身份，然后开锁。</strong>确认您住在那里后，尽可能用不损坏门锁的方法打开。</li>
</ol>

<h2>门锁打不开？这些情况我们都能处理</h2>
<ul>
<li><strong>忘记带钥匙，</strong>门一关就锁上了。</li>
<li><strong>房门或厕所门反锁，</strong>钥匙在里面，或小孩把自己锁在里面。</li>
<li><strong>门锁坏了，</strong>钥匙转得动但门打不开，或钥匙根本转不动。</li>
<li><strong>钥匙断在锁里，</strong>或钥匙不见了。</li>
<li><strong>组屋铁门打不开，</strong>锁卡住或生锈。</li>
<li><strong>电子锁没电或忘记密码：</strong>请看<a href="~/zh/digital-lock-opening/">电子锁、智能锁开锁</a>。</li>
<li><strong>保险箱打不开：</strong>请看<a href="~/zh/safe-opening/">保险箱开锁</a>。</li>
<li><strong>钥匙锁在车里：</strong>请看<a href="~/zh/car-locksmith/">汽车开锁</a>。</li>
</ul>
<p>组屋、公寓、有地住宅、办公室和店铺都去，包括玻璃门、柜子和铁卷门的锁。</p>

<h2>新加坡开锁多少钱？</h2>
<p>白天（上午9点至傍晚6点）开锁 <strong>S$70 起</strong>，晚上、周末和公共假期 <strong>S$90 起</strong>。最终价格视锁的种类、时间和是否需要换零件而定。开工前一定先和您确认，说好的价格就是最终价格。完整价格请看<a href="~/zh/prices/">开锁价格表</a>。</p>

<h2>会不会弄坏门锁？</h2>
<p>Uncle Thomas 入行{C.YEARS}年以上，大多数门锁都能在不钻孔、不撬门的情况下打开。如果锁已经严重磨损或损坏，没办法直接打开，我们会<em>先</em>说明做法和价格，您同意了才动手。需要换锁的话，可以当场<a href="~/zh/lock-replacement/">更换</a>。{WARRANTY_ZH}</p>

<h2>我们开过的门</h2>
<ul>
<li><strong>芽笼，旧机场路附近：</strong>小孩转了门内的旋钮，把自己锁在房间里。家长在门外安抚孩子，Uncle Thomas 从外面把门打开。</li>
<li><strong>达科达（Dakota）：</strong>房门自己关上，钥匙留在房里。几分钟就打开了，门和锁都没有留下痕迹。</li>
<li><strong>乌节路：</strong>员工把办公室钥匙锁在里面。Uncle Thomas 打开门把上的锁，原来的钥匙照样能用。</li>
</ul>

<div class="callout"><p><strong>为什么要核对身份：</strong>{ID_ZH}这也是在保护您：不核对身份就随便开门的锁匠，对大家都是风险。</p></div>

<h2>找附近的开锁师傅？</h2>
<p>我们没有门市，师傅直接上门到您家。新加坡全岛都去，从兀兰到淡滨尼，从裕廊到大巴窑，24小时服务。请看<a href="~/areas/">服务地区</a>（英文）。</p>

<h2>等待时可以做什么</h2>
<ul>
<li>如果安全，请留在门口附近，方便师傅找到您。</li>
<li>保持手机有电。</li>
<li>准备好能证明住址的文件。</li>
<li>请不要硬撬门。本来只需要开锁，撬坏了就得换锁。</li>
</ul>
</div></section>
<section class="section section-alt"><div class="container narrow">{faq_html(EMERGENCY_FAQS, "常见问题")}</div></section>''' +
            band(lang="zh"))
    svc = {"@type": "Service", "@id": C.SITE + "/" + path + "#service", "name": "紧急开锁 — 新加坡",
           "serviceType": "Emergency locksmith", "description": desc, "provider": {"@id": x["BUSINESS_ID"]},
           "areaServed": {"@type": "Country", "name": "Singapore"}, "url": C.SITE + "/" + path,
           "offers": {"@type": "Offer", "priceCurrency": "SGD",
                      "priceSpecification": {"@type": "PriceSpecification", "minPrice": 70, "priceCurrency": "SGD"}}}
    nodes = x["page_schema"](path, title, desc, crumbs, faqs=EMERGENCY_FAQS, extra=[svc], lang="zh-SG")
    x["render"](path, title, desc, body, nodes, priority="0.7", lang="zh",
                alternates={"en-SG": "emergency-locksmith/", "zh-SG": path})


# ------------------------------------------------------------------ more Chinese service pages
# FILL: native Chinese speaker review. Added 27 Oct 2026.
ZH_PAGES = {
"digital-lock-opening/": dict(
 title="电子锁打不开？新加坡24小时电子锁、智能锁开锁 | 所有品牌",
 desc="电子锁没电、忘记密码、指纹认不出或键盘没反应？Uncle Thomas 24小时上门开锁，电子锁、智能锁、密码锁，所有品牌都能开，S$150 起。电话 9224 9224。",
 h1="电子锁打不开？24小时上门开电子锁、智能锁",
 sub="电池没电、忘记密码、指纹认不出、键盘不亮，或手机App连不上？Uncle Thomas 有自己的开锁方法，尽可能不损坏电子锁，所有品牌都能开。",
 badges=["所有品牌", "尽可能无损开锁", "24小时全岛"],
 body="""
<h2>电子锁没电了怎么办？</h2>
<ol>
<li><strong>用外接电源。</strong>很多电子锁外面有 9V 电池接点，或 USB 接口。接上电源，等键盘亮了，再输入密码。</li>
<li><strong>用后备钥匙。</strong>很多电子锁有钥匙孔，藏在小盖子后面。</li>
<li><strong>进门后马上换电池，</strong>全部一起换新的。</li>
</ol>
<h2>电子锁忘记密码怎么办？</h2>
<ul>
<li>先试指纹、门卡或手机App，也问问家人有没有自己的密码。</li>
<li>不要一直乱猜。很多锁输错几次后会停用几分钟。</li>
<li>电子锁不能从门外重设密码，重设按钮通常在门内。要先开门，再改密码。</li>
</ul>
<h2>电子锁打不开，可能是这些原因</h2>
<ul>
<li><strong>键盘不亮或没反应，</strong>常见于下雨或冲洗走廊之后。</li>
<li><strong>密码正确但门打不开，</strong>马达不转或锁舌卡住。</li>
<li><strong>门内开了反锁模式，</strong>外面的密码和指纹就没有用。</li>
<li><strong>智能锁App离线，</strong>或手机锁在屋里。</li>
<li><strong>指纹锁认不出指纹，</strong>手指太湿、太干或有伤口都会这样。</li>
</ul>
<p>试过还是打不开？致电或 WhatsApp {PHONE}，我们24小时上门开锁。</p>
<h2>所有品牌的电子锁、智能锁都能开</h2>
<p>包括 Samsung、Yale、Philips、Igloohome、Kaadas、Solity、Gateman、Häfele、Aqara、小米（Xiaomi）、联想（Lenovo）等。组屋、公寓、有地住宅和办公室的大门锁、铁门锁都可以。</p>
<h2>我们开过的电子锁</h2>
<ul>
<li><strong>勿洛，三星（Samsung）圆形电子锁：</strong>电池没电，主人在门外，而且键盘上没有钥匙孔。Uncle Thomas 从外面供电，键盘就亮了。</li>
<li><strong>芽笼，三星（Samsung）把手电子锁：</strong>指纹坏了，主人又忘记密码。Uncle Thomas 打开门，没有弄坏锁，还帮忙设了新密码。</li>
</ul>
<h2>电子锁坏了，能修吗？</h2>
<p>要看型号和故障。先 WhatsApp 锁的照片给我们，值得修就给您报价。不值得修的话，可以当场为您<a href="~/zh/lock-replacement/">换新锁</a>。{WARRANTY}</p>
<h2>电子锁开锁多少钱？</h2>
<p>电子锁开锁 <strong>S$150 起</strong>，实际价格视品牌、型号和故障而定。WhatsApp 锁的照片（正面，可以的话也拍里面）至 {PHONE}，出发前先给您确定价格。</p>
<div class="callout"><p><strong>安全第一：</strong>{ID}</p></div>
""",
 faqs=[("锁匠可以开电子锁吗？", "可以。Uncle Thomas 专开电子锁、智能锁、密码锁和指纹锁，大多数情况下不用破坏门锁。"),
       ("你们能开哪些品牌的电子锁？", "所有品牌，包括 Samsung、Yale、Philips、Igloohome、Kaadas、Solity、Gateman、Häfele、Aqara、小米和联想等。"),
       ("电子锁和智能锁有什么不同？", "智能锁就是可以连接App、Wi-Fi或智能家居的电子锁。两者都靠电池，被锁在门外的情况也一样，我们都能开。"),
       ("开电子锁会弄坏锁吗？", "大多数情况下不会。如果锁完全坏了，我们会先说明做法和价格，您同意了才动手。"),
       ("电子锁开锁要多少钱？", "S$150 起。WhatsApp 锁的照片给我们，出发前先确定价格。")],
 svc="Digital lock and smart lock opening", minp=150),
"safe-opening/": dict(
 title="保险箱开锁 新加坡24小时 | 打不开、忘记密码 | S$120起",
 desc="保险箱打不开？忘记密码、电池没电、钥匙不见都可以找 Uncle Thomas。他在美国学过开保险箱，家用和公司的保险箱、保险柜都能开，S$120 起。电话 9224 9224。",
 h1="保险箱打不开？新加坡24小时保险箱开锁",
 sub="忘记密码、电池没电、钥匙不见，或密码正确却打不开？Uncle Thomas 上门开保险箱和保险柜。他在美国受过专业训练，为家庭、办公室、当铺、银行和政府部门开过保险箱。",
 badges=["美国受训", "所有保险箱", "24小时，低调处理"],
 body="""
<h2>保险箱打不开怎么办？先试这几步</h2>
<ol>
<li><strong>先换电池。</strong>电池不够电时，键盘会亮，但锁舌拉不开，很多人以为是密码错了。</li>
<li><strong>找应急钥匙。</strong>大部分家用电子保险箱都有应急钥匙，钥匙孔通常藏在键盘或把手附近的盖子后面。</li>
<li><strong>看看有没有外接电池接点。</strong>有些保险箱可以在外面用 9V 电池临时供电，再输入密码。</li>
<li><strong>不要硬撬，也不要自己钻。</strong>有些保险箱有防盗装置，一旦触发会更难打开。</li>
<li><strong>还是打不开，就找会开保险箱的师傅。</strong>WhatsApp 照片至 {PHONE}，我们出发前先报价。</li>
</ol>
<h2>保险箱忘记密码，还能打开吗？</h2>
<p>可以。密码忘了、钥匙不见了，或家里长辈留下的保险箱没有人知道密码，我们都处理过。只要锁本身没坏，很多保险箱打开后都能继续用，还可以设新密码。开箱前要先确认保险箱是您的。</p>
<h2>保险箱开锁多少钱？</h2>
<p>保险箱开锁 <strong>{P_SAFE} 起</strong>，实际价格视品牌、大小、锁的种类和故障而定。WhatsApp 保险箱的照片（正面、键盘或转盘、品牌标签）至 {PHONE}，出发前先给您报价，说好的价格就是最终价格。</p>
<h2>哪些保险箱、保险柜能开？</h2>
<ul>
<li><strong>电子密码保险箱</strong>、指纹保险箱、钥匙保险箱。</li>
<li><strong>机械密码转盘保险箱</strong>和旧式保险箱。</li>
<li><strong>双重锁保险箱</strong>（密码加钥匙）。</li>
<li><strong>酒店式、衣柜保险箱</strong>，现金箱、投币箱、文件保险柜。</li>
<li><strong>保险库门、金库门</strong>和船上的保险箱。</li>
</ul>
<p>所有品牌都能开，包括 Yale、SentrySafe、Phoenix、Honeywell、Godrej、Diplomat、Eagle、Bumil、Booil、Chubb、Burg-Wächter 等。</p>
<h2>不钻孔也能开：转盘密码锁</h2>
<p>Uncle Thomas 学过用<strong>手感和声音找出密码</strong>（英文叫 manipulation），能这样打开 Group 2M 机械转盘密码锁，不钻孔、不损坏。他在1998年入行，1999年赴美国洛杉矶参加锁匠大会，修读美国锁匠协会（ALOA）的锁匠基础课程，以及保险箱与金库技师协会（SAVTA）的保险箱密码锁开启与故障锁维修课程。开一个保险箱可能只需5分钟，复杂的可能要5小时，视保险箱和锁的情况而定。</p>
<h2>我们开过的保险箱</h2>
<ul>
<li><strong>芽笼，Safeguard 保险箱：</strong>主人有钥匙，但旧密码打不开，转盘上的数字也磨掉了。Uncle Thomas 凭手感找出密码，没有钻孔。</li>
<li><strong>实龙岗上段，SentrySafe 保险箱：</strong>电池没电，应急钥匙也不见了。Uncle Thomas 从钥匙孔打开，保险箱还能继续用。</li>
<li><strong>圣淘沙，Premier 保险箱：</strong>一个宗教场所用它当捐款箱，钥匙不见了，捐款还在里面。Uncle Thomas 打开后，在正面铆上一块新板，马上可以再用。</li>
</ul>
<h2>需要钻孔吗？</h2>
<p>要看保险箱和故障。忘记密码或钥匙不见，但锁本身没坏的保险箱，很多可以打开后继续使用。如果是锁坏了（例如键盘电路板坏了、马达坏了或锁舌卡住），大部分需要在准确的位置钻一个小孔。根据 Uncle Thomas 的经验，大约90%钻开的保险箱都可以修好继续使用。开工前我们会先说明方法和价格。</p>
<h2>公司和店铺的保险箱</h2>
<p>Uncle Thomas 曾为商业办公室、当铺、银行和政府部门处理保险箱。开公司保险箱前需要公司授权，我们可以开发票给公司。</p>
<h2>开箱前要准备什么证明？</h2>
<p>开任何保险箱之前，我们会确认保险箱属于您或您的公司，例如购买收据、公司授权或保险箱所在地的住址证明。所有工作都会低调处理。</p>
<p>English: <a href="~/safe-opening/">safe opening</a> · <a href="~/guides/how-to-choose-a-safe-locksmith/">how to choose a safe locksmith</a> · <a href="~/guides/safe-box-battery-dead/">safe box battery dead</a> · <a href="~/guides/forgot-safe-combination/">forgot safe password</a></p>
""",
 faqs=[("保险箱忘记密码怎么办？", "先换电池，再找应急钥匙或外接电池接点。都不行的话，不要硬撬，WhatsApp 照片给我们报价。"),
       ("保险箱打不开，应该找谁？", "找会开保险箱的锁匠，不是每个锁匠都会开。Uncle Thomas 1999年在美国修读过开保险箱的课程，家用和公司的保险箱都能开。"),
       ("能不弄坏保险箱就打开吗？", "忘记密码或钥匙不见、但锁没坏的保险箱，很多可以打开后继续使用。锁坏了的话，大部分需要准确地钻一个小孔，之后很多可以换新锁。"),
       ("保险箱电池没电怎么开？", "用应急钥匙，或在外接接点用 9V 电池临时供电后输入密码。电子保险箱没电时，密码通常不会消失。"),
       ("你们帮公司开保险箱吗？", "会。Uncle Thomas 曾为商业办公室、当铺、银行和政府部门处理保险箱，需要公司授权，可以开发票。"),
       ("开保险箱要多久？", "从5分钟到5小时不等，视保险箱的牌子、锁的种类和情况而定。WhatsApp 照片给我们，可以先估计时间。"),
       ("钻开的保险箱还能用吗？", "通常可以。准确地钻一个小孔后，大部分保险箱可以修好或换新锁。根据 Uncle Thomas 的经验，大约90%钻开的保险箱都能继续使用。"),
       ("保险箱开锁要多少钱？", "{P_SAFE} 起。实际价格视保险箱而定，WhatsApp 照片至 {PHONE}，出发前先确认价格。")],
 svc="Safe opening", minp=None),
"car-locksmith/": dict(
 title="汽车开锁 新加坡24小时 | 钥匙锁在车里？S$80起 | Uncle Thomas",
 desc="钥匙锁在车里或后车厢，车门打不开？Uncle Thomas 24小时到场开车门，不弄坏车漆和车窗，所有主要品牌，S$80 起，通常25至30分钟到。电话 9224 9224。",
 h1="钥匙锁在车里？新加坡24小时汽车开锁",
 sub="钥匙锁在车里或后车厢，或遥控钥匙没电打不开车门？Uncle Thomas 到停车场、油站或路边帮您开车门，不弄坏车子。所有主要品牌都能开。",
 badges=["无损开锁", "所有主要品牌", "24小时全岛"],
 body="""
<div class="callout"><p><strong>车里有小孩、老人或宠物？</strong>请先拨打 995，再找锁匠。停着的车很快就会变得很热。</p></div>
<h2>车钥匙锁在车里怎么办？</h2>
<ol>
<li><strong>先看看其他车门和后车厢有没有锁。</strong></li>
<li><strong>致电或 WhatsApp {PHONE}。</strong>告诉我们车的牌子、型号和位置。在停车场的话，请说明楼层和车位号码，因为地下停车场的信号通常不好。</li>
<li><strong>先确认价格，</strong>然后我们马上出发，通常25至30分钟内到达。</li>
<li><strong>核对车主身份后开车门，</strong>再检查车门能不能正常上锁和开锁。</li>
</ol>
<p>请不要自己用铁丝或衣架去勾，这样可能会弄坏车门里的电线和安全气囊感应器。我们用专业的汽车开锁工具，不会弄坏车漆、胶条或车窗。</p>
<h2>车钥匙没电，车门打不开？</h2>
<p>很多遥控钥匙里面藏着一把小金属钥匙，可以先拿出来开车门。找不到或打不开，就打电话给我们。</p>
<div class="callout"><p><strong>我们做过的工作：</strong>2026年10月，榜鹅（Punggol），日产（Nissan）汽车的钥匙锁在车里。我们15分钟内到达，不到2分钟就打开车门。</p></div>
<h2>汽车开锁多少钱？</h2>
<p>汽车开锁 <strong>S$80 起</strong>，视车型和锁而定，出发前先确认价格。</p>
<h2>哪些车能开？</h2>
<p>所有主要品牌，包括丰田（Toyota）、本田（Honda）、奔驰（Mercedes-Benz）、宝马（BMW）、奥迪（Audi）、大众（Volkswagen）、马自达（Mazda）、雷克萨斯（Lexus）、路虎（Land Rover）、现代（Hyundai）、起亚（Kia）、日产（Nissan）、保时捷（Porsche）、沃尔沃（Volvo）、三菱（Mitsubishi）和斯巴鲁（Subaru）等。不确定您的车型？请致电或 WhatsApp 询问。</p>
<div class="callout"><p><strong>车主证明：</strong>开车门之前，我们会确认车是您的，例如核对身份证和 OneMotoring 上的车辆资料（log card）。</p></div>
<p><strong>也需要后备车钥匙？</strong>只要还有一把能用的钥匙，我们可以复制遥控钥匙和智能钥匙，约 S$100–S$1,000，视车型而定。WhatsApp 车型、年份和钥匙照片给我们就可以报价。</p>
""",
 faqs=[("开车门会弄坏我的车吗？", "不会。我们用专业的无损开锁工具，不会弄坏车漆、胶条或车窗。"),
       ("汽车开锁要多少钱？", "S$80 起，出发前先确认价格。"),
       ("在停车场或路边也可以吗？", "可以。组屋和公寓停车场、商场、油站或路边都去，新加坡全岛，24小时。"),
       ("你们配钥匙吗？", "只复制汽车遥控钥匙和智能钥匙，需要一把还能用的钥匙。家里的钥匙我们不配。")],
 svc="Car locksmith: car unlocking", minp=80),
"lock-replacement/": dict(
 title="新加坡换锁服务 | 组屋大门锁、铁门锁更换 S$100起",
 desc="换锁多少钱？大门或铁门换锁 S$100 起，包括新锁和安装。搬新家、钥匙不见、门锁坏了都可以上门换锁，全岛服务，最长2年保修。电话 9224 9224。",
 h1="新加坡换锁服务：大门锁、铁门锁、房门锁",
 sub="刚搬新家、钥匙不见了，或门锁坏了？Uncle Thomas 上门为您换锁，先报价再开工，新锁有故障，最长2年内一对一更换。",
 badges=["开工前报价", "最长2年保修", "当场更换"],
 body="""
<h2>什么时候应该换锁</h2>
<ul>
<li><strong>刚搬进新家。</strong>您不知道还有多少旧钥匙在外面。</li>
<li><strong>钥匙不见或被偷。</strong></li>
<li><strong>租客或女佣搬走了。</strong></li>
<li><strong>门锁很紧、松动或卡住。</strong>旧锁随时可能把您锁在门外。</li>
<li><strong>家里进过小偷。</strong></li>
<li><strong>想更安全，</strong>或改装<a href="~/digital-lock-installation/">电子锁或智能锁</a>（英文）。</li>
</ul>
<h2>我们更换的锁</h2>
<ul>
<li>组屋大门锁：整套门锁、锁芯、门闩和把手。</li>
<li>组屋铁门锁：钩锁、挂锁和整套铁门锁。</li>
<li>房门、厕所门锁和门把。</li>
<li>公寓、有地住宅和办公室门锁。</li>
<li><a href="~/letterbox-lock-replacement/">信箱锁</a>（英文）。</li>
</ul>
<h2>只换锁芯可以吗？</h2>
<p>很多时候可以。如果把手和锁体还好，只换锁芯，旧钥匙就不能用了，也比换整套锁便宜。实龙岗一位房东的租客搬走后没有还钥匙，Uncle Thomas 只换了锁芯，把手照样用。</p>
<h2>换锁多少钱？</h2>
<p>大门或铁门换锁 <strong>S$100 起</strong>，包括新锁和安装，价格视您选的锁而定。信箱锁更换 S$60 起。WhatsApp 锁的照片至 {PHONE}，即可获得准确报价。</p>
<h2>换锁保修</h2>
<p>{WARRANTY}</p>
""",
 faqs=[("搬新家应该换锁吗？", "应该。之前的屋主、租客或装修师傅可能还有钥匙。"),
       ("你们修锁吗？", "要看锁的型号和故障：请发照片给我们报价。不值得修的话，我们为您换上新锁，比修理更可靠，如有故障，最长2年内可一对一更换。"),
       ("被锁在门外，可以顺便换锁吗？", "可以。我们先开门，如有需要，同一次上门就能换锁。"),
       ("换锁要多少钱？", "大门或铁门换锁 S$100 起，包括新锁和安装，开工前先确认价格。")],
 svc="Lock change and replacement", minp=100),
"prices/": dict(
 title="新加坡开锁多少钱？2026开锁价格表 | Uncle Thomas",
 desc="新加坡开锁多少钱？白天开锁 S$70 起，晚上和周末 S$90 起，电子锁 S$150 起，汽车开锁 S$80 起。开工前先报价，PayNow 付款，开发票。电话 9224 9224。",
 h1="新加坡开锁多少钱？2026年开锁价格",
 sub="清楚的起价，出发前先确认最终价格，没有隐藏费用。Uncle Thomas 自1998年起为新加坡家庭和公司开锁，通常25至30分钟内到达。",
 badges=["开工前报价", "PayNow 付款", "开发票"],
 body="""
<h2>开锁价格表</h2>
{PRICE_TABLE}
<p>以上是起价。最终价格视锁的种类、时间和地点而定，我们出发前一定先告诉您。</p>
<h2>什么会影响价格？</h2>
<ul>
<li><strong>时间：</strong>白天（上午9点至傍晚6点）开锁 S$70 起；晚上、周末和公共假期 S$90 起。</li>
<li><strong>锁的种类：</strong>普通门锁、电子锁或智能锁、汽车和保险箱的价格不同。电子锁开锁 S$150 起，汽车开锁 S$80 起。</li>
<li><strong>是否需要换锁：</strong>如果锁已经坏了，换锁的价格包括新锁和安装，大门或铁门换锁 S$100 起，新锁有故障，最长2年内可一对一更换。</li>
<li><strong>保险箱：</strong>{P_SAFE} 起，实际价格视牌子、大小、锁和故障而定。</li>
<li><strong>汽车遥控钥匙复制：</strong>约 S$100–S$1,000，视车型而定（遥控钥匙和智能钥匙）。</li>
</ul>
<h2>怎样得到准确报价</h2>
<ol>
<li>WhatsApp 锁的照片（外面和里面）至 {PHONE}。</li>
<li>告诉我们您的地点，以及是门、电子锁、保险箱还是汽车。</li>
<li>我们会在出发前给您确定的价格，说好的价格就是最终价格。</li>
</ol>
<h2>付款和发票</h2>
<p>工作完成后用 PayNow 付款。每项工作都开发票，家庭和公司都一样。</p>
<div class="callout"><p><strong>安全第一：</strong>{ID}</p></div>
<p>English: <a href="~/prices/">locksmith prices</a> · <a href="~/guides/locksmith-cost-singapore/">how much a locksmith costs in Singapore</a></p>
""",
 faqs=[("新加坡开锁多少钱？", "白天（上午9点至傍晚6点）开锁 S$70 起，晚上、周末和公共假期 S$90 起。出发前一定先确认价格。"),
       ("晚上开锁会贵一些吗？", "会稍微贵一点：晚上、周末和公共假期开锁 S$90 起。"),
       ("电子锁开锁多少钱？", "S$150 起，所有品牌。WhatsApp 锁的照片给我们，出发前先确定价格。"),
       ("汽车开锁多少钱？", "S$80 起，不会弄坏车漆、胶条或车窗。"),
       ("保险箱开锁多少钱？", "{P_SAFE} 起，实际价格视保险箱的牌子、大小和锁而定。WhatsApp 照片至 {PHONE}，出发前先确认价格。"),
       ("换锁多少钱？", "大门或铁门换锁 S$100 起，包括新锁和安装。信箱锁更换 S$60 起。"),
       ("想找便宜的开锁服务，要注意什么？", "先问清楚总共要付多少钱，包括晚上、周末的收费和零件，不要只看广告上的起价。我们出发前就告诉您价格，说好的价格就是最终价格。"),
       ("怎么付款？", "工作完成后用 PayNow 付款，每项工作都开发票。")],
 svc="Locksmith prices", minp=70),
}


def build_more(x):
    C = x["C"]
    for en_path, d in ZH_PAGES.items():
        path = "zh/" + en_path
        crumbs = [("首页", "zh/"), (ZH_NAMES[en_path].split("（")[0], path)]
        body_html = (d["body"].replace("{PHONE}", C.PHONE).replace("{WARRANTY}", WARRANTY_ZH).replace("{ID}", ID_ZH).replace("{PRICE_TABLE}", price_table()))
        faqs = [(q, a.replace("{PHONE}", C.PHONE)) for q, a in d["faqs"]]
        body = (REVIEW_NOTE + x["page_hero"](crumbs, d["h1"], d["sub"], d["badges"], lang="zh") +
                f'<section class="section"><div class="container narrow prose">{body_html}'
                f'<p class="zh-more">其他服务：' + " · ".join(f'<a href="~/zh/{p}">{ZH_NAMES[p].split("（")[0]}</a>' for p in ZH_PAGES if p != en_path) +
                ' · <a href="~/zh/emergency-locksmith/">紧急开锁</a></p></div></section>'
                f'<section class="section section-alt"><div class="container narrow">{x["faq_html"](faqs, "常见问题")}</div></section>' +
                x["cta_band"](lang="zh"))
        svc = {"@type": "Service", "@id": C.SITE + "/" + path + "#service", "name": d["h1"],
               "serviceType": d["svc"], "description": d["desc"], "provider": {"@id": x["BUSINESS_ID"]},
               "areaServed": {"@type": "Country", "name": "Singapore"}, "url": C.SITE + "/" + path}
        if d["minp"]:
            svc["offers"] = {"@type": "Offer", "priceCurrency": "SGD",
                             "priceSpecification": {"@type": "PriceSpecification", "minPrice": d["minp"], "priceCurrency": "SGD"}}
        nodes = x["page_schema"](path, d["title"], d["desc"], crumbs, faqs=faqs, extra=[svc], lang="zh-SG")
        x["render"](path, d["title"], d["desc"], body, nodes, priority="0.6", lang="zh",
                    alternates={"en-SG": en_path, "zh-SG": path})
