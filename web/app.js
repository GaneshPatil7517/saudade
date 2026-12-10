const BUILTIN_PRESETS = {
  village: {
    schema_version: "0.1.0",
    title: "Grandparents' Village",
    creator_name: "Workshop Participant",
    happy_place_kind: "personal_unmapped",
    subtitle:
      "Warm summer afternoons in my grandparents' quiet village, sharing sweet mangoes under the courtyard tree while evening lanterns glow along the dirt lane.",
    world_width: 960,
    world_height: 600,
    interior_width: 760,
    interior_height: 460,
    ground_tint: "#e9eedf",
    path_color: "#d8c7a8",
    accent_color: "#2f6f4e",
    player_spawn: { x: 100, y: 305 },
    walkable_paths: [
      { x: 60, y: 270, w: 840, h: 70 },
      { x: 180, y: 140, w: 60, h: 140 },
      { x: 450, y: 140, w: 60, h: 140 },
      { x: 720, y: 140, w: 60, h: 140 },
    ],
    sensory_cues: [
      "breeze through mango leaves",
      "cardamom tea from the kitchen",
      "distant temple bells at dusk",
    ],
    landmarks: [
      {
        id: "lm-1-courtyard-veranda",
        name: "Courtyard Veranda",
        x: 120,
        y: 70,
        w: 180,
        h: 120,
        door_side: "south",
        door_x: 210,
        door_y: 190,
        spawn_outside: { x: 210, y: 218 },
        wall_color: "#d89a5b",
        roof_color: "#8c4f2b",
        accent_color: "#2f6f4e",
        interior_theme: {
          floor_primary: "#e8dcc8",
          floor_secondary: "#d4c2a3",
          wall: "#d89a5b",
          trim: "#8c4f2b",
          accent: "#2f6f4e",
        },
        memory: {
          id: "mem-1",
          title: "Courtyard Veranda",
          caption: "Pencil sketch of the tiled roof and wooden swing in the warm afternoon breeze.",
          greeting: "Welcome to the Courtyard Veranda.",
        },
      },
      {
        id: "lm-2-mango-tree",
        name: "Grandfather's Mango Tree",
        x: 390,
        y: 70,
        w: 180,
        h: 120,
        door_side: "south",
        door_x: 480,
        door_y: 190,
        spawn_outside: { x: 480, y: 218 },
        wall_color: "#5f8d4e",
        roof_color: "#285430",
        accent_color: "#2f6f4e",
        interior_theme: {
          floor_primary: "#e5f0d8",
          floor_secondary: "#cfe3ba",
          wall: "#5f8d4e",
          trim: "#285430",
          accent: "#2f6f4e",
        },
        memory: {
          id: "mem-2",
          title: "Grandfather's Mango Tree",
          caption: "Sharing sweet mangoes in the cool shade while cicadas hum.",
          greeting: "Rest beneath the mango tree.",
        },
      },
      {
        id: "lm-3-clay-kitchen",
        name: "Clay-Stove Kitchen",
        x: 660,
        y: 70,
        w: 180,
        h: 120,
        door_side: "south",
        door_x: 750,
        door_y: 190,
        spawn_outside: { x: 750, y: 218 },
        wall_color: "#d89a5b",
        roof_color: "#8c4f2b",
        accent_color: "#2f6f4e",
        interior_theme: {
          floor_primary: "#efe1cf",
          floor_secondary: "#dec6aa",
          wall: "#c97b4b",
          trim: "#8c4f2b",
          accent: "#2f6f4e",
        },
        memory: {
          id: "mem-3",
          title: "Clay-Stove Kitchen",
          caption: "Warm cardamom tea simmering beside glowing evening lanterns.",
          greeting: "Welcome into the warm kitchen.",
        },
      },
    ],
  },
  mermaid: {
    schema_version: "0.1.0",
    title: "Coral Tide Kingdom",
    creator_name: "Workshop Participant",
    happy_place_kind: "imaginary",
    subtitle:
      "An underwater mermaid kingdom illuminated by bioluminescent pearls, where gentle sea turtles guide travelers between singing shell gardens.",
    world_width: 960,
    world_height: 600,
    interior_width: 760,
    interior_height: 460,
    ground_tint: "#dff1f5",
    path_color: "#bde3ec",
    accent_color: "#0e7490",
    player_spawn: { x: 100, y: 305 },
    walkable_paths: [
      { x: 60, y: 270, w: 840, h: 70 },
      { x: 180, y: 140, w: 60, h: 140 },
      { x: 450, y: 140, w: 60, h: 140 },
      { x: 720, y: 140, w: 60, h: 140 },
    ],
    sensory_cues: [
      "shimmering turquoise currents",
      "chimes of glass shells",
      "warm sunlit ripples above",
    ],
    landmarks: [
      {
        id: "lm-1-pearl-gate",
        name: "Pearl Gate Pavilion",
        x: 120,
        y: 70,
        w: 180,
        h: 120,
        door_side: "south",
        door_x: 210,
        door_y: 190,
        spawn_outside: { x: 210, y: 218 },
        wall_color: "#5b8fb9",
        roof_color: "#3b5998",
        accent_color: "#0e7490",
        interior_theme: {
          floor_primary: "#e0f2fe",
          floor_secondary: "#bae6fd",
          wall: "#5b8fb9",
          trim: "#3b5998",
          accent: "#0e7490",
        },
        memory: {
          id: "mem-1",
          title: "Pearl Gate Pavilion",
          caption: "Glowing mother-of-pearl arches welcoming visitors into the tide.",
          greeting: "Welcome to the Pearl Gate Pavilion.",
        },
      },
      {
        id: "lm-2-shell-garden",
        name: "Singing Shell Garden",
        x: 390,
        y: 70,
        w: 180,
        h: 120,
        door_side: "south",
        door_x: 480,
        door_y: 190,
        spawn_outside: { x: 480, y: 218 },
        wall_color: "#4ea8de",
        roof_color: "#2b6cb0",
        accent_color: "#0e7490",
        interior_theme: {
          floor_primary: "#e0f7fa",
          floor_secondary: "#b2ebf2",
          wall: "#4ea8de",
          trim: "#2b6cb0",
          accent: "#0e7490",
        },
        memory: {
          id: "mem-2",
          title: "Singing Shell Garden",
          caption: "Spiral shells hum gentle harmonies as turquoise currents drift past.",
          greeting: "Listen to the Singing Shell Garden.",
        },
      },
      {
        id: "lm-3-turtle-observatory",
        name: "Sea-Turtle Observatory",
        x: 660,
        y: 70,
        w: 180,
        h: 120,
        door_side: "south",
        door_x: 750,
        door_y: 190,
        spawn_outside: { x: 750, y: 218 },
        wall_color: "#5b8fb9",
        roof_color: "#3b5998",
        accent_color: "#0e7490",
        interior_theme: {
          floor_primary: "#e0f2fe",
          floor_secondary: "#bae6fd",
          wall: "#5b8fb9",
          trim: "#3b5998",
          accent: "#0e7490",
        },
        memory: {
          id: "mem-3",
          title: "Sea-Turtle Observatory",
          caption: "Sunbeams shimmer through the dome as sea turtles glide overhead.",
          greeting: "Welcome to the Sea-Turtle Observatory.",
        },
      },
    ],
  },
  lisboa: {
    schema_version: "0.1.0",
    title: "Chiado Morning Walk",
    creator_name: "Workshop Participant",
    happy_place_kind: "real_place",
    subtitle:
      "Strolling past cobalt azulejo facades in Lisboa while Tram 28 rings its brass bell and fresh pastel de nata aroma drifts from the corner bakery.",
    world_width: 960,
    world_height: 600,
    interior_width: 760,
    interior_height: 460,
    ground_tint: "#ece6db",
    path_color: "#d6cfc2",
    accent_color: "#1b4d89",
    player_spawn: { x: 100, y: 305 },
    walkable_paths: [
      { x: 60, y: 270, w: 840, h: 70 },
      { x: 180, y: 140, w: 60, h: 140 },
      { x: 450, y: 140, w: 60, h: 140 },
      { x: 720, y: 140, w: 60, h: 140 },
    ],
    sensory_cues: [
      "warm pastel de nata",
      "soft fado guitar",
      "morning Tagus breeze",
    ],
    landmarks: [
      {
        id: "lm-1-pastelaria",
        name: "Corner Pastelaria",
        x: 120,
        y: 70,
        w: 180,
        h: 120,
        door_side: "south",
        door_x: 210,
        door_y: 190,
        spawn_outside: { x: 210, y: 218 },
        wall_color: "#c96a4b",
        roof_color: "#8f3d28",
        accent_color: "#1b4d89",
        interior_theme: {
          floor_primary: "#dfd3c3",
          floor_secondary: "#cbbba6",
          wall: "#c96a4b",
          trim: "#8f3d28",
          accent: "#1b4d89",
        },
        memory: {
          id: "mem-1",
          title: "Corner Pastelaria",
          caption: "Crisp cinnamon-dusted pastel de nata fresh from the morning oven.",
          greeting: "Bom dia! Welcome to the Corner Pastelaria.",
        },
      },
      {
        id: "lm-2-bookshop",
        name: "Azulejo Bookshop",
        x: 390,
        y: 70,
        w: 180,
        h: 120,
        door_side: "south",
        door_x: 480,
        door_y: 190,
        spawn_outside: { x: 480, y: 218 },
        wall_color: "#3b6e9c",
        roof_color: "#1b4d89",
        accent_color: "#1b4d89",
        interior_theme: {
          floor_primary: "#ece6db",
          floor_secondary: "#d6cfc2",
          wall: "#3b6e9c",
          trim: "#1b4d89",
          accent: "#1b4d89",
        },
        memory: {
          id: "mem-2",
          title: "Azulejo Bookshop",
          caption: "Tall wooden shelves and blue-and-white tiles glowing in morning sun.",
          greeting: "Browse the Azulejo Bookshop.",
        },
      },
      {
        id: "lm-3-miradouro",
        name: "Miradouro Bench",
        x: 660,
        y: 70,
        w: 180,
        h: 120,
        door_side: "south",
        door_x: 750,
        door_y: 190,
        spawn_outside: { x: 750, y: 218 },
        wall_color: "#c96a4b",
        roof_color: "#8f3d28",
        accent_color: "#1b4d89",
        interior_theme: {
          floor_primary: "#dfd3c3",
          floor_secondary: "#cbbba6",
          wall: "#c96a4b",
          trim: "#8f3d28",
          accent: "#1b4d89",
        },
        memory: {
          id: "mem-3",
          title: "Miradouro Bench",
          caption: "Terracotta rooftops overlooking the Tagus river as Tram 28 chimes below.",
          greeting: "Take in the view from the Miradouro.",
        },
      },
    ],
  },
};

const MODE_LABELS = {
  personal_unmapped: "Personal Memory (Unmapped)",
  imaginary: "Imaginary / Hybrid World",
  real_place: "Real Place",
};

const canvas = document.getElementById("world-canvas");
const ctx = canvas.getContext("2d");
const presetSelect = document.getElementById("preset-select");
const fileInput = document.getElementById("json-file-input");
const resetBtn = document.getElementById("reset-btn");
const interactBtn = document.getElementById("interact-btn");

let spec = null;
let player = { x: 100, y: 305, r: 12, speed: 205, facingX: 0, facingY: 1 };
let activeInterior = null;
let visitedMemories = new Set();
const keys = new Set();

function loadWorldSpec(newSpec) {
  spec = newSpec;
  activeInterior = null;
  visitedMemories = new Set();
  player.x = spec.player_spawn.x;
  player.y = spec.player_spawn.y;

  document.getElementById("world-title").textContent = spec.title;
  document.getElementById("world-subtitle").textContent = spec.subtitle;
  document.getElementById("meta-kind").textContent =
    MODE_LABELS[spec.happy_place_kind] || spec.happy_place_kind;
  document.getElementById("meta-creator").textContent = spec.creator_name;

  renderLandmarkChecklist();
  updateMemoryCount();

  const cueList = document.getElementById("sensory-list");
  cueList.innerHTML = "";
  (spec.sensory_cues || []).forEach((cue) => {
    const li = document.createElement("li");
    li.textContent = cue;
    cueList.appendChild(li);
  });

  document.getElementById("memory-title").textContent = "Explore a landmark";
  document.getElementById("memory-caption").textContent =
    "Step up to any doorway and press E (or click below) to enter its memory room.";
}

function renderLandmarkChecklist() {
  const list = document.getElementById("landmark-list");
  list.innerHTML = "";
  if (!spec) return;

  for (const lm of spec.landmarks) {
    const visited = visitedMemories.has(lm.id);
    const li = document.createElement("li");
    li.className = "landmark-item";

    const nameSpan = document.createElement("span");
    nameSpan.textContent = lm.name;

    const statusSpan = document.createElement("span");
    statusSpan.className = `landmark-status${visited ? " visited" : ""}`;
    statusSpan.textContent = visited ? "Visited" : "Unvisited";

    li.appendChild(nameSpan);
    li.appendChild(statusSpan);
    list.appendChild(li);
  }
}

function updateMemoryCount() {
  const total = spec ? spec.landmarks.length : 0;
  document.getElementById("meta-memories").textContent = `${visitedMemories.size} / ${total}`;
  renderLandmarkChecklist();
}

function nearestDoorway() {
  if (!spec) return null;
  for (const lm of spec.landmarks) {
    const dx = player.x - lm.door_x;
    const dy = player.y - lm.door_y;
    if (Math.hypot(dx, dy) <= 44) {
      return lm;
    }
  }
  return null;
}

function toggleInterior() {
  if (!spec) return;
  if (activeInterior) {
    player.x = activeInterior.spawn_outside.x;
    player.y = activeInterior.spawn_outside.y;
    activeInterior = null;
    interactBtn.disabled = nearestDoorway() === null;
    return;
  }

  const nearby = nearestDoorway();
  if (!nearby) return;
  activeInterior = nearby;
  player.x = 480;
  player.y = 420;
  visitedMemories.add(nearby.id);
  updateMemoryCount();
  document.getElementById("memory-title").textContent = nearby.memory.title;
  document.getElementById("memory-caption").textContent = nearby.memory.caption;
  interactBtn.disabled = false;
}

function collidesWithLandmarks(nx, ny) {
  for (const lm of spec.landmarks) {
    if (
      nx + player.r > lm.x &&
      nx - player.r < lm.x + lm.w &&
      ny + player.r > lm.y &&
      ny - player.r < lm.y + lm.h
    ) {
      return true;
    }
  }
  return false;
}

function update(dt) {
  if (!spec) return;
  let vx = 0;
  let vy = 0;
  if (keys.has("ArrowLeft") || keys.has("KeyA")) vx -= 1;
  if (keys.has("ArrowRight") || keys.has("KeyD")) vx += 1;
  if (keys.has("ArrowUp") || keys.has("KeyW")) vy -= 1;
  if (keys.has("ArrowDown") || keys.has("KeyS")) vy += 1;

  if (vx !== 0 || vy !== 0) {
    const len = Math.hypot(vx, vy);
    player.facingX = vx / len;
    player.facingY = vy / len;
    const stepX = player.facingX * player.speed * dt;
    const stepY = player.facingY * player.speed * dt;

    if (activeInterior) {
      player.x = Math.max(150, Math.min(810, player.x + stepX));
      player.y = Math.max(130, Math.min(475, player.y + stepY));
    } else {
      const nextX = Math.max(16, Math.min(spec.world_width - 16, player.x + stepX));
      const nextY = Math.max(16, Math.min(spec.world_height - 16, player.y + stepY));
      if (!collidesWithLandmarks(nextX, player.y)) player.x = nextX;
      if (!collidesWithLandmarks(player.x, nextY)) player.y = nextY;
    }
  }

  const near = nearestDoorway();
  interactBtn.disabled = !activeInterior && !near;
  interactBtn.textContent = activeInterior ? "Exit to World (E)" : "Enter Landmark (E)";

  const banner = document.getElementById("prompt-banner");
  if (activeInterior) {
    banner.innerHTML = `Inside <strong>${activeInterior.name}</strong> — press <kbd>E</kbd> or <kbd>Esc</kbd> to step outside.`;
  } else if (near) {
    banner.innerHTML = `At <strong>${near.name}</strong> doorway — press <kbd>E</kbd> to enter and view this memory.`;
  } else {
    banner.innerHTML =
      'Move with <kbd>W</kbd><kbd>A</kbd><kbd>S</kbd><kbd>D</kbd> or <kbd>Arrows</kbd>. Walk up to a doorway and press <kbd>E</kbd> to enter.';
  }
}

function drawPlayer(px, py) {
  // Drop shadow
  ctx.fillStyle = "rgba(0, 0, 0, 0.22)";
  ctx.beginPath();
  ctx.ellipse(px, py + 10, 11, 5, 0, 0, Math.PI * 2);
  ctx.fill();

  // Body
  ctx.fillStyle = spec.accent_color;
  ctx.beginPath();
  ctx.arc(px, py, player.r, 0, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = "#ffffff";
  ctx.lineWidth = 2.5;
  ctx.stroke();

  // Facing indicator dot
  ctx.fillStyle = "#fef3c7";
  ctx.beginPath();
  ctx.arc(px + player.facingX * 5, py + player.facingY * 5, 3, 0, Math.PI * 2);
  ctx.fill();
}

function drawWrappedText(text, x, y, maxWidth, lineHeight) {
  const words = text.split(" ");
  let line = "";
  let currentY = y;
  for (let i = 0; i < words.length; i += 1) {
    const testLine = line ? `${line} ${words[i]}` : words[i];
    if (ctx.measureText(testLine).width > maxWidth && line) {
      ctx.fillText(line, x, currentY);
      line = words[i];
      currentY += lineHeight;
    } else {
      line = testLine;
    }
  }
  if (line) ctx.fillText(line, x, currentY);
}

function drawOverworld() {
  ctx.fillStyle = spec.ground_tint;
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  // Subtle ground grid dots for spatial depth
  ctx.fillStyle = "rgba(0, 0, 0, 0.05)";
  for (let gx = 40; gx < canvas.width; gx += 40) {
    for (let gy = 40; gy < canvas.height; gy += 40) {
      ctx.fillRect(gx, gy, 2, 2);
    }
  }

  // Walkable paths with soft borders
  for (const p of spec.walkable_paths) {
    ctx.fillStyle = "rgba(0, 0, 0, 0.08)";
    ctx.fillRect(p.x - 2, p.y - 2, p.w + 4, p.h + 4);
    ctx.fillStyle = spec.path_color;
    ctx.fillRect(p.x, p.y, p.w, p.h);
  }

  const near = nearestDoorway();

  // Landmarks
  for (const lm of spec.landmarks) {
    const isNear = near && near.id === lm.id;
    const isVisited = visitedMemories.has(lm.id);

    // Shadow
    ctx.fillStyle = "rgba(15, 23, 42, 0.16)";
    ctx.fillRect(lm.x + 6, lm.y + 8, lm.w, lm.h);

    // Building body
    ctx.fillStyle = lm.wall_color;
    ctx.fillRect(lm.x, lm.y, lm.w, lm.h);
    ctx.strokeStyle = isNear ? "#fef08a" : "rgba(15, 23, 42, 0.28)";
    ctx.lineWidth = isNear ? 3 : 1.5;
    ctx.strokeRect(lm.x, lm.y, lm.w, lm.h);

    // Roof band
    ctx.fillStyle = lm.roof_color;
    ctx.fillRect(lm.x - 4, lm.y - 4, lm.w + 8, 28);

    // Decorative windows
    ctx.fillStyle = "rgba(254, 249, 195, 0.85)";
    ctx.fillRect(lm.x + 22, lm.y + 42, 28, 22);
    ctx.fillRect(lm.x + lm.w - 50, lm.y + 42, 28, 22);

    // Doorway & welcome mat
    ctx.fillStyle = "#451a03";
    ctx.fillRect(lm.door_x - 14, lm.door_y - 22, 28, 22);
    ctx.fillStyle = "#fde68a";
    ctx.fillRect(lm.door_x - 16, lm.door_y, 32, 8);

    // Landmark title pill
    ctx.fillStyle = "rgba(255, 255, 255, 0.92)";
    ctx.fillRect(lm.x + 12, lm.y + lm.h - 46, lm.w - 24, 22);
    ctx.fillStyle = "#0f172a";
    ctx.font = "600 12px system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.fillText(lm.name, lm.x + lm.w / 2, lm.y + lm.h - 31);

    // Visited indicator
    if (isVisited) {
      ctx.fillStyle = "#10b981";
      ctx.beginPath();
      ctx.arc(lm.x + lm.w - 14, lm.y + 12, 9, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#ffffff";
      ctx.font = "bold 11px system-ui, sans-serif";
      ctx.fillText("✓", lm.x + lm.w - 14, lm.y + 16);
    }

    // Floating [E] Enter prompt
    if (isNear) {
      ctx.fillStyle = "#0f172a";
      ctx.fillRect(lm.door_x - 42, lm.door_y + 14, 84, 22);
      ctx.fillStyle = "#fef08a";
      ctx.font = "bold 11px system-ui, sans-serif";
      ctx.fillText("[E] Enter", lm.door_x, lm.door_y + 29);
    }
  }

  drawPlayer(player.x, player.y);
}

function drawInterior() {
  const theme = activeInterior.interior_theme;
  ctx.fillStyle = "#0f141d";
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  const rx = 120;
  const ry = 90;
  const rw = 720;
  const rh = 420;
  const tile = 40;

  // Tiled interior floor
  for (let tx = 0; tx < rw; tx += tile) {
    for (let ty = 0; ty < rh; ty += tile) {
      const even = ((tx / tile) + (ty / tile)) % 2 === 0;
      ctx.fillStyle = even ? theme.floor_primary : theme.floor_secondary;
      ctx.fillRect(rx + tx, ry + ty, tile, tile);
    }
  }

  // Room walls
  ctx.strokeStyle = theme.trim;
  ctx.lineWidth = 12;
  ctx.strokeRect(rx, ry, rw, rh);

  // Exit doormat at bottom center
  ctx.fillStyle = "#fde68a";
  ctx.fillRect(450, ry + rh - 14, 60, 12);

  // Centered memory card plaque
  ctx.fillStyle = "rgba(255, 255, 255, 0.94)";
  ctx.fillRect(210, 135, 540, 165);
  ctx.strokeStyle = theme.accent;
  ctx.lineWidth = 2;
  ctx.strokeRect(210, 135, 540, 165);

  ctx.fillStyle = "#0f172a";
  ctx.font = "bold 20px system-ui, sans-serif";
  ctx.textAlign = "center";
  ctx.fillText(activeInterior.memory.title, 480, 170);

  ctx.fillStyle = theme.accent;
  ctx.font = "600 14px system-ui, sans-serif";
  ctx.fillText(activeInterior.memory.greeting, 480, 198);

  ctx.fillStyle = "#334155";
  ctx.font = "14px system-ui, sans-serif";
  drawWrappedText(activeInterior.memory.caption, 480, 232, 480, 22);

  drawPlayer(player.x, player.y);
}

let lastTime = performance.now();
function loop(now) {
  const dt = Math.min(0.05, (now - lastTime) / 1000);
  lastTime = now;
  update(dt);
  if (spec) {
    if (activeInterior) drawInterior();
    else drawOverworld();
  }
  requestAnimationFrame(loop);
}

window.addEventListener("keydown", (e) => {
  if (["ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "Space"].includes(e.code)) {
    e.preventDefault();
  }
  keys.add(e.code);
  if (e.code === "KeyE") toggleInterior();
  if (e.code === "Escape" && activeInterior) toggleInterior();
});
window.addEventListener("keyup", (e) => keys.delete(e.code));
window.addEventListener("blur", () => keys.clear());

interactBtn.addEventListener("click", () => {
  toggleInterior();
  interactBtn.blur();
});

resetBtn.addEventListener("click", () => {
  if (!spec) return;
  activeInterior = null;
  keys.clear();
  player.x = spec.player_spawn.x;
  player.y = spec.player_spawn.y;
  resetBtn.blur();
});

presetSelect.addEventListener("change", async () => {
  const val = presetSelect.value;
  keys.clear();
  if (val === "fetched") {
    await tryFetchGenerated();
  } else if (BUILTIN_PRESETS[val]) {
    loadWorldSpec(BUILTIN_PRESETS[val]);
  }
  presetSelect.blur();
});

fileInput.addEventListener("change", async (e) => {
  const file = e.target.files?.[0];
  if (!file) return;
  keys.clear();
  const parsed = JSON.parse(await file.text());
  loadWorldSpec(parsed);
  fileInput.blur();
});

async function tryFetchGenerated() {
  if (window.__SAUDADE_WORLD_SPEC__) {
    loadWorldSpec(window.__SAUDADE_WORLD_SPEC__);
    return;
  }
  try {
    const res = await fetch("./world_spec.json");
    if (!res.ok) throw new Error("Not found");
    loadWorldSpec(await res.json());
  } catch {
    loadWorldSpec(BUILTIN_PRESETS.village);
  }
}

tryFetchGenerated();
requestAnimationFrame(loop);
