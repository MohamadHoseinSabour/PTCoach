(() => {
  "use strict";

  const STORAGE_KEY = "ptcoach_mobile_state_v1";

  const EXERCISES = {
    A: [
      {
        id: "leg-press",
        fa: "پرس پا دستگاه (یا اسکوات گابلت دمبل)",
        en: "Leg Press Machine",
        muscles: "چهارسر ران، باسن",
        sets: 3,
        reps: "8-12",
        restSec: 120,
        rpe: "7-8",
        img: "assets/exercises/leg-press.jpg",
        videoQuery: "how to do leg press machine proper form",
        cues: "پاها به اندازه عرض شانه روی صفحه؛ زانوها تا حدود ۹۰ درجه خم شوند و کمر اصلاً از پشتی جدا نشود. در بالا زانو را قفل نکنید.",
        alt: "اسکوات گابلت با یک دمبل جلوی سینه",
      },
      {
        id: "chest-press",
        fa: "پرس سینه دستگاه (یا دمبل)",
        en: "Chest Press Machine / Dumbbell",
        muscles: "سینه، سرشانه قدامی، پشت‌بازو",
        sets: 3,
        reps: "8-12",
        restSec: 120,
        rpe: "7-8",
        img: "assets/exercises/chest-press.jpg",
        videoQuery: "dumbbell chest press proper form tutorial",
        cues: "کتف‌ها را به نیمکت تکیه دهید، آرنج‌ها با زاویه حدود ۴۵ درجه از بدن حرکت کنند. کاملاً ایمن برای تمرین تک‌نفره بدون یار.",
        alt: "پرس سینه دمبل روی میز تخت",
      },
      {
        id: "lat-pulldown",
        fa: "لت پول‌داون (زیربغل سیم‌کش)",
        en: "Lat Pulldown",
        muscles: "زیربغل، میانه پشت، جلوبازو",
        sets: 3,
        reps: "10-12",
        restSec: 120,
        rpe: "7-8",
        img: "assets/exercises/lat-pulldown.jpg",
        videoQuery: "lat pulldown proper form tutorial",
        cues: "میله را کمی بازتر از عرض شانه بگیرید و با بالا نگه داشتن سینه به سمت بالای سینه بکشید (هرگز پشت گردن نکشید).",
        alt: "زیربغل دستگاه یا بارفیکس کمکی",
      },
      {
        id: "shoulder-press",
        fa: "سرشانه دمبل یا دستگاه نشسته",
        en: "Seated Shoulder Press",
        muscles: "سرشانه، پشت‌بازو",
        sets: 2,
        reps: "10-12",
        restSec: 90,
        rpe: "7-8",
        img: "assets/exercises/shoulder-press.jpg",
        videoQuery: "seated dumbbell shoulder press form",
        cues: "کمر را زیاد قوس ندهید، شکم منقبض باشد و دمبل‌ها را با کنترل بالا ببرید و تا سطح گوش پایین بیاورید.",
        alt: "سرشانه دستگاه نشسته",
      },
      {
        id: "triceps-pushdown",
        fa: "پشت‌بازو سیم‌کش",
        en: "Cable Triceps Pushdown",
        muscles: "پشت‌بازو",
        sets: 2,
        reps: "10-15",
        restSec: 75,
        rpe: "8",
        img: "assets/exercises/triceps-pushdown.gif",
        videoQuery: "cable tricep pushdown proper form",
        cues: "آرنج‌ها را کاملاً کنار پهلو ثابت نگه دارید و فقط ساعد را پایین و بالا حرکت دهید.",
        alt: "پشت‌بازو طناب سیم‌کش",
      },
      {
        id: "plank",
        fa: "پلانک",
        en: "Front Plank",
        muscles: "میان‌تنه (Core)",
        sets: 3,
        reps: "30-45s",
        restSec: 60,
        rpe: "7",
        img: "assets/exercises/plank.jpg",
        videoQuery: "proper plank form tutorial",
        cues: "آرنج‌ها زیر شانه، شکم و باسن منقبض و کمر صاف؛ اجازه ندهید گودی کمر بیفتد.",
        alt: "پلانک روی زانو یا کرانچ کنترل‌شده",
      },
    ],
    B: [
      {
        id: "leg-curl",
        fa: "پشت‌پا دستگاه (نشسته یا خوابیده)",
        en: "Seated / Lying Leg Curl",
        muscles: "همسترینگ",
        sets: 3,
        reps: "10-12",
        restSec: 90,
        rpe: "7-8",
        img: "assets/exercises/leg-curl.png",
        videoQuery: "seated leg curl machine proper form",
        cues: "محور چرخش دستگاه را دقیقاً هم‌سطح زانو تنظیم کنید و حرکت را آرام و کامل انجام دهید.",
        alt: "پشت‌پا خوابیده دستگاه",
      },
      {
        id: "hip-thrust",
        fa: "هیپ‌تراست دستگاه/دمبل (یا فیله ۴۵ درجه)",
        en: "Hip Thrust / Back Extension",
        muscles: "باسن و زنجیره خلفی",
        sets: 3,
        reps: "10-12",
        restSec: 120,
        rpe: "7-8",
        img: "assets/exercises/hip-thrust.gif",
        videoQuery: "dumbbell hip thrust proper form",
        cues: "جایگزین ایمن برای ددلیفت؛ پاشنه‌ها را به زمین فشار دهید و در بالا باسن را منقبض کنید بدون قوس دادن زیاد به کمر.",
        alt: "فیله کمر ۴۵ درجه کنترل‌شده بدون وزنه",
      },
      {
        id: "incline-press",
        fa: "پرس بالاسینه دمبل یا دستگاه",
        en: "Incline Dumbbell Press",
        muscles: "بالاسینه، سرشانه قدامی",
        sets: 3,
        reps: "8-12",
        restSec: 120,
        rpe: "7-8",
        img: "assets/exercises/incline-press.png",
        videoQuery: "incline dumbbell chest press form",
        cues: "زاویه میز حدود ۳۰ درجه باشد و دمبل‌ها را با کنترل تا کنار بالای سینه پایین بیاورید.",
        alt: "پرس بالاسینه دستگاه",
      },
      {
        id: "seated-row",
        fa: "قایقی نشسته سیم‌کش",
        en: "Seated Cable Row",
        muscles: "میانه پشت، زیربغل",
        sets: 3,
        reps: "10-12",
        restSec: 120,
        rpe: "7-8",
        img: "assets/exercises/seated-row.png",
        videoQuery: "seated cable row proper form",
        cues: "پشت صاف و سینه بالا؛ دستگیره را به سمت ناف بکشید و در پایان کتف‌ها را به هم نزدیک کنید.",
        alt: "زیربغل دستگاه تکیه‌دار",
      },
      {
        id: "lateral-raise",
        fa: "نشر جانب دمبل یا سیم‌کش",
        en: "Dumbbell Lateral Raise",
        muscles: "سرشانه میانی",
        sets: 3,
        reps: "12-15",
        restSec: 75,
        rpe: "8",
        img: "assets/exercises/lateral-raise.jpg",
        videoQuery: "dumbbell lateral raise proper form",
        cues: "با وزنه سبک تا متوسط و کنترل کامل تا هم‌سطح شانه بالا ببرید؛ از تاب دادن کمر خودداری کنید.",
        alt: "نشر جانب تک‌دست سیم‌کش",
      },
      {
        id: "bicep-curl",
        fa: "جلوبازو دمبل یا سیم‌کش",
        en: "Dumbbell / Cable Biceps Curl",
        muscles: "جلوبازو",
        sets: 2,
        reps: "10-15",
        restSec: 75,
        rpe: "8",
        img: "assets/exercises/bicep-curl.png",
        videoQuery: "dumbbell bicep curl proper form",
        cues: "آرنج‌ها کنار بدن ثابت بمانند و وزنه را بدون پرتاب کردن کمر بالا و پایین ببرید.",
        alt: "جلوبازو سیم‌کش ایستاده",
      },
    ],
  };

  const DAILY_TASKS = [
    { id: "lunch_salad", text: "سالاد یا سبزی قبل از ناهار + کنترل روغن و برنج (۵–۶ قاشق)" },
    { id: "protein_addon", text: "تامین پروتئین ناهار (تخم‌مرغ آب‌پز یا ماست معمولی کنار غذاهای بدون گوشت)" },
    { id: "snack_cap", text: "کنترل عصرانه (حداکثر ۱ میوه + ۶–۸ مغز یا ۱–۲ خرما)" },
    { id: "dinner_protein", text: "شام ساده پُرپروتئین پیش از بستن پنجره ۱۶:۸" },
    { id: "tea_spacing", text: "فاصله ۱–۲ ساعته چای، قهوه و لبنیات زیاد از وعده یا مکمل" },
  ];

  function defaultState() {
    return {
      theme: "light",
      fastStartIso: null,
      setsDone: {},
      loads: {},
      dailyChecks: {},
      water: 0,
      logs: [],
    };
  }

  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return defaultState();
      return { ...defaultState(), ...JSON.parse(raw) };
    } catch {
      return defaultState();
    }
  }

  let state = loadState();
  function saveState() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch {
      /* ignore storage quota errors */
    }
  }

  // Theme
  function applyTheme() {
    document.documentElement.setAttribute("data-theme", state.theme);
    const icon = document.getElementById("themeIcon");
    if (icon) icon.textContent = state.theme === "dark" ? "☀️" : "🌙";
  }
  document.getElementById("themeToggle")?.addEventListener("click", () => {
    state.theme = state.theme === "dark" ? "light" : "dark";
    saveState();
    applyTheme();
  });
  applyTheme();

  // Exercise Rendering
  function renderSession(key, containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;
    container.innerHTML = "";
    EXERCISES[key].forEach((ex) => {
      const savedLoad = state.loads[ex.id] || { weight: "", reps: "" };
      const doneArr = state.setsDone[ex.id] || Array(ex.sets).fill(false);
      const allDone = doneArr.length === ex.sets && doneArr.every(Boolean);

      const card = document.createElement("article");
      card.className = `ex-card${allDone ? " is-done" : ""}`;

      const setsHtml = Array.from({ length: ex.sets }, (_, idx) => {
        const checked = doneArr[idx] ? "checked" : "";
        return `<label class="set-check"><input type="checkbox" data-ex="${ex.id}" data-session="${key}" data-set="${idx}" ${checked} /> ست ${idx + 1}</label>`;
      }).join("");

      const ytUrl = `https://www.youtube.com/results?search_query=${encodeURIComponent(ex.videoQuery)}`;

      card.innerHTML = `
        <div class="ex-card__media">
          <img src="${ex.img}" alt="${ex.en}" loading="lazy" />
        </div>
        <div class="ex-card__body">
          <div class="ex-card__header">
            <div>
              <h3 class="ex-card__title">${ex.fa}</h3>
              <span class="ex-card__en">${ex.en}</span>
            </div>
            <span class="badge">${ex.muscles}</span>
          </div>

          <div class="ex-specs">
            <div><span class="muted">ست × تکرار</span><strong class="mono">${ex.sets} × ${ex.reps}</strong></div>
            <div><span class="muted">استراحت</span><strong class="mono">${ex.restSec}s</strong></div>
            <div><span class="muted">RPE</span><strong class="mono">${ex.rpe}</strong></div>
          </div>

          <div class="set-row">${setsHtml}</div>

          <div class="load-row">
            <label class="field">
              <span>وزنه (kg)</span>
              <input type="number" step="0.5" min="0" placeholder="مثلاً 20" value="${savedLoad.weight}" data-load-weight="${ex.id}" />
            </label>
            <label class="field">
              <span>تکرار ثبت‌شده</span>
              <input type="text" maxlength="20" placeholder="مثلاً 10-10-10" value="${savedLoad.reps}" data-load-reps="${ex.id}" />
            </label>
            <button type="button" class="btn btn--secondary btn--sm" data-start-rest="${ex.restSec}" data-rest-label="${ex.fa}">تایمر ${ex.restSec}s</button>
          </div>

          <details class="ex-details">
            <summary>نحوه اجرای صحیح، جایگزین و ویدیو آموزشی ▾</summary>
            <p>${ex.cues}</p>
            <p><strong>جایگزین:</strong> ${ex.alt}</p>
            <div class="ex-links">
              <a href="${ytUrl}" target="_blank" rel="noopener noreferrer" class="btn btn--primary btn--sm">مشاهده ویدیو آموزشی در YouTube ↗</a>
            </div>
          </details>
        </div>
      `;
      container.appendChild(card);
    });
    updateSessionProgress(key);
  }

  function updateSessionProgress(key) {
    const badge = document.getElementById(`progress${key}`);
    if (!badge) return;
    const list = EXERCISES[key];
    let doneCount = 0;
    list.forEach((ex) => {
      const arr = state.setsDone[ex.id] || [];
      if (arr.length === ex.sets && arr.every(Boolean)) doneCount += 1;
    });
    badge.textContent = `${doneCount} / ${list.length} تکمیل`;
  }

  document.addEventListener("change", (e) => {
    const t = e.target;
    if (t.matches("input[data-ex]")) {
      const exId = t.dataset.ex;
      const sess = t.dataset.session;
      const idx = Number(t.dataset.set);
      const totalSets = EXERCISES[sess].find((x) => x.id === exId).sets;
      const arr = state.setsDone[exId] ? [...state.setsDone[exId]] : Array(totalSets).fill(false);
      arr[idx] = t.checked;
      state.setsDone[exId] = arr;
      saveState();
      const card = t.closest(".ex-card");
      if (card) card.classList.toggle("is-done", arr.length === totalSets && arr.every(Boolean));
      updateSessionProgress(sess);
    } else if (t.matches("input[data-load-weight]")) {
      const id = t.dataset.loadWeight;
      state.loads[id] = { ...(state.loads[id] || {}), weight: t.value };
      saveState();
    } else if (t.matches("input[data-load-reps]")) {
      const id = t.dataset.loadReps;
      state.loads[id] = { ...(state.loads[id] || {}), reps: t.value };
      saveState();
    }
  });

  document.querySelectorAll("[data-reset-session]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const key = btn.dataset.resetSession;
      EXERCISES[key].forEach((ex) => {
        delete state.setsDone[ex.id];
      });
      saveState();
      renderSession(key, key === "A" ? "gridA" : "gridB");
    });
  });

  renderSession("A", "gridA");
  renderSession("B", "gridB");

  // Rest Timer
  let restInterval = null;
  let restRemaining = 120;
  const restDisplay = document.getElementById("restDisplay");
  const restTargetBadge = document.getElementById("restTargetBadge");

  function fmtMMSS(sec) {
    const m = String(Math.floor(sec / 60)).padStart(2, "0");
    const s = String(sec % 60).padStart(2, "0");
    return `${m}:${s}`;
  }

  function beepDone() {
    try {
      const ctx = new (window.AudioContext || window.webkitAudioContext)();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = "sine";
      osc.frequency.value = 880;
      gain.gain.value = 0.12;
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      osc.stop(ctx.currentTime + 0.25);
    } catch {
      /* audio optional */
    }
    if (navigator.vibrate) navigator.vibrate([180, 80, 180]);
  }

  function startRestTimer(seconds, label = "استراحت") {
    clearInterval(restInterval);
    restRemaining = seconds;
    if (restTargetBadge) restTargetBadge.textContent = label;
    if (restDisplay) restDisplay.textContent = fmtMMSS(restRemaining);
    restInterval = setInterval(() => {
      restRemaining -= 1;
      if (restRemaining <= 0) {
        clearInterval(restInterval);
        if (restDisplay) restDisplay.textContent = "00:00";
        if (restTargetBadge) restTargetBadge.textContent = "ست بعدی!";
        beepDone();
        return;
      }
      if (restDisplay) restDisplay.textContent = fmtMMSS(restRemaining);
    }, 1000);
  }

  document.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-start-rest]");
    if (btn) {
      startRestTimer(Number(btn.dataset.startRest), btn.dataset.restLabel);
      document.getElementById("overview")?.scrollIntoView({ behavior: "smooth" });
      return;
    }
    const preset = e.target.closest("[data-rest]");
    if (preset) {
      startRestTimer(Number(preset.dataset.rest), "تایمر دستی");
    }
  });

  document.getElementById("restStopBtn")?.addEventListener("click", () => {
    clearInterval(restInterval);
    if (restDisplay) restDisplay.textContent = "02:00";
    if (restTargetBadge) restTargetBadge.textContent = "آماده";
  });

  // 16:8 Fasting Timer
  const fastElapsedEl = document.getElementById("fastElapsed");
  const fastProgressEl = document.getElementById("fastProgress");
  const fastStatusEl = document.getElementById("fastStatusText");
  const fastToggleBtn = document.getElementById("fastToggleBtn");
  const navFastBadge = document.getElementById("navFastBadge");

  function updateFastingUI() {
    if (!state.fastStartIso) {
      if (fastElapsedEl) fastElapsedEl.textContent = "00:00:00";
      if (fastProgressEl) fastProgressEl.style.width = "0%";
      if (fastStatusEl) fastStatusEl.textContent = "پنجره پیشنهادی: ۱۲:۳۰ تا ۲۰:۳۰ — برای شروع فست دکمه زیر را بزنید.";
      if (fastToggleBtn) fastToggleBtn.textContent = "شروع فست جدید";
      if (navFastBadge) {
        navFastBadge.textContent = "فست غیرفعال";
        navFastBadge.className = "pill";
      }
      return;
    }
    const startMs = new Date(state.fastStartIso).getTime();
    const diffSec = Math.max(0, Math.floor((Date.now() - startMs) / 1000));
    const hrs = Math.floor(diffSec / 3600);
    const mins = Math.floor((diffSec % 3600) / 60);
    const secs = diffSec % 60;
    const txt = `${String(hrs).padStart(2, "0")}:${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
    const pct = Math.min(100, (diffSec / (16 * 3600)) * 100);

    if (fastElapsedEl) fastElapsedEl.textContent = txt;
    if (fastProgressEl) fastProgressEl.style.width = `${pct.toFixed(1)}%`;
    if (fastToggleBtn) fastToggleBtn.textContent = "پایان فست (باز کردن وعده)";
    if (fastStatusEl) {
      fastStatusEl.textContent = hrs >= 16 ? "هدف ۱۶ ساعته تکمیل شد! می‌توانید پنجره غذایی را باز کنید." : `در حال ناشتا — هدف ۱۶:۰۰ (${pct.toFixed(0)}٪)`;
    }
    if (navFastBadge) {
      navFastBadge.textContent = `فست ${String(hrs).padStart(2, "0")}:${String(mins).padStart(2, "0")}`;
      navFastBadge.className = "pill pill--active";
    }
  }

  fastToggleBtn?.addEventListener("click", () => {
    state.fastStartIso = state.fastStartIso ? null : new Date().toISOString();
    saveState();
    updateFastingUI();
  });
  document.getElementById("fastResetBtn")?.addEventListener("click", () => {
    state.fastStartIso = null;
    saveState();
    updateFastingUI();
  });
  updateFastingUI();
  setInterval(updateFastingUI, 1000);

  // Daily Nutrition & Water Checklist
  function renderDailyChecklist() {
    const wrap = document.getElementById("dailyChecklist");
    if (!wrap) return;
    wrap.innerHTML = "";
    DAILY_TASKS.forEach((task) => {
      const label = document.createElement("label");
      label.className = "check-item";
      const checked = state.dailyChecks[task.id] ? "checked" : "";
      label.innerHTML = `<input type="checkbox" data-daily="${task.id}" ${checked} /><span>${task.text}</span>`;
      wrap.appendChild(label);
    });
    const wc = document.getElementById("waterCount");
    if (wc) wc.textContent = String(state.water);
  }

  document.addEventListener("change", (e) => {
    if (e.target.matches("input[data-daily]")) {
      state.dailyChecks[e.target.dataset.daily] = e.target.checked;
      saveState();
    }
  });
  document.getElementById("waterAdd")?.addEventListener("click", () => {
    state.water = Math.min(20, state.water + 1);
    saveState();
    renderDailyChecklist();
  });
  document.getElementById("waterSub")?.addEventListener("click", () => {
    state.water = Math.max(0, state.water - 1);
    saveState();
    renderDailyChecklist();
  });
  document.getElementById("resetDailyBtn")?.addEventListener("click", () => {
    state.dailyChecks = {};
    state.water = 0;
    saveState();
    renderDailyChecklist();
  });
  renderDailyChecklist();

  // Browser-Only Personal Log & SVG Chart
  const logDateInput = document.getElementById("logDate");
  if (logDateInput && !logDateInput.value) {
    logDateInput.value = new Date().toISOString().slice(0, 10);
  }

  function renderTracker() {
    const listEl = document.getElementById("logHistoryList");
    const chartEl = document.getElementById("chartContainer");
    const countBadge = document.getElementById("logCountBadge");
    const logs = [...state.logs].sort((a, b) => a.date.localeCompare(b.date));

    if (countBadge) countBadge.textContent = `${logs.length} رکورد`;
    if (listEl) {
      listEl.innerHTML = "";
      [...logs].reverse().forEach((item) => {
        const li = document.createElement("li");
        const waistPart = item.waist ? ` • کمر ${item.waist} cm` : "";
        const notePart = item.note ? ` — ${item.note}` : "";
        li.innerHTML = `<span><strong class="mono">${item.date}</strong>: <span class="mono">${item.weight} kg</span>${waistPart}${notePart}</span><button type="button" class="btn btn--ghost btn--sm" data-del-log="${item.id}">حذف</button>`;
        listEl.appendChild(li);
      });
    }

    if (!chartEl) return;
    if (logs.length === 0) {
      chartEl.innerHTML = `<p class="muted small">هنوز وزنی در حافظه مرورگر ثبت نشده است. اولین عدد را وارد کنید تا نمودار رسم شود.</p>`;
      return;
    }

    const w = 560, h = 180, padL = 44, padR = 18, padT = 18, padB = 28;
    const weights = logs.map((x) => Number(x.weight));
    const minW = Math.min(...weights) - 1;
    const maxW = Math.max(...weights) + 1;
    const span = Math.max(maxW - minW, 1);

    const pts = logs.map((item, i) => {
      const x = logs.length === 1 ? padL + (w - padL - padR) / 2 : padL + (i / (logs.length - 1)) * (w - padL - padR);
      const y = padT + (1 - (Number(item.weight) - minW) / span) * (h - padT - padB);
      return { x, y, item };
    });

    const poly = pts.map((p) => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(" ");
    const dots = pts
      .map(
        (p) =>
          `<circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="4.5" fill="currentColor" />` +
          `<text x="${p.x.toFixed(1)}" y="${(p.y - 8).toFixed(1)}" text-anchor="middle" font-size="11" fill="currentColor">${p.item.weight}</text>`
      )
      .join("");

    chartEl.innerHTML = `
      <svg viewBox="0 0 ${w} ${h}" role="img" aria-label="نمودار وزن ثبت‌شده" style="color: var(--accent)">
        <line x1="${padL}" y1="${h - padB}" x2="${w - padR}" y2="${h - padB}" stroke="var(--line)" />
        ${pts.length > 1 ? `<polyline fill="none" stroke="currentColor" stroke-width="2.5" points="${poly}" />` : ""}
        ${dots}
      </svg>
    `;
  }

  document.getElementById("logForm")?.addEventListener("submit", (e) => {
    e.preventDefault();
    const date = document.getElementById("logDate").value;
    const weight = Number(document.getElementById("logWeight").value);
    const waistVal = document.getElementById("logWaist").value;
    const note = document.getElementById("logNote").value.trim();
    if (!date || !weight) return;
    state.logs.push({
      id: `${Date.now()}`,
      date,
      weight,
      waist: waistVal ? Number(waistVal) : null,
      note,
    });
    saveState();
    document.getElementById("logWeight").value = "";
    document.getElementById("logWaist").value = "";
    document.getElementById("logNote").value = "";
    renderTracker();
  });

  document.addEventListener("click", (e) => {
    const del = e.target.closest("[data-del-log]");
    if (del) {
      state.logs = state.logs.filter((x) => x.id !== del.dataset.delLog);
      saveState();
      renderTracker();
    }
  });

  document.getElementById("exportLocalBtn")?.addEventListener("click", () => {
    const blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `ptcoach-browser-backup-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(a.href);
  });

  document.getElementById("clearLocalBtn")?.addEventListener("click", () => {
    if (confirm("آیا مطمئن هستید همه رکوردهای ذخیره‌شده در حافظه مرورگر پاک شوند؟")) {
      state = defaultState();
      saveState();
      applyTheme();
      renderSession("A", "gridA");
      renderSession("B", "gridB");
      renderDailyChecklist();
      updateFastingUI();
      renderTracker();
    }
  });

  renderTracker();

  // Scroll-to-Top & Active Section Highlight
  const scrollBtn = document.getElementById("scrollTopBtn");
  const bottomTopBtn = document.getElementById("bottomTopBtn");
  const goTop = () => window.scrollTo({ top: 0, behavior: "smooth" });
  scrollBtn?.addEventListener("click", goTop);
  bottomTopBtn?.addEventListener("click", goTop);

  window.addEventListener(
    "scroll",
    () => {
      if (scrollBtn) scrollBtn.classList.toggle("is-visible", window.scrollY > 280);
    },
    { passive: true }
  );

  const chips = document.querySelectorAll(".chip[data-jump]");
  const sections = ["overview", "session-a", "session-b", "nutrition", "tracker"]
    .map((id) => document.getElementById(id))
    .filter(Boolean);

  if ("IntersectionObserver" in window) {
    const obs = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            chips.forEach((c) => c.classList.toggle("is-active", c.dataset.jump === entry.target.id));
          }
        });
      },
      { rootMargin: "-30% 0px -55% 0px" }
    );
    sections.forEach((sec) => obs.observe(sec));
  }
})();
