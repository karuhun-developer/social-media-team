const { createApp, reactive, ref, computed } = Vue;

createApp({
  setup() {
    const dates = ref([]);
    const selectedDate = ref("");
    const plan = ref(null);
    const loading = ref(false);
    const error = ref("");
    const activeTab = ref("All");
    const capAlt = reactive({});                // post.id -> show secondary caption?
    const show = reactive({ script: {}, prompt: {} });
    const profile = ref(null);                  // config/profile.json (colors + image tool)

    async function loadProfile() {
      try {
        const res = await fetch("../config/profile.json", { cache: "no-store" });
        if (res.ok) profile.value = await res.json();
      } catch (_) { /* optional — viewer still works without it */ }
    }

    // platform id -> brand color from profile.json (neutral fallback)
    function platformColor(id) {
      const p = (profile.value?.platforms || []).find(x => x.id === id);
      return p?.color || "var(--border)";
    }

    const imageTool = computed(() => profile.value?.image_tool || null);

    // Tabs are derived from the plan's posts, so any platform set works.
    const platformTabs = computed(() => {
      const set = new Set((plan.value?.posts || []).map(p => p.platform).filter(Boolean));
      return ["All", ...set];
    });

    async function loadIndex() {
      try {
        const res = await fetch("../output/index.json", { cache: "no-store" });
        if (!res.ok) throw new Error("index.json not found");
        const data = await res.json();
        dates.value = data.dates || [];
        if (dates.value.length && !selectedDate.value) {
          selectedDate.value = dates.value[0].date;
          await loadPlan();
        }
      } catch (e) {
        error.value = "Could not read output/index.json — run /daily-plan first. (" + e.message + ")";
      }
    }

    async function loadPlan() {
      if (!selectedDate.value) return;
      loading.value = true; error.value = ""; plan.value = null;
      try {
        const res = await fetch(`../output/${selectedDate.value}/plan.json`, { cache: "no-store" });
        if (!res.ok) throw new Error("plan.json not found for " + selectedDate.value);
        plan.value = await res.json();
        activeTab.value = "All";
      } catch (e) {
        error.value = e.message;
      } finally {
        loading.value = false;
      }
    }

    function reload() { loadIndex(); }

    const filteredPosts = computed(() => {
      if (!plan.value) return [];
      const posts = plan.value.posts || [];
      return activeTab.value === "All" ? posts : posts.filter(p => p.platform === activeTab.value);
    });

    function countFor(tab) {
      if (!plan.value) return 0;
      const posts = plan.value.posts || [];
      return tab === "All" ? posts.length : posts.filter(p => p.platform === tab).length;
    }

    function currentCaption(post) {
      return capAlt[post.id] ? (post.caption_secondary || post.caption_primary) : (post.caption_primary || "");
    }

    function scriptText(post) {
      const vs = post.video_script;
      if (!vs || !vs.scenes) return "";
      const lines = [];
      lines.push(`VIDEO SCRIPT — ${post.id} (${vs.total_duration || ""})`);
      if (vs.hook_line) lines.push(`HOOK: ${vs.hook_line}`);
      lines.push("");
      vs.scenes.forEach((sc) => {
        lines.push(`[${sc.scene || ""}${sc.duration ? " · " + sc.duration : ""}]`);
        if (sc.shot) lines.push(`  SHOT: ${sc.shot}`);
        if (sc.on_screen_text) lines.push(`  TEXT: ${sc.on_screen_text}`);
        if (sc.voiceover_primary) lines.push(`  VO: ${sc.voiceover_primary}`);
        if (sc.voiceover_secondary) lines.push(`  VO(alt): ${sc.voiceover_secondary}`);
        if (sc.broll) lines.push(`  B-ROLL: ${sc.broll}`);
        if (sc.sfx) lines.push(`  SFX: ${sc.sfx}`);
        lines.push("");
      });
      if (vs.cta_line) lines.push(`CTA: ${vs.cta_line}`);
      if (vs.music) lines.push(`MUSIC: ${vs.music}`);
      return lines.join("\n");
    }

    async function copy(text) {
      try {
        await navigator.clipboard.writeText(text || "");
      } catch (_) {
        const ta = document.createElement("textarea");
        ta.value = text || ""; document.body.appendChild(ta); ta.select();
        document.execCommand("copy"); document.body.removeChild(ta);
      }
    }

    loadProfile();
    loadIndex();

    return { dates, selectedDate, plan, loading, error, activeTab, capAlt, show,
             platformTabs, platformColor, imageTool, filteredPosts, countFor,
             currentCaption, scriptText, copy, loadPlan, reload };
  }
}).mount("#app");
