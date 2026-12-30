<!DOCTYPE html>
<html lang="zh-TW">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>吉伊卡哇醫療展覽小天地｜輔具・長照・遠距與智慧醫療</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700;900&display=swap" rel="stylesheet">
  <style>
    body {
      font-family: 'Noto Sans TC', sans-serif;
      background-color: #FFFDF7;
      background-image: radial-gradient(#FDE6E9 1.5px, transparent 1.5px);
      background-size: 24px 24px;
      color: #4A3F35;
    }
    .chiikawa-card {
      background: #FFFFFF;
      border: 2.5px solid #5C4B42;
      border-radius: 24px;
      box-shadow: 0 6px 0 #EEDBD0;
      transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    .chiikawa-card:hover {
      transform: translateY(-3px);
      box-shadow: 0 9px 0 #EEDBD0;
    }
    .pill-btn {
      border: 2px solid #5C4B42;
      transition: all 0.15s ease;
    }
    .pill-btn.active {
      background-color: #FFB7C5;
      color: #4A3F35;
      box-shadow: 0 3px 0 #5C4B42;
    }
  </style>
</head>
<body class="min-h-screen pb-16">

  <!-- 頂部可愛導覽列 -->
  <header class="sticky top-0 z-20 bg-[#FFF9E6]/95 backdrop-blur border-b-[3px] border-[#5C4B42]">
    <div class="max-w-6xl mx-auto px-4 py-4 flex flex-wrap items-center justify-between gap-3">
      <div class="flex items-center gap-3">
        <div class="w-12 h-12 rounded-full bg-white border-[2.5px] border-[#5C4B42] flex items-center justify-center text-2xl shadow-sm">
          🐹
        </div>
        <div>
          <h1 class="text-xl sm:text-2xl font-black tracking-tight text-[#4A3F35]">
            醫療展覽小天地 <span class="text-[#E06D8A]">♪</span>
          </h1>
          <p class="text-xs sm:text-sm text-[#7A6A5F] font-medium">
            國內外｜輔具・長照・遠距醫療・智慧醫療（自動同步）
          </p>
        </div>
      </div>

      <div class="flex items-center gap-2">
        <span id="last-updated" class="text-xs bg-white border-2 border-[#5C4B42] px-3 py-1.5 rounded-full font-bold text-[#6E5C50]">
          同步狀態：讀取中...
        </span>
      </div>
    </div>
  </header>

  <main class="max-w-6xl mx-auto px-4 mt-8">

    <!-- 篩選控制區 -->
    <section class="chiikawa-card p-5 sm:p-6 mb-8 bg-[#FFFDF9]">
      <div class="grid grid-cols-1 md:grid-cols-12 gap-4 items-center">
        <!-- 關鍵字搜尋 -->
        <div class="md:col-span-5">
          <label class="block text-xs font-bold mb-1.5 text-[#7A6A5F]">🔍 搜尋展覽名稱或地點</label>
          <input id="search-input" type="text" placeholder="例如：台北、輔具、日本、AI..."
            class="w-full px-4 py-2.5 rounded-2xl border-2 border-[#5C4B42] bg-white focus:outline-none focus:ring-2 focus:ring-[#FFB7C5] text-sm font-medium" />
        </div>

        <!-- 地區篩選 -->
        <div class="md:col-span-4">
          <label class="block text-xs font-bold mb-1.5 text-[#7A6A5F]">🌏 地區</label>
          <div class="flex gap-2">
            <button data-region="all" class="region-btn pill-btn active flex-1 py-2 rounded-full text-sm font-bold bg-white">全部</button>
            <button data-region="domestic" class="region-btn pill-btn flex-1 py-2 rounded-full text-sm font-bold bg-white">國內</button>
            <button data-region="international" class="region-btn pill-btn flex-1 py-2 rounded-full text-sm font-bold bg-white">國外</button>
          </div>
        </div>

        <!-- 月份篩選 -->
        <div class="md:col-span-3">
          <label class="block text-xs font-bold mb-1.5 text-[#7A6A5F]">📅 月份</label>
          <select id="month-select"
            class="w-full px-4 py-2.5 rounded-2xl border-2 border-[#5C4B42] bg-white focus:outline-none text-sm font-bold">
            <option value="all">全部月份</option>
            <option value="01">1 月</option><option value="02">2 月</option>
            <option value="03">3 月</option><option value="04">4 月</option>
            <option value="05">5 月</option><option value="06">6 月</option>
            <option value="07">7 月</option><option value="08">8 月</option>
            <option value="09">9 月</option><option value="10">10 月</option>
            <option value="11">11 月</option><option value="12">12 月</option>
          </select>
        </div>
      </div>

      <!-- 領域標籤篩選 -->
      <div class="mt-5 pt-4 border-t-2 border-dashed border-[#EEDBD0]">
        <label class="block text-xs font-bold mb-2 text-[#7A6A5F]">✨ 展覽領域</label>
        <div class="flex flex-wrap gap-2">
          <button data-cat="all" class="cat-btn pill-btn active px-4 py-1.5 rounded-full text-sm font-bold bg-white">全部領域</button>
          <button data-cat="輔具" class="cat-btn pill-btn px-4 py-1.5 rounded-full text-sm font-bold bg-[#E6F4FA]">🩼 輔具</button>
          <button data-cat="長照" class="cat-btn pill-btn px-4 py-1.5 rounded-full text-sm font-bold bg-[#FFF0D4]">🏡 長照</button>
          <button data-cat="遠距醫療" class="cat-btn pill-btn px-4 py-1.5 rounded-full text-sm font-bold bg-[#EAF7E8]">📡 遠距醫療</button>
          <button data-cat="智慧醫療" class="cat-btn pill-btn px-4 py-1.5 rounded-full text-sm font-bold bg-[#FDE8EF]">🤖 智慧醫療</button>
        </div>
      </div>
    </section>

    <!-- 數量提示 -->
    <div class="flex items-center justify-between mb-4 px-1">
      <p class="text-sm font-bold text-[#6E5C50]">
        目前找到 <span id="count-num" class="text-[#E06D8A] text-lg font-black">0</span> 檔展覽
      </p>
    </div>

    <!-- 展覽卡片列表 -->
    <section id="expo-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6"></section>

    <!-- 無資料提示 -->
    <div id="empty-state" class="hidden text-center py-16 chiikawa-card bg-white mt-4">
      <div class="text-5xl mb-3">🥹</div>
      <p class="text-lg font-bold text-[#4A3F35]">找不到符合條件的展覽呢…</p>
      <p class="text-sm text-[#7A6A5F] mt-1">試試看調整篩選條件或關鍵字吧！</p>
    </div>

  </main>

  <script>
    // 備援資料（當同目錄尚無 data.json 時自動使用）
    const fallbackData = {
      updated_at: "2026-12-30",
      expos: [
        {
          id: 1,
          title: "ATLife 臺灣輔具暨長期照護大展",
          date: "2027-05-14 ~ 2027-05-17",
          month: "05",
          location: "台北南港展覽館 1 館",
          region: "domestic",
          categories: ["輔具", "長照", "智慧醫療"],
          description: "台灣最具代表性的輔具與長期照護專業展覽，展示最新行動輔具、智慧照護與居家無障礙方案。",
          url: "https://www.chanchao.com.tw/ATLife/"
        },
        {
          id: 2,
          title: "台灣醫療科技展 (Healthcare+ Expo Taiwan)",
          date: "2027-12-02 ~ 2027-12-05",
          month: "12",
          location: "台北南港展覽館 1 館",
          region: "domestic",
          categories: ["智慧醫療", "遠距醫療", "長照"],
          description: "串聯醫院、ICT 與生醫產業，聚焦 AI 智慧醫療、遠距監測、精準健康與數位轉型。",
          url: "https://expo.taiwan-healthcare.org/"
        },
        {
          id: 3,
          title: "MEDICA 德國杜塞道夫醫療器材展",
          date: "2027-11-15 ~ 2027-11-18",
          month: "11",
          location: "德國杜塞道夫展覽中心",
          region: "international",
          categories: ["智慧醫療", "遠距醫療", "輔具"],
          description: "全球規模最大的醫療器材與數位健康展會，涵蓋遠距醫療設備、復健輔具與智慧醫院系統。",
          url: "https://www.medica-tradefair.com/"
        },
        {
          id: 4,
          title: "H.C.R. 日本國際福祉機器展",
          date: "2027-10-06 ~ 2027-10-08",
          month: "10",
          location: "東京國際展示場 (Tokyo Big Sight)",
          region: "international",
          categories: ["輔具", "長照"],
          description: "亞洲最大規模的福祉輔具與高齡照護展覽，匯集全球最新介護機器人與無障礙生活用品。",
          url: "https://www.hcr.or.jp/"
        }
      ]
    };

    let allExpos = [];
    let state = { search: "", region: "all", month: "all", category: "all" };

    const catColor = {
      "輔具": "bg-[#E6F4FA]",
      "長照": "bg-[#FFF0D4]",
      "遠距醫療": "bg-[#EAF7E8]",
      "智慧醫療": "bg-[#FDE8EF]"
    };

    async function loadData() {
      try {
        const res = await fetch("./data.json?t=" + Date.now());
        if (!res.ok) throw new Error("No data.json");
        const data = await res.json();
        allExpos = data.expos || [];
        document.getElementById("last-updated").textContent = "自動同步：" + (data.updated_at || "今日");
      } catch {
        allExpos = fallbackData.expos;
        document.getElementById("last-updated").textContent = "示範資料：" + fallbackData.updated_at;
      }
      render();
    }

    function render() {
      const grid = document.getElementById("expo-grid");
      const empty = document.getElementById("empty-state");

      const filtered = allExpos.filter(item => {
        const matchSearch =
          !state.search ||
          item.title.toLowerCase().includes(state.search) ||
          item.location.toLowerCase().includes(state.search) ||
          item.description.toLowerCase().includes(state.search);
        const matchRegion = state.region === "all" || item.region === state.region;
        const matchMonth = state.month === "all" || item.month === state.month;
        const matchCat = state.category === "all" || (item.categories || []).includes(state.category);
        return matchSearch && matchRegion && matchMonth && matchCat;
      });

      document.getElementById("count-num").textContent = filtered.length;

      if (filtered.length === 0) {
        grid.innerHTML = "";
        empty.classList.remove("hidden");
        return;
      }
      empty.classList.add("hidden");

      grid.innerHTML = filtered.map(item => `
        <article class="chiikawa-card p-5 flex flex-col justify-between">
          <div>
            <div class="flex items-center justify-between gap-2 mb-3">
              <span class="text-xs font-black px-3 py-1 rounded-full border-2 border-[#5C4B42] ${item.region === 'domestic' ? 'bg-[#FFF3B0]' : 'bg-[#D8F3DC]'}">
                ${item.region === 'domestic' ? '🇹🇼 國內' : '🌍 國外'}
              </span>
              <span class="text-xs font-bold text-[#7A6A5F]">${item.date}</span>
            </div>

            <h2 class="text-lg font-black text-[#4A3F35] leading-snug mb-2">
              ${item.title}
            </h2>

            <p class="text-xs font-bold text-[#8A7568] mb-3">📍 ${item.location}</p>
            <p class="text-sm text-[#5C4B42] leading-relaxed mb-4">${item.description}</p>

            <div class="flex flex-wrap gap-1.5 mb-5">
              ${(item.categories || []).map(c => `
                <span class="text-xs font-bold px-2.5 py-1 rounded-full border border-[#5C4B42] ${catColor[c] || 'bg-white'}">
                  ${c}
                </span>
              `).join("")}
            </div>
          </div>

          <a href="${item.url}" target="_blank" rel="noopener noreferrer"
            class="block text-center w-full py-2.5 rounded-full border-2 border-[#5C4B42] bg-[#FFB7C5] hover:bg-[#FFA3B5] font-black text-sm text-[#4A3F35] shadow-[0_3px_0_#5C4B42] active:translate-y-[2px] active:shadow-none transition">
            前往官網查看 →
          </a>
        </article>
      `).join("");
    }

    // 綁定事件
    document.getElementById("search-input").addEventListener("input", e => {
      state.search = e.target.value.trim().toLowerCase();
      render();
    });

    document.getElementById("month-select").addEventListener("change", e => {
      state.month = e.target.value;
      render();
    });

    document.querySelectorAll(".region-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".region-btn").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        state.region = btn.dataset.region;
        render();
      });
    });

    document.querySelectorAll(".cat-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".cat-btn").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        state.category = btn.dataset.cat;
        render();
      });
    });

    loadData();
  </script>
</body>
</html>
