(() => {
  "use strict";

  const STORAGE_KEY = "ptcoach_mobile_state_v2";

  const EXERCISES = {
    A: [
      {
        id: "leg-press",
        fa: "پرس پا دستگاه (یا اسکوات گابلت دمبل)",
        en: "Leg Press Machine",
        sets: 3,
        reps: "8-12",
        restSec: 120,
        rpe: "7-8",
        guideUrl: "https://weighttraining.guide/exercises/incline-leg-press/",
        videoUrl: "https://www.youtube.com/results?search_query=leg+press+machine+proper+form",
        cues: "پاها عرض شانه روی صفحه؛ زانو حدود ۹۰ درجه خم شود بدون جدا شدن کمر از پشتی. جایگزین: اسکوات گابلت دمبل.",
      },
      {
        id: "chest-press",
        fa: "پرس سینه دستگاه (یا دمبل)",
        en: "Chest Press Machine",
        sets: 3,
        reps: "8-12",
        restSec: 120,
        rpe: "7-8",
        guideUrl: "https://weighttraining.guide/exercises/machine-chest-press/",
        videoUrl: "https://www.youtube.com/results?search_query=machine+chest+press+proper+form",
        cues: "کتف‌ها به پشتی بچسبند، آرنج با زاویه حدود ۴۵ درجه؛ ایمن برای تمرین تک‌نفره. جایگزین: پرس سینه دمبل.",
      },
      {
        id: "lat-pulldown",
        fa: "لت پول‌داون (زیربغل سیم‌کش)",
        en: "Lat Pulldown",
        sets: 3,
        reps: "10-12",
        restSec: 120,
        rpe: "7-8",
        guideUrl: "https://weighttraining.guide/exercises/wide-grip-lat-pull-down/",
        videoUrl: "https://www.youtube.com/results?search_query=lat+pulldown+proper+form",
        cues: "سینه بالا؛ میله را تا بالای سینه بکشید و هرگز پشت گردن نکشید. جایگزین: بارفیکس کمکی.",
      },
      {
        id: "shoulder-press",
        fa: "سرشانه دمبل یا دستگاه نشسته",
        en: "Seated Dumbbell Shoulder Press",
        sets: 2,
        reps: "10-12",
        restSec: 90,
        rpe: "7-8",
        guideUrl: "https://weighttraining.guide/exercises/seated-dumbbell-overhead-press/",
        videoUrl: "https://www.youtube.com/results?search_query=seated+dumbbell+shoulder+press+form",
        cues: "شکم منقبض، بدون قوس زیاد کمر؛ دمبل‌ها تا سطح گوش پایین بیایند. جایگزین: سرشانه دستگاه.",
      },
      {
        id: "triceps-pushdown",
        fa: "پشت‌بازو سیم‌کش",
        en: "Cable Triceps Pushdown",
        sets: 2,
        reps: "10-15",
        restSec: 75,
        rpe: "8",
        guideUrl: "https://weighttraining.guide/exercises/triceps-rope-push-down/",
        videoUrl: "https://www.youtube.com/results?search_query=cable+triceps+pushdown+form",
        cues: "آرنج‌ها کنار پهلو ثابت بمانند و فقط ساعد حرکت کند.",
      },
      {
        id: "plank",
        fa: "پلانک",
        en: "Front Plank",
        sets: 3,
        reps: "30-45s",
        restSec: 60,
        rpe: "7",
        guideUrl: "https://weighttraining.guide/exercises/front-plank/",
        videoUrl: "https://www.youtube.com/results?search_query=front+plank+proper+form",
        cues: "آرنج زیر شانه، شکم و باسن منقبض و کمر در راستای صاف.",
      },
    ],
    B: [
      {
        id: "leg-curl",
        fa: "پشت‌پا دستگاه (نشسته یا خوابیده)",
        en: "Lying / Seated Leg Curl",
        sets: 3,
        reps: "10-12",
        restSec: 90,
        rpe: "7-8",
        guideUrl: "https://weighttraining.guide/exercises/lying-leg-curl/",
        videoUrl: "https://www.youtube.com/results?search_query=leg+curl+machine+proper+form",
        cues: "محور دستگاه هم‌سطح زانو تنظیم شود؛ بالا بردن و پایین آوردن کنترل‌شده.",
      },
      {
        id: "hip-thrust",
        fa: "هیپ‌تراست دستگاه/دمبل (یا فیله ۴۵ درجه)",
        en: "Hip Thrust",
        sets: 3,
        reps: "10-12",
        restSec: 120,
        rpe: "7-8",
        guideUrl: "https://weighttraining.guide/exercises/hip-thrust/",
        videoUrl: "https://www.youtube.com/results?search_query=hip+thrust+proper+form",
        cues: "جایگزین ایمن ددلیفت؛ فشار از پاشنه و انقباض باسن در بالا بدون قوس کمر.",
      },
      {
        id: "incline-press",
        fa: "پرس بالاسینه دمبل یا دستگاه",
        en: "Incline Dumbbell Press",
        sets: 3,
        reps: "8-12",
        restSec: 120,
        rpe: "7-8",
        guideUrl: "https://weighttraining.guide/exercises/incline-dumbbell-bench-press/",
        videoUrl: "https://www.youtube.com/results?search_query=incline+dumbbell+press+form",
        cues: "شیب میز حدود ۳۰ درجه؛ کنترل کامل دمبل تا کنار بالای سینه.",
      },
      {
        id: "seated-row",
        fa: "قایقی نشسته سیم‌کش",
        en: "Seated Cable Row",
        sets: 3,
        reps: "10-12",
        restSec: 120,
        rpe: "7-8",
        guideUrl: "https://weighttraining.guide/exercises/seated-cable-row/",
        videoUrl: "https://www.youtube.com/results?search_query=seated+cable+row+proper+form",
        cues: "کمر صاف، کشش دستگیره به سمت ناف و نزدیک کردن کتف‌ها در انتها.",
      },
      {
        id: "lateral-raise",
        fa: "نشر جانب دمبل یا سیم‌کش",
        en: "Dumbbell Lateral Raise",
        sets: 3,
        reps: "12-15",
        restSec: 75,
        rpe: "8",
        guideUrl: "https://weighttraining.guide/exercises/dumbbell-lateral-raise/",
        videoUrl: "https://www.youtube.com/results?search_query=dumbbell+lateral+raise+form",
        cues: "وزنه سبک تا متوسط؛ بالا بردن تا هم‌سطح شانه بدون تاب دادن تنه.",
      },
      {
        id: "bicep-curl",
        fa: "جلوبازو دمبل یا سیم‌کش",
        en: "Dumbbell Biceps Curl",
        sets: 2,
        reps: "10-15",
        restSec: 75,
        rpe: "8",
        guideUrl: "https://weighttraining.guide/exercises/dumbbell-curl/",
        videoUrl: "https://www.youtube.com/results?search_query=dumbbell+bicep+curl+form",
        cues: "آرنج کنار بدن ثابت بماند؛ بالا و پایین آوردن کنترل‌شده.",
      },
    ],
  };

  const DAILY_TASKS = [
    { id: "lunch_salad", text: "سالاد/سبزی قبل ناهار + برنج ۵–۶ قاشق + گرفتن روغن اضافه" },
    { id: "protein_addon", text: "کمک‌پروتئین در ناهارهای بدون گوشت (تخم‌مرغ آب‌پز / ماست)" },
    { id: "snack_cap", text: "کنترل عصرانه (۱ میوه؛ حداکثر ۶–۸ مغز یا ۱–۲ خرما)" },
    { id: "dinner_protein", text: "شام ساده پُرپروتئین پیش از بستن پنجره ۱۶:۸" },
    { id: "tea_spacing", text: "فاصله ۱–۲ ساعته چای/لبنیات زیاد از وعده و مکمل" },
  ];

  function defaultState() {
    return {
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
      /* ignore quota errors */
    }
  }

  // Segmented Tabs (Fasting vs Rest)
  function switchTab(name) {
    document.querySelectorAll(".seg-btn").forEach((b) => {
      const active = b.dataset.tab === name;
      b.classList.toggle("is-active", active);
      b.setAttribute("aria-selected", String(active));
    });
    document.getElementById("tab-fast")?.classList.toggle("is-hidden", name !== "fast");
    document.getElementById("tab-rest")?.classList.toggle("is-hidden", name !== "rest");
  }
  document.querySelectorAll(".seg-btn").forEach((b) => {
    b.addEventListener("click", () => switchTab(b.dataset.tab));
  });

  // Render Exercises (Zero Inline Images)
  function renderSession(key, containerId) {
    const container = document.getElementById(containerId);
    if (!container) return;
    container.innerHTML = "";
    EXERCISES[key].forEach((ex) => {
      const savedLoad = state.loads[ex.id] || {};
      const savedWeight = savedLoad.weight ?? "";
      const savedReps = savedLoad.reps ?? "";
      const doneArr = state.setsDone[ex.id] || Array(ex.sets).fill(false);
      const allDone = doneArr.length === ex.sets && doneArr.every(Boolean);

      const card = document.createElement("article");
      card.className = `ex-card${allDone ? " is-done" : ""}`;

      const setsHtml = Array.from({ length: ex.sets }, (_, idx) => {
        const checked = doneArr[idx] ? "checked" : "";
        return `<label class="set-pill${checked ? " is-checked" : ""}"><input type="checkbox" data-ex="${ex.id}" data-session="${key}" data-set="${idx}" ${checked} />ست ${idx + 1}</label>`;
      }).join("");

      card.innerHTML = `
        <div class="ex-top">
          <div>
            <h3 class="ex-name">${ex.fa}</h3>
            <span class="ex-en">${ex.en}</span>
          </div>
          <span class="ex-spec-pill">${ex.sets}×${ex.reps} · RPE ${ex.rpe}</span>
        </div>

        <div class="ex-controls">
          <div class="set-pills">${setsHtml}</div>
          <button type="button" class="rest-trigger" data-start-rest="${ex.restSec}" data-rest-label="${ex.fa}">⏱ ${ex.restSec}s</button>
        </div>

        <div class="ex-inputs">
          <label class="mini-field"><span>وزنه (kg)</span><input type="number" step="0.5" min="0" placeholder="0" value="${savedWeight}" data-load-weight="${ex.id}" /></label>
          <label class="mini-field"><span>تکرار</span><input type="text" maxlength="18" placeholder="10-10-10" value="${savedReps}" data-load-reps="${ex.id}" /></label>
        </div>

        <div class="ex-foot">
          <button type="button" class="cue-toggle" data-cue-toggle="${ex.id}">نکته اجرا ▾</button>
          <div class="ref-links">
            <a href="${ex.guideUrl}" target="_blank" rel="noopener noreferrer" class="ref-link">آموزش حرکت ↗</a>
            <a href="${ex.videoUrl}" target="_blank" rel="noopener noreferrer" class="ref-link ref-link--muted">ویدیو ↗</a>
          </div>
        </div>
        <p class="cue-box is-hidden" id="cue-${ex.id}">${ex.cues}</p>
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
    badge.textContent = `${doneCount}/${list.length}`;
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
      t.closest(".set-pill")?.classList.toggle("is-checked", t.checked);
      t.closest(".ex-card")?.classList.toggle("is-done", arr.length === totalSets && arr.every(Boolean));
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

  document.addEventListener("click", (e) => {
    const cueBtn = e.target.closest("[data-cue-toggle]");
    if (cueBtn) {
      const box = document.getElementById(`cue-${cueBtn.dataset.cueToggle}`);
      box?.classList.toggle("is-hidden");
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
    switchTab("rest");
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
      startRestTimer(Number(preset.dataset.rest), "استراحت دستی");
    }
  });

  document.getElementById("restStopBtn")?.addEventListener("click", () => {
    clearInterval(restInterval);
    if (restDisplay) restDisplay.textContent = "02:00";
    if (restTargetBadge) restTargetBadge.textContent = "آماده استراحت";
  });

  // Radial 16:8 Fasting Ring
  const CIRCUMFERENCE = 2 * Math.PI * 52;
  const fastRingEl = document.getElementById("fastRing");
  const fastElapsedEl = document.getElementById("fastElapsed");
  const fastPercentEl = document.getElementById("fastPercent");
  const fastStatusEl = document.getElementById("fastStatusText");
  const fastToggleBtn = document.getElementById("fastToggleBtn");
  const navFastBadge = document.getElementById("navFastBadge");

  function updateFastingUI() {
    if (!state.fastStartIso) {
      if (fastElapsedEl) fastElapsedEl.textContent = "00:00:00";
      if (fastPercentEl) fastPercentEl.textContent = "0% از ۱۶ ساعت";
      if (fastRingEl) fastRingEl.style.strokeDashoffset = String(CIRCUMFERENCE);
      if (fastStatusEl) fastStatusEl.textContent = "پنجره پیشنهادی: ۱۲:۳۰ تا ۲۰:۳۰";
      if (fastToggleBtn) fastToggleBtn.textContent = "شروع فست";
      if (navFastBadge) {
        navFastBadge.textContent = "فست آماده";
        navFastBadge.className = "status-pill";
      }
      return;
    }
    const startMs = new Date(state.fastStartIso).getTime();
    const diffSec = Math.max(0, Math.floor((Date.now() - startMs) / 1000));
    const hrs = Math.floor(diffSec / 3600);
    const mins = Math.floor((diffSec % 3600) / 60);
    const secs = diffSec % 60;
    const txt = `${String(hrs).padStart(2, "0")}:${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
    const ratio = Math.min(1, diffSec / (16 * 3600));
    const pct = Math.round(ratio * 100);

    if (fastElapsedEl) fastElapsedEl.textContent = txt;
    if (fastPercentEl) fastPercentEl.textContent = `${pct}% از ۱۶ ساعت`;
    if (fastRingEl) fastRingEl.style.strokeDashoffset = String(CIRCUMFERENCE * (1 - ratio));
    if (fastToggleBtn) fastToggleBtn.textContent = "پایان فست";
    if (fastStatusEl) {
      fastStatusEl.textContent = hrs >= 16 ? "۱۶ ساعت کامل شد — آماده باز کردن پنجره غذایی" : "در حال ناشتا";
    }
    if (navFastBadge) {
      navFastBadge.textContent = `${String(hrs).padStart(2, "0")}:${String(mins).padStart(2, "0")} ناشتا`;
      navFastBadge.className = "status-pill is-live";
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

  // Daily Checklist & Water
  function renderDailyChecklist() {
    const wrap = document.getElementById("dailyChecklist");
    if (!wrap) return;
    wrap.innerHTML = "";
    DAILY_TASKS.forEach((task) => {
      const label = document.createElement("label");
      label.className = "check-row";
      const checked = state.dailyChecks[task.id] ? "checked" : "";
      label.innerHTML = `<input type="checkbox" data-daily="${task.id}" ${checked} /><span>${task.text}</span>`;
      wrap.appendChild(label);
    });
    const wc = document.getElementById("waterCount");
    const wf = document.getElementById("waterFill");
    if (wc) wc.textContent = String(state.water);
    if (wf) wf.style.width = `${Math.min(100, (state.water / 10) * 100)}%`;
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

  // Local Tracker & Orange Glow SVG Chart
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
        const waistPart = item.waist ? ` · کمر ${item.waist}cm` : "";
        const notePart = item.note ? ` — ${item.note}` : "";
        li.innerHTML = `<span><strong class="mono">${item.date}</strong> · <span class="mono orange-text">${item.weight}kg</span>${waistPart}${notePart}</span><button type="button" class="text-btn" data-del-log="${item.id}">حذف</button>`;
        listEl.appendChild(li);
      });
    }

    if (!chartEl) return;
    if (logs.length === 0) {
      chartEl.innerHTML = `<p class="muted small">هنوز وزنی ثبت نشده است.</p>`;
      return;
    }

    const w = 560, h = 170, padL = 36, padR = 20, padT = 22, padB = 26;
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
    const area = `${pts[0].x.toFixed(1)},${h - padB} ${poly} ${pts[pts.length - 1].x.toFixed(1)},${h - padB}`;
    const dots = pts
      .map(
        (p) =>
          `<circle cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" r="4.5" fill="#f97316" />` +
          `<text x="${p.x.toFixed(1)}" y="${(p.y - 9).toFixed(1)}" text-anchor="middle" font-size="11" fill="#f4f4f5">${p.item.weight}</text>`
      )
      .join("");

    chartEl.innerHTML = `
      <svg viewBox="0 0 ${w} ${h}" role="img" aria-label="نمودار روند وزن">
        <defs>
          <linearGradient id="emberArea" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#f97316" stop-opacity="0.32" />
            <stop offset="100%" stop-color="#f97316" stop-opacity="0.0" />
          </linearGradient>
        </defs>
        <line x1="${padL}" y1="${h - padB}" x2="${w - padR}" y2="${h - padB}" stroke="rgba(255,255,255,0.08)" />
        ${pts.length > 1 ? `<polygon points="${area}" fill="url(#emberArea)" /><polyline fill="none" stroke="#f97316" stroke-width="2.5" points="${poly}" />` : ""}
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
    if (confirm("همه داده‌های ذخیره‌شده در حافظه مرورگر پاک شوند؟")) {
      state = defaultState();
      saveState();
      renderSession("A", "gridA");
      renderSession("B", "gridB");
      renderDailyChecklist();
      updateFastingUI();
      renderTracker();
    }
  });

  renderTracker();

  // Scroll-to-Top & Shortcut Highlight
  const scrollBtn = document.getElementById("scrollTopBtn");
  const bottomTopBtn = document.getElementById("bottomTopBtn");
  const goTop = () => window.scrollTo({ top: 0, behavior: "smooth" });
  scrollBtn?.addEventListener("click", goTop);
  bottomTopBtn?.addEventListener("click", goTop);

  window.addEventListener(
    "scroll",
    () => {
      if (scrollBtn) scrollBtn.classList.toggle("is-visible", window.scrollY > 260);
    },
    { passive: true }
  );

  const shortcuts = document.querySelectorAll(".shortcut[data-jump]");
  const sections = ["overview", "session-a", "session-b", "nutrition", "tracker"]
    .map((id) => document.getElementById(id))
    .filter(Boolean);

  if ("IntersectionObserver" in window) {
    const obs = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            shortcuts.forEach((s) => s.classList.toggle("is-active", s.dataset.jump === entry.target.id));
          }
        });
      },
      { rootMargin: "-25% 0px -60% 0px" }
    );
    sections.forEach((sec) => obs.observe(sec));
  }
})();
