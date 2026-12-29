"""Writes index.html from the content below. Run: python3 build.py"""
from html import escape as e
U = "https://oriandefenceacademy.com/wp-content/uploads/2026/"

FORCES = [
 ("সেনাবাহিনী", "বিএমএ লং কোর্স, সৈনিক জিডি ও অন্যান্য", "উচ্চতা ও ওজনের মান, লিখিত পরীক্ষা (সাধারণ জ্ঞান, গণিত, ইংরেজি), আইএসএসবি প্রস্তুতি এবং শারীরিক পরীক্ষা।", "এইচএসসি বা গ্র্যাজুয়েট প্রার্থী"),
 ("নৌবাহিনী", "বিএনএ শর্ট কোর্স, নাবিক", "নৌ-সম্পর্কিত সাধারণ জ্ঞান, পদার্থবিজ্ঞান, রসায়ন, সাঁতার ও ফিটনেস পরীক্ষা এবং ভাইভা।", "এসএসসি বা এইচএসসি পাস প্রার্থী"),
 ("বিমানবাহিনী", "বাফা ডাইরেক্ট এন্ট্রি, বিমানসেনা, এটিসি ও মেটিওরোলজি", "বিমান-সম্পর্কিত সাধারণ জ্ঞান, গণিত, পদার্থবিজ্ঞান, মেডিকেলের মান এবং পাইলট ও টেকনিক্যাল ভাইভা।", "বিজ্ঞান বা ইঞ্জিনিয়ারিং গ্র্যাজুয়েট"),
 ("পুলিশ", "এএসআই, কনস্টেবল, আর্মড পুলিশ ব্যাটালিয়ন", "পুলিশ-সম্পর্কিত সাধারণ জ্ঞান, সাম্প্রতিক বিষয়, শারীরিক সক্ষমতা পরীক্ষা (পিইটি), লিখিত ও ভাইভা।", "এইচএসসি বা গ্র্যাজুয়েট প্রার্থী"),
 ("বিজিবি", "বিজিবি নিয়োগ প্রস্তুতি", "সীমান্ত নিরাপত্তা বিষয়ক সাধারণ জ্ঞান, দৌড় ও পুশ-আপ, লিখিত পরীক্ষা এবং মেডিকেল।", "এসএসসি বা এইচএসসি পাস তরুণ-তরুণী"),
 ("আনসার ও ভিডিপি", "আনসার ও ভিডিপি নিয়োগ প্রস্তুতি", "আনসারের মৌলিক প্রশিক্ষণ, শৃঙ্খলা, লিখিত পরীক্ষা, ভাইভা এবং ড্রিল।", "সকল যোগ্য নারী ও পুরুষ প্রার্থী"),
]
STAGES = [
 ("শারীরিক প্রশিক্ষণ", "প্রতিদিন পিটি, দৌড়, অবস্ট্যাকল আর হাতের শক্তি বাড়ানোর অনুশীলন।", "03/2-577x1024.jpeg", "মাঠে প্রশিক্ষক অনুশীলন পরিচালনা করছেন", "50% 84%"),
 ("লিখিত পরীক্ষা", "বাংলা, ইংরেজি, গণিত, সাধারণ জ্ঞান ও আইকিউ। সঙ্গে নিয়মিত মক টেস্ট।", "03/66-1536x710.jpeg", "খোলা মাঠে দূরে দূরে বসে পরীক্ষা দিচ্ছেন প্রার্থীরা", "36% 50%"),
 ("ভাইভা", "প্যানেলের সামনে মক ভাইভা এবং ব্যক্তিত্ব গঠনের অনুশীলন।", "03/23-1536x865.webp", "প্রশিক্ষকের সামনে দাঁড়িয়ে প্রশিক্ষণার্থীরা", "72% 50%"),
 ("মেডিকেল", "প্রাথমিক মেডিকেল থেকে চূড়ান্ত মেডিকেল পর্যন্ত নির্দেশনা।", "03/12-1536x865.webp", "একজন প্রার্থীর দাঁত পরীক্ষা করা হচ্ছে", "24% 50%"),
 ("নিয়োগ", "কাগজপত্র গোছানো, আইএসএসবি প্রস্তুতি আর নতুন বিজ্ঞপ্তির খবর।", "03/14-577x1024.webp", "মাঠে প্রার্থীদের মাপ নিচ্ছেন প্রশিক্ষক", "50% 45%"),
]
PHOTOS = [
 ("a", "03/24-577x1024.webp", "03/24-scaled.webp", "বিকেলের মাঠে সারি বেঁধে বসা প্রার্থীরা"),
 ("b", "03/99-1-1536x865.webp", "03/99-1-scaled.webp", "পদক জয়ের পর প্রশিক্ষণার্থীদের উল্লাস"),
 ("c", "03/15-1536x865.webp", "03/15-scaled.webp", "ট্র্যাকস্যুটে সারিবদ্ধ দল"),
 ("d", "03/5-768x1024.jpeg", "03/5-scaled.jpeg", "পুরস্কার বিতরণ"),
 ("e", "03/31-1536x865.webp", "03/31-scaled.webp", "রাতের অনুষ্ঠানে পদক হাতে প্রশিক্ষণার্থীরা"),
]
MODES = [
 ("কোথায়", "মিরপুর-১, ঢাকায় সরাসরি", "যেকোনো জেলা থেকে, মোবাইল বা কম্পিউটারে"),
 ("শারীরিক প্রশিক্ষণ", "প্রতিদিন পিটি, দৌড় ও অবস্ট্যাকল", "শেষের ২ দিনে ফিটনেস টেস্ট"),
 ("লিখিত প্রস্তুতি", "প্রতিদিন ক্লাস ও পড়ার নির্দেশনা", "লাইভ ও রেকর্ডেড ক্লাস, ডিজিটাল নোট, মক পরীক্ষা"),
 ("ভাইভা", "নিয়মিত মক ভাইভা", "শেষের ২ দিনে চূড়ান্ত ভাইভা"),
 ("মেডিকেল", "নির্দেশনা ও সমস্যার সমাধান", "শেষের ২ দিনে নির্দেশনা"),
 ("ফি", "আলোচনা সাপেক্ষ", "আলোচনা সাপেক্ষ"),
]
BN = "১২৩৪৫"
forces = "".join(f'''
      <details name="force"{" open" if i == 0 else ""}>
        <summary><span class="f-name">{n}</span><span class="f-posts">{p}</span><svg class="f-mark" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 2v16"/><path d="M2 10h16"/></svg></summary>
        <div class="f-body"><dl><div><dt>যা শেখানো হয়</dt><dd>{f}</dd></div><div><dt>কারা আবেদন করবেন</dt><dd>{q}</dd></div></dl><a class="link" href="#apply" data-force="{n}">{n}র জন্য আবেদন লিখুন</a></div>
      </details>''' for i, (n, p, f, q) in enumerate(FORCES)).replace("পুলিশর জন্য", "পুলিশের জন্য")
stages = "".join(f'''
        <li class="stage{" is-on" if i == 0 else ""}"><img src="{U}{img}" alt="{alt}" style="object-position:{pos}" loading="lazy"><div class="stage-text"><h3><span class="stage-no">{BN[i]}</span> {t}</h3><p>{d}</p></div></li>''' for i, (t, d, img, alt, pos) in enumerate(STAGES))
photos = "".join(f'''
      <figure class="ph ph-{k}"><button type="button" data-full="{U}{big}"><img src="{U}{s}" alt="{c}" loading="lazy"></button><figcaption>{c}</figcaption></figure>''' for k, s, big, c in PHOTOS)
modes = "".join(f'<tr><th scope="row">{a}</th><td data-h="অফলাইন">{b}</td><td data-h="অনলাইন">{c}</td></tr>' for a, b, c in MODES)
options = "".join(f"<option>{f[0]}</option>" for f in FORCES)
NAV = [("forces","বাহিনী"),("lap","প্রশিক্ষণ"),("ground","মাঠের ছবি"),("modes","ভর্তির ধরন"),("staff","প্রশিক্ষক"),("contact","যোগাযোগ")]
nav = "".join(f'<a href="#{i}">{t}</a>' for i, t in NAV)
HERO = U + "04/about-us-1-1536x1152.jpg"
html = f'''<!doctype html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>অরিয়ান ডিফেন্স একাডেমি, মিরপুর-১, ঢাকা</title>
<meta name="description" content="সেনা, নৌ, বিমান, পুলিশ, বিজিবি ও আনসার-ভিডিপি নিয়োগের প্রস্তুতি। মিরপুর-১, ঢাকায় সরাসরি অথবা অনলাইনে।">
<meta name="theme-color" content="#0c3a2d">
<meta property="og:title" content="অরিয়ান ডিফেন্স একাডেমি">
<meta property="og:description" content="স্বপ্ন নয়, প্রস্তুতিই আপনাকে নির্বাচিত করবে।">
<meta property="og:type" content="website">
<meta property="og:image" content="{HERO}">
<link rel="icon" href="{U}03/logo-1.png">
<link rel="preload" href="assets/fonts/noto-serif-bengali-bengali-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{HERO}" as="image">
<link rel="stylesheet" href="assets/css/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">মূল লেখায় যান</a>
<header class="head">
  <a class="brand" href="#main"><img src="{U}03/logo-1.png" alt="" width="56" height="56"><span>অরিয়ান ডিফেন্স একাডেমি</span></a>
  <nav class="nav" id="nav" aria-label="প্রধান মেনু">{nav}</nav>
  <a class="btn btn-red head-cta" href="#apply">ভর্তি হোন</a>
  <button class="menu" type="button" aria-expanded="false" aria-controls="nav">মেনু</button>
</header>
<main id="main">
  <section class="hero">
    <div class="hero-text">
      <h1>স্বপ্ন নয়, প্রস্তুতিই আপনাকে নির্বাচিত করবে</h1>
      <p>সেনা, নৌ, বিমান, পুলিশ, বিজিবি ও আনসার-ভিডিপিতে নিয়োগের প্রস্তুতি। মিরপুর-১, ঢাকায় সরাসরি, অথবা যেকোনো জেলা থেকে অনলাইনে।</p>
      <div class="hero-act"><a class="btn btn-green" href="#apply">ভর্তির আবেদন লিখুন</a><a class="link" href="tel:+8801751510462">০১৭৫১-৫১০৪৬২</a></div>
    </div>
    <div class="ranks"><img class="ranks-photo" src="{HERO}" alt="ইটের সিঁড়িতে সারি বেঁধে স্যালুট দিচ্ছেন একাডেমির প্রশিক্ষণার্থীরা"></div>
  </section>

  <section class="about">
    <p>মিরপুরের এই একাডেমিতে প্রশিক্ষণ দেন সেনাবাহিনীর সাবেক সদস্যরা। লক্ষ্য একটাই: প্রার্থীকে শরীরে, মনে ও পড়াশোনায় এমনভাবে তৈরি করা, যেন মেডিকেল, লিখিত, ভাইভা ও আইএসএসবি কোনোটিতেই আটকাতে না হয়।</p>
    <div class="line"><img src="{U}03/22-scaled.webp" alt="মাঠে সারিবদ্ধ একাডেমির নারী ও পুরুষ প্রশিক্ষণার্থীরা" loading="lazy"></div>
  </section>

  <section class="forces wrap" id="forces">
    <h2>কোন বাহিনীতে যেতে চান?</h2>
    <div class="f-list">{forces}
    </div>
  </section>

  <section class="lap" id="lap">
    <div class="lap-pin">
      <h2>এক চক্করে পাঁচ ধাপ</h2>
      <div class="track"><svg class="track-svg" aria-hidden="true"></svg>
      <ol class="infield">{stages}
      </ol></div>
    </div>
  </section>

  <section class="ground wrap" id="ground">
    <h2>মাঠ থেকে</h2>
    <div class="ph-grid">{photos}
    </div>
  </section>

  <section class="modes wrap" id="modes">
    <div class="modes-intro"><h2>অফলাইন, না অনলাইন?</h2><p>অনলাইনের শিক্ষার্থীরা কোর্স শেষে একাডেমিতে এসে ২ দিনের চূড়ান্ত মূল্যায়নে অংশ নেন। ফি একটি বাহিনীর প্রোগ্রামের জন্য। একাধিক প্রোগ্রাম নিলে আলাদা ফি লাগবে।</p></div>
    <table><thead><tr><td></td><th scope="col">অফলাইন</th><th scope="col">অনলাইন</th></tr></thead><tbody>{modes}</tbody></table>
  </section>

  <section class="staff" id="staff"><div class="wrap staff-in">
    <figure><img src="{U}03/4-768x1024.jpeg" alt="একজন প্রশিক্ষণার্থীকে পদক পরিয়ে দেওয়া হচ্ছে" loading="lazy"></figure>
    <div><h2>যাঁরা তৈরি করেন</h2>
    <article><h3>মোঃ আল আমিন</h3><p class="role">পরিচালক, সাবেক সেনাসদস্য</p><p>প্রথম দিন থেকেই প্রত্যেক শিক্ষার্থীর ওজন, উচ্চতা, মানসিক দক্ষতা ও ফিটনেস যাচাই করেন এবং সেই অনুযায়ী আলাদা নির্দেশনা দেন।</p></article>
    <article><h3>মোস্তাক আহমেদ</h3><p class="role">শারীরিক প্রশিক্ষক, সাবেক সেনাসদস্য</p><p>শারীরিক শক্তি ও শৃঙ্খলা গড়ে তোলেন। সেনা, নৌ, বিমান ও পুলিশের প্রার্থীদের মাঠের প্রস্তুতি তাঁর হাতে।</p></article>
    <article><h3>মোঃ মোবারক হোসেন</h3><p class="role">অ্যাডমিন অফিসার ও শিক্ষার্থী সমন্বয়ক</p><p>একাডেমির দাপ্তরিক কাজ দেখেন এবং প্রত্যেক শিক্ষার্থীর অগ্রগতির হিসাব রাখেন।</p></article></div>
  </div></section>

  <section class="apply" id="apply"><div class="wrap apply-in">
    <div class="apply-side"><h2>দরখাস্তটি পূরণ করুন</h2><p>খালি জায়গাগুলো পূরণ করে পাঠান। লেখাটি হোয়াটসঅ্যাপে খুলবে, পাঠানোর আগে দেখে নিতে পারবেন।</p></div>
    <form class="letter" id="letter" novalidate>
      <p>বরাবর<br>পরিচালক<br>অরিয়ান ডিফেন্স একাডেমি<br>মিরপুর-১, ঢাকা</p>
      <p><strong>বিষয়: ভর্তির জন্য আবেদন।</strong></p>
      <p>জনাব,</p>
      <p class="fill">বিনীত নিবেদন এই যে, আমি <span class="keep"><label><span class="sr">আপনার নাম</span><input name="name" autocomplete="name" placeholder="আপনার নাম" required></label>,</span> <label><span class="sr">জেলা</span><input name="district" placeholder="জেলা" required class="short"></label> জেলার বাসিন্দা। আমি <label><span class="sr">বাহিনী</span><select name="force">{options}</select></label> নিয়োগের প্রস্তুতির জন্য আপনার একাডেমির <label><span class="sr">প্রোগ্রাম</span><select name="mode"><option>অফলাইন</option><option>অনলাইন</option></select></label> প্রোগ্রামে ভর্তি হতে চাই। আমার ফোন নম্বর <span class="keep"><label><span class="sr">ফোন নম্বর</span><input name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="০১XXXXXXXXX" required></label>।</span></p>
      <p>অতএব, ভর্তির নিয়ম ও ফি জানিয়ে বাধিত করবেন।</p>
      <p class="sign">বিনীত<br><span id="sign">&nbsp;</span></p>
      <p class="err" id="err" role="alert"></p>
      <button class="btn btn-red" type="submit">হোয়াটসঅ্যাপে পাঠান</button>
    </form>
  </div></section>

  <section class="contact wrap" id="contact">
    <div><h2>একাডেমিতে আসুন</h2><address>প্লট-৫, ব্লক-বি, কালওয়ালা পাড়া মেইন রোড, সমিতি ভবন, মিরপুর-১, ঢাকা-১২১৬</address>
    <a class="link" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&amp;query=%E0%A6%B8%E0%A6%AE%E0%A6%BF%E0%A6%A4%E0%A6%BF+%E0%A6%AD%E0%A6%AC%E0%A6%A8+%E0%A6%95%E0%A6%BE%E0%A6%B2%E0%A6%93%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%B2%E0%A6%BE+%E0%A6%AA%E0%A6%BE%E0%A6%A1%E0%A6%BC%E0%A6%BE+%E0%A6%AE%E0%A6%BF%E0%A6%B0%E0%A6%AA%E0%A7%81%E0%A6%B0-%E0%A7%A7+%E0%A6%A2%E0%A6%BE%E0%A6%95%E0%A6%BE">ম্যাপে দেখুন</a></div>
    <dl class="hours"><div><dt>শনিবার থেকে বৃহস্পতিবার</dt><dd>সকাল ৮টা থেকে রাত ৯টা</dd></div><div><dt>শুক্রবার (নামাজের বিরতিসহ)</dt><dd>সকাল ৯টা থেকে রাত ৯টা</dd></div><div><dt>সরকারি ছুটির দিন</dt><dd>আসার আগে ফোন করুন</dd></div></dl>
    <div class="reach"><a class="tel" href="tel:+8801751510462">০১৭৫১-৫১০৪৬২</a><a class="tel" href="tel:+8801619687824">০১৬১৯-৬৮৭৮২৪</a><a class="link mail" href="mailto:oriandefencecoachingcentre@gmail.com">oriandefencecoachingcentre@<wbr>gmail.com</a></div>
  </section>
</main>
<footer class="foot"><div class="wrap"><img src="{U}03/logo-1.png" alt="" width="88" height="88" loading="lazy"><p>অরিয়ান ডিফেন্স একাডেমি</p><a href="https://www.facebook.com/profile.php?id=61571444745444" target="_blank" rel="noopener">ফেসবুক</a><a href="https://www.tiktok.com/@oriandefencecoaching" target="_blank" rel="noopener">টিকটক</a></div></footer>
<dialog class="viewer" aria-label="বড় ছবি"><button type="button" class="btn">বন্ধ করুন</button><img alt=""><p></p></dialog>
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''
open("index.html", "w", encoding="utf-8").write(html)
