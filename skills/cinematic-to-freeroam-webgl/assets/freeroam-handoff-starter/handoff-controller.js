import * as THREE from "three";

/**
 * Minimal zero-build reference implementation for Stage 6 (cinematic-to-freeroam-webgl):
 * 1. Scripted time-reversal cinematic track (Ruins -> Living Roman Atrium & Forum Colonnade)
 * 2. Smooth 0.5s cubic camera pose handoff into WASD + drag/pointer-lock free roam (and back to film)
 * 3. Courtyard & portal segment collision (walk from the street through the doorway into the Atrium/Impluvium)
 * 4. Deterministic headless agent inspection hooks on window.__WORLD_DEBUG__
 */

const canvas = document.getElementById("viewport");
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: "high-performance" });
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
renderer.setSize(window.innerWidth, window.innerHeight);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;

const scene = new THREE.Scene();
const fogColor = new THREE.Color(0xd9b38c);
scene.background = fogColor;
scene.fog = new THREE.FogExp2(fogColor.getHex(), 0.009);

const camera = new THREE.PerspectiveCamera(55, window.innerWidth / window.innerHeight, 0.15, 600);

// Lighting: Sun + Sky hemisphere two-tone balance
const hemiLight = new THREE.HemisphereLight(0x9ec5ff, 0x5c4738, 0.65);
scene.add(hemiLight);

const sunLight = new THREE.DirectionalLight(0xffd29d, 2.4);
sunLight.castShadow = true;
sunLight.shadow.mapSize.set(2048, 2048);
sunLight.shadow.camera.near = 1;
sunLight.shadow.camera.far = 160;
const d = 48;
sunLight.shadow.camera.left = -d;
sunLight.shadow.camera.right = d;
sunLight.shadow.camera.top = d;
sunLight.shadow.camera.bottom = -d;
scene.add(sunLight);

// Ground, basalt street & stepping stones
const groundMat = new THREE.MeshStandardMaterial({ color: 0x6e6559, roughness: 0.92 });
const ground = new THREE.Mesh(new THREE.PlaneGeometry(280, 280), groundMat);
ground.rotation.x = -Math.PI / 2;
ground.receiveShadow = true;
scene.add(ground);

const streetMat = new THREE.MeshStandardMaterial({ color: 0x3b3a3c, roughness: 0.84 });
const street = new THREE.Mesh(new THREE.BoxGeometry(8.0, 0.06, 90.0), streetMat);
street.position.set(0, 0.03, 14);
street.receiveShadow = true;
scene.add(street);

// Dual-state groups: ruins base (always present) + restored upper architecture (driven by epochMix 0..1)
const ruinsGroup = new THREE.Group();
const restoredGroup = new THREE.Group();
scene.add(ruinsGroup, restoredGroup);

const wallSegments2D = []; // { ax, az, bx, bz } in Three.js XZ plane for doorway-aware collision

function addWallWithCollision(x1, z1, x2, z2, thickness, ruinH, fullH, matRuin, matRestored) {
  const dx = x2 - x1;
  const dz = z2 - z1;
  const len = Math.hypot(dx, dz);
  const cx = 0.5 * (x1 + x2);
  const cz = 0.5 * (z1 + z2);
  const yaw = -Math.atan2(dz, dx);

  const ruinMesh = new THREE.Mesh(new THREE.BoxGeometry(len, ruinH, thickness), matRuin);
  ruinMesh.position.set(cx, 0.5 * ruinH, cz);
  ruinMesh.rotation.y = yaw;
  ruinMesh.castShadow = true;
  ruinMesh.receiveShadow = true;
  ruinsGroup.add(ruinMesh);

  const upperH = Math.max(0.1, fullH - ruinH);
  const upperMesh = new THREE.Mesh(new THREE.BoxGeometry(len, upperH, thickness - 0.02), matRestored);
  upperMesh.position.set(cx, ruinH + 0.5 * upperH, cz);
  upperMesh.rotation.y = yaw;
  upperMesh.userData.targetY = ruinH + 0.5 * upperH;
  upperMesh.castShadow = true;
  upperMesh.receiveShadow = true;
  restoredGroup.add(upperMesh);

  wallSegments2D.push({ ax: x1, az: z1, bx: x2, bz: z2, halfThick: 0.5 * thickness });
}

// Build a Roman Domus with primary doorway (width 2.6m at z = -4) + open Atrium & Impluvium pool
const matTufaRuin = new THREE.MeshStandardMaterial({ color: 0x8a7968, roughness: 0.9 });
const matPompeianRed = new THREE.MeshStandardMaterial({ color: 0x942922, roughness: 0.58 });
const matStuccoOchre = new THREE.MeshStandardMaterial({ color: 0xd6a760, roughness: 0.65 });
const matTerracotta = new THREE.MeshStandardMaterial({ color: 0xb4532a, roughness: 0.72 });

// Front facade split into two segments to leave a real walkable 2.6m portal opening at x in [-1.3, +1.3]
addWallWithCollision(-10, -4, -1.3, -4, 0.55, 1.6, 6.2, matTufaRuin, matPompeianRed);
addWallWithCollision(1.3, -4, 10, -4, 0.55, 1.4, 6.2, matTufaRuin, matPompeianRed);
// Side & back walls enclosing the Atrium courtyard (z from -4 to -24)
addWallWithCollision(-10, -4, -10, -24, 0.55, 1.8, 6.2, matTufaRuin, matStuccoOchre);
addWallWithCollision(10, -4, 10, -24, 0.55, 1.5, 6.2, matTufaRuin, matStuccoOchre);
addWallWithCollision(-10, -24, 10, -24, 0.55, 2.1, 6.2, matTufaRuin, matStuccoOchre);

// Impluvium water basin at center of Atrium (0, -14)
const waterMesh = new THREE.Mesh(
  new THREE.BoxGeometry(5.2, 0.14, 5.2),
  new THREE.MeshStandardMaterial({ color: 0x1d6f8a, roughness: 0.12, metalness: 0.1 })
);
waterMesh.position.set(0, 0.08, -14);
ruinsGroup.add(waterMesh);

// Peristyle columns around the Impluvium + Compluvium pitched roof rings (restored state)
const colGeoRuin = new THREE.CylinderGeometry(0.26, 0.30, 1.9, 14);
const colGeoTop = new THREE.CylinderGeometry(0.23, 0.26, 3.3, 14);
for (const cx of [-3.6, 3.6]) {
  for (const cz of [-10.4, -14.0, -17.6]) {
    const baseCol = new THREE.Mesh(colGeoRuin, matTufaRuin);
    baseCol.position.set(cx, 0.95, cz);
    baseCol.castShadow = true;
    ruinsGroup.add(baseCol);

    const topCol = new THREE.Mesh(colGeoTop, matStuccoOchre);
    topCol.position.set(cx, 1.9 + 1.65, cz);
    topCol.userData.targetY = 1.9 + 1.65;
    topCol.castShadow = true;
    restoredGroup.add(topCol);

    wallSegments2D.push({ ax: cx - 0.25, az: cz, bx: cx + 0.25, bz: cz, halfThick: 0.25 });
  }
}

// Four roof slabs leaving an open central Compluvium over the Impluvium!
const roofSpecs = [
  { x: 0, z: -6.6, w: 20.6, d: 5.2 },
  { x: 0, z: -21.4, w: 20.6, d: 5.2 },
  { x: -6.9, z: -14.0, w: 6.8, d: 9.6 },
  { x: 6.9, z: -14.0, w: 6.8, d: 9.6 },
];
for (const r of roofSpecs) {
  const slab = new THREE.Mesh(new THREE.BoxGeometry(r.w, 0.32, r.d), matTerracotta);
  slab.position.set(r.x, 6.36, r.z);
  slab.userData.targetY = 6.36;
  slab.castShadow = true;
  restoredGroup.add(slab);
}

// State variables
let mode = "film"; // 'film' | 'handoff' | 'freeroam'
let filmTime = 0;
const FILM_DURATION = 14.0;
let epochMix = 0.0;
let sunHour = 16.25;

const player = { x: 0, y: 1.72, z: 16, yaw: 0, pitch: -0.05, radius: 0.38 };
const handoffAnim = { active: false, t: 0, duration: 0.55, fromPos: new THREE.Vector3(), fromQuat: new THREE.Quaternion(), toPos: new THREE.Vector3(), toQuat: new THREE.Quaternion() };

const epochSlider = document.getElementById("epochSlider");
const hourSlider = document.getElementById("hourSlider");
const btnToggleMode = document.getElementById("btnToggleMode");
const modeBadge = document.getElementById("modeBadge");
const hintText = document.getElementById("hintText");
const perfReadout = document.getElementById("perfReadout");
const placeBanner = document.getElementById("placeBanner");

function applySunHour(hour) {
  sunHour = hour;
  const norm = (hour - 6) / 13; // 0 at 6:00, 1 at 19:00
  const elev = Math.sin(Math.PI * Math.max(0.04, Math.min(0.96, norm))) * 1.12;
  const azim = -1.2 + norm * 2.5;
  sunLight.position.set(Math.cos(azim) * Math.cos(elev) * 60, Math.sin(elev) * 60, Math.sin(azim) * Math.cos(elev) * 60);
  const warm = 1 - Math.sin(Math.PI * norm);
  fogColor.setRGB(0.76 + 0.14 * warm, 0.72 - 0.12 * warm, 0.68 - 0.22 * warm);
  scene.background = fogColor;
  scene.fog.color.copy(fogColor);
}

function applyEpochMix(val) {
  epochMix = Math.max(0, Math.min(1, val));
  epochSlider.value = String(Math.round(epochMix * 100));
  restoredGroup.visible = epochMix > 0.01;
  for (const child of restoredGroup.children) {
    const ty = child.userData.targetY ?? child.position.y;
    const drop = (1 - epochMix) * 3.5;
    child.position.y = ty - drop;
    child.scale.y = Math.max(0.01, epochMix);
  }
}

function sampleFilmPose(t) {
  const u = Math.min(1, t / FILM_DURATION);
  const smooth = u * u * (3 - 2 * u);
  // Camera glides down from aerial ruin overview to street-level doorway while reversing time from ruins -> AD 79!
  const pos = new THREE.Vector3(
    Math.sin(u * Math.PI) * 7.5,
    THREE.MathUtils.lerp(15.0, 1.72, smooth),
    THREE.MathUtils.lerp(28.0, 7.5, smooth)
  );
  const lookAt = new THREE.Vector3(0, THREE.MathUtils.lerp(1.5, 2.1, smooth), -12.0);
  const m = new THREE.Matrix4().lookAt(pos, lookAt, new THREE.Vector3(0, 1, 0));
  const quat = new THREE.Quaternion().setFromRotationMatrix(m);
  return { pos, quat, autoEpoch: Math.min(1, Math.max(0, (u - 0.15) / 0.7)) };
}

function resolveWallCollisions(px, pz, r) {
  let x = px;
  let z = pz;
  for (const seg of wallSegments2D) {
    const vx = seg.bx - seg.ax;
    const vz = seg.bz - seg.az;
    const len2 = vx * vx + vz * vz || 1e-6;
    const t = Math.max(0, Math.min(1, ((x - seg.ax) * vx + (z - seg.az) * vz) / len2));
    const cx = seg.ax + t * vx;
    const cz = seg.az + t * vz;
    const dx = x - cx;
    const dz = z - cz;
    const dist = Math.hypot(dx, dz);
    const minDist = r + seg.halfThick;
    if (dist < minDist) {
      const nx = dist > 1e-5 ? dx / dist : 0;
      const nz = dist > 1e-5 ? dz / dist : 1;
      x = cx + nx * minDist;
      z = cz + nz * minDist;
    }
  }
  return { x, z };
}

function enterFreeroam() {
  const euler = new THREE.Euler().setFromQuaternion(camera.quaternion, "YXZ");
  player.x = camera.position.x;
  player.y = 1.72;
  player.z = camera.position.z;
  player.yaw = euler.y;
  player.pitch = THREE.MathUtils.clamp(euler.x, -1.1, 1.1);

  handoffAnim.active = true;
  handoffAnim.t = 0;
  handoffAnim.fromPos.copy(camera.position);
  handoffAnim.fromQuat.copy(camera.quaternion);
  handoffAnim.toPos.set(player.x, player.y, player.z);
  handoffAnim.toQuat.setFromEuler(new THREE.Euler(player.pitch, player.yaw, 0, "YXZ"));

  mode = "freeroam";
  btnToggleMode.textContent = "回到影片 · 继续放映 (Resume Film)";
  modeBadge.textContent = "自由漫游 · 观众已接管镜头";
  hintText.textContent = "WASD 移动（可穿过正门进入前厅蓄水池内院）· 按住鼠标拖动环顾 · Shift 加速";
}

function resumeFilm() {
  mode = "film";
  if (filmTime >= FILM_DURATION - 0.2) filmTime = 0;
  btnToggleMode.textContent = "接过缰绳 · 入画行游 (Enter World)";
  modeBadge.textContent = "放映模式 · 时间倒流序幕";
  hintText.textContent = "镜头随时可接管：点击下方「接过缰绳 · 入画行游」，走进前厅与柱廊内院";
}

btnToggleMode.addEventListener("click", () => {
  if (mode === "film") enterFreeroam();
  else resumeFilm();
});

epochSlider.addEventListener("input", (e) => applyEpochMix(Number(e.target.value) / 100));
hourSlider.addEventListener("input", (e) => applySunHour(Number(e.target.value)));

// Input state
const keys = new Set();
window.addEventListener("keydown", (e) => keys.add(e.code));
window.addEventListener("keyup", (e) => keys.delete(e.code));

let dragging = false;
let lastMouse = { x: 0, y: 0 };
canvas.addEventListener("pointerdown", (e) => { dragging = true; lastMouse = { x: e.clientX, y: e.clientY }; });
window.addEventListener("pointerup", () => { dragging = false; });
window.addEventListener("pointermove", (e) => {
  if (!dragging || mode !== "freeroam") return;
  player.yaw -= (e.clientX - lastMouse.x) * 0.0042;
  player.pitch = THREE.MathUtils.clamp(player.pitch - (e.clientY - lastMouse.y) * 0.0036, -1.2, 1.2);
  lastMouse = { x: e.clientX, y: e.clientY };
});

let lastPlace = "";
function updateWorld(dt) {
  if (mode === "film") {
    filmTime = Math.min(FILM_DURATION, filmTime + dt);
    const pose = sampleFilmPose(filmTime);
    camera.position.copy(pose.pos);
    camera.quaternion.copy(pose.quat);
    applyEpochMix(pose.autoEpoch);
    if (filmTime >= FILM_DURATION) {
      enterFreeroam(); // Automatic seamless handoff when time-reversal shot ends!
    }
  } else if (handoffAnim.active) {
    handoffAnim.t = Math.min(1, handoffAnim.t + dt / handoffAnim.duration);
    const k = 1 - Math.pow(1 - handoffAnim.t, 3);
    camera.position.lerpVectors(handoffAnim.fromPos, handoffAnim.toPos, k);
    camera.quaternion.slerpQuaternions(handoffAnim.fromQuat, handoffAnim.toQuat, k);
    if (handoffAnim.t >= 1) handoffAnim.active = false;
  } else {
    const speed = (keys.has("ShiftLeft") || keys.has("ShiftRight") ? 9.0 : 4.6) * dt;
    const fwdX = -Math.sin(player.yaw);
    const fwdZ = -Math.cos(player.yaw);
    const rightX = Math.cos(player.yaw);
    const rightZ = -Math.sin(player.yaw);
    let nx = player.x;
    let nz = player.z;
    if (keys.has("KeyW") || keys.has("ArrowUp")) { nx += fwdX * speed; nz += fwdZ * speed; }
    if (keys.has("KeyS") || keys.has("ArrowDown")) { nx -= fwdX * speed; nz -= fwdZ * speed; }
    if (keys.has("KeyD") || keys.has("ArrowRight")) { nx += rightX * speed; nz += rightZ * speed; }
    if (keys.has("KeyA") || keys.has("ArrowLeft")) { nx -= rightX * speed; nz -= rightZ * speed; }
    const hit = resolveWallCollisions(nx, nz, player.radius);
    player.x = hit.x;
    player.z = hit.z;
    camera.position.set(player.x, player.y, player.z);
    camera.quaternion.setFromEuler(new THREE.Euler(player.pitch, player.yaw, 0, "YXZ"));
  }

  const insideAtrium = player.x > -9.5 && player.x < 9.5 && player.z < -4.2 && player.z > -23.5;
  const place = insideAtrium ? "DOMUS ATRIUM & IMPLUVIUM · 住宅前厅内院" : "VIA FORI · 铺石古街";
  if (place !== lastPlace) {
    lastPlace = place;
    placeBanner.textContent = place;
    placeBanner.style.opacity = "1";
    setTimeout(() => { placeBanner.style.opacity = "0"; }, 2400);
  }
}

let lastPerfTs = performance.now();
let frameAccum = 0;
let frameCount = 0;

function tick(now) {
  const dt = Math.min(0.05, (now - lastPerfTs) / 1000);
  lastPerfTs = now;
  updateWorld(dt);
  renderer.render(scene, camera);

  frameAccum += dt * 1000;
  frameCount += 1;
  if (frameCount >= 20) {
    const avgMs = (frameAccum / frameCount).toFixed(1);
    perfReadout.textContent = `${avgMs} ms/f · DrawCalls: ${renderer.info.render.calls} · Tris: ${renderer.info.render.triangles}`;
    frameAccum = 0;
    frameCount = 0;
  }
  requestAnimationFrame(tick);
}

applySunHour(sunHour);
applyEpochMix(0);

// URL timestamp deep-link support (e.g. ?t=8.5#premiere)
const params = new URLSearchParams(window.location.search);
if (params.has("t")) {
  filmTime = THREE.MathUtils.clamp(Number(params.get("t")) || 0, 0, FILM_DURATION);
}

// Deterministic headless agent debug hooks
window.__WORLD_DEBUG__ = {
  teleport(x, y, z, yawDeg = 0, pitchDeg = 0) {
    mode = "freeroam";
    handoffAnim.active = false;
    player.x = x;
    player.y = y;
    player.z = z;
    player.yaw = THREE.MathUtils.degToRad(yawDeg);
    player.pitch = THREE.MathUtils.degToRad(pitchDeg);
    camera.position.set(x, y, z);
    camera.quaternion.setFromEuler(new THREE.Euler(player.pitch, player.yaw, 0, "YXZ"));
    renderer.render(scene, camera);
  },
  setMode(nextMode) {
    if (nextMode === "freeroam") enterFreeroam();
    else resumeFilm();
  },
  setEpochMix(v) {
    applyEpochMix(v);
    renderer.render(scene, camera);
  },
  stepFrames(n = 1, dt = 1 / 60) {
    for (let i = 0; i < n; i++) updateWorld(dt);
    renderer.render(scene, camera);
    return this.stats();
  },
  snapshotDataURL() {
    renderer.render(scene, camera);
    return canvas.toDataURL("image/png");
  },
  stats() {
    const gl = renderer.getContext();
    return {
      mode,
      epochMix,
      player: { ...player },
      drawCalls: renderer.info.render.calls,
      triangles: renderer.info.render.triangles,
      webglError: gl.getError(),
    };
  },
};

window.addEventListener("resize", () => {
  const portrait = window.innerHeight > window.innerWidth;
  camera.fov = portrait ? 72 : 55;
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight);
});

requestAnimationFrame(tick);
