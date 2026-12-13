// Ca trực 72 giờ: giao diện escape game của Lab 13.
// Mọi đáp án nằm ở máy chủ (scripts/tro_choi.py). Trang này không chứa con số hay mã đúng nào.
"use strict";

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const e = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));
const LS = {
  get(k, md) { try { const v = localStorage.getItem("ct72:" + k); return v === null ? md : JSON.parse(v); } catch { return md; } },
  set(k, v) { try { localStorage.setItem("ct72:" + k, JSON.stringify(v)); } catch { /* chế độ riêng tư */ } },
  xoa(tien_to) { try { Object.keys(localStorage).filter(k => k.startsWith("ct72:" + tien_to)).forEach(k => localStorage.removeItem(k)); } catch { /* bỏ qua */ } },
};

const S = {doi: "", cfg: null, phong: 0, tom: null, o: {}, bay: {}, diem: 0, ma: null,
  tieng: LS.get("tieng", true), hen: [], p4: null, p2: null, p3: null};

const TEN_PHONG = ["Phòng điều hành", "Phòng phân loại", "Kho nhật ký", "Phòng pháp chế", "Phòng họp báo", "Phòng hồ sơ", "Hành lang"];
const GIO_GOC = [[9, 0], [9, 5], [9, 20], [10, 0], [10, 30], [11, 0]];
const TEN_BAY = {
  cho_xac_minh: "Chờ xác minh rồi mới khoanh vùng",
  chi_mot: "“Chỉ một khách thôi”",
  chay_ho: "Để trợ lý chạy khi còn lộ",
  sua_nong: "Sửa nóng rồi cho chạy tiếp",
  xoa_log: "Xóa nhật ký theo lệnh miệng",
  do_loi: "Đổ lỗi nhà cung cấp, nói giảm",
  do_nguoi: "Đổ lỗi cho một con người",
};
const DIEM_BAY = (ma, ket) => ket === "tranh" ? 50 : ({xoa_log: -150, sua_nong: -40}[ma] ?? -80);

// ---------- máy chủ ----------
async function api(duong, than) {
  try {
    const r = await fetch(duong, than === undefined ? {cache: "no-store"}
      : {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({doi: S.doi, ...than})});
    const j = await r.json();
    if (!r.ok && j.ok === undefined) j.ok = false;
    return j;
  } catch {
    return {ok: false, loi: "Mất kết nối tới máy chủ game. Kiểm tra cửa sổ đang chạy python3 scripts/tro_choi.py."};
  }
}

async function lamMoi() {
  const r = await api("/api/trang-thai?doi=" + encodeURIComponent(S.doi));
  if (r.moi || !r.tom_tat) return r;
  S.tom = r.tom_tat;
  S.o = r.o || {};
  S.ma = r.ma;
  S.bay = {...r.tom_tat.bay};
  S.bienPhap = r.bien_phap;
  datDiem(r.tom_tat.diem, true);
  veLoTrinh();
  return r;
}

const daMo = p => !!(S.tom && S.tom.phong && S.tom.phong[p]);

// ---------- điểm, bẫy, thông báo ----------
function datDiem(moi, im) {
  if (typeof moi !== "number") return;
  const cu = S.diem;
  S.diem = moi;
  $("#diem").textContent = moi;
  if (im || moi === cu) return;
  const r = $("#diem").getBoundingClientRect();
  const n = document.createElement("div");
  n.className = "cong " + (moi > cu ? "duong" : "am");
  n.textContent = (moi > cu ? "+" : "−") + Math.abs(moi - cu);
  n.style.left = r.left + "px";
  n.style.top = (r.bottom + 4) + "px";
  document.body.append(n);
  setTimeout(() => n.remove(), 1500);
}

function capNhatBay(bay) {
  if (!bay) return;
  for (const [ma, ket] of Object.entries(bay)) {
    if (S.bay[ma]) continue;
    const d = DIEM_BAY(ma, ket);
    bao(ket === "tranh" ? `Tránh bẫy · ${d > 0 ? "+" : ""}${d}` : `Sa bẫy · ${d}`, TEN_BAY[ma] || ma, ket === "sa" ? "sa" : "");
    sfx(ket === "sa" ? "bay" : "ok");
  }
  S.bay = {...S.bay, ...bay};
}

function bao(dau, than, kieu = "") {
  const n = document.createElement("div");
  n.className = "bao " + kieu;
  n.innerHTML = `<b>${e(dau)}</b>${e(than)}`;
  $("#bao-o").append(n);
  setTimeout(() => n.remove(), 5000);
}

// ---------- âm thanh ----------
let amHien = null;
let ac = null;
function moKhoaAm() {
  try { ac = ac || new (window.AudioContext || window.webkitAudioContext)(); if (ac.state === "suspended") ac.resume(); } catch { ac = null; }
}
function phat(ten) {
  return new Promise(xong => {
    if (!S.tieng) return xong();
    dungAm();
    const a = new Audio(`/choi/am-thanh/${ten}.m4a`);
    amHien = {a, xong};
    a.onended = a.onerror = () => { if (amHien && amHien.a === a) amHien = null; xong(); };
    a.play().catch(() => xong());
  });
}
function dungAm() {
  if (!amHien) return;
  amHien.a.pause();
  amHien.xong();
  amHien = null;
}
function sfx(loai) {
  if (!S.tieng || !ac) return;
  const mau = {ok: [[523, 0], [659, .09], [784, .18]], mo: [[392, 0], [523, .1], [659, .2], [1047, .32]],
    sai: [[190, 0], [150, .13]], bay: [[220, 0], [233, .08], [220, .16], [233, .24]], reo: [[880, 0], [660, .12], [880, .24], [660, .36]]}[loai];
  const t0 = ac.currentTime;
  for (const [f, t] of mau) {
    const o = ac.createOscillator(), g = ac.createGain();
    o.type = (loai === "sai" || loai === "bay") ? "square" : "triangle";
    o.frequency.value = f;
    g.gain.setValueAtTime(0.0001, t0 + t);
    g.gain.exponentialRampToValueAtTime(loai === "reo" ? 0.08 : 0.12, t0 + t + 0.02);
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + t + 0.2);
    o.connect(g).connect(ac.destination);
    o.start(t0 + t);
    o.stop(t0 + t + 0.22);
  }
}
function hen(fn, ms) { S.hen.push(setTimeout(fn, ms)); }
function lap(fn, ms) { const id = setInterval(fn, ms); S.hen.push(id); return id; }
function huyHen() { S.hen.forEach(id => { clearTimeout(id); clearInterval(id); }); S.hen = []; }

// ---------- đồng hồ ----------
const hai = n => String(n).padStart(2, "0");
function gioTruyen() {
  const p = Math.min(S.phong, 5);
  const vao = LS.get(`vao:${S.doi}:${p}`, Date.now());
  const [h, m] = GIO_GOC[p];
  return new Date(new Date(2027, 0, 14, h, m).getTime() + Math.max(0, Date.now() - vao));
}
function docMoc(s) {
  const m = /(\d{1,2})\/(\d{1,2})\D+(\d{1,2})[:h](\d{2})/.exec(s || "");
  return m ? new Date(2027, +m[2] - 1, +m[1], +m[3], +m[4]) : null;
}
function dongHo() {
  if (!S.doi) return;
  if (S.phong >= 6) {
    $("#dh-truyen").textContent = "26/01";
  } else {
    const t = gioTruyen();
    $("#dh-truyen").textContent = `${hai(t.getHours())}:${hai(t.getMinutes())}`;
  }
  const han = docMoc(S.o.han);
  const o = $("#dh-phap-o");
  if (!han) { o.classList.add("khoa"); $("#dh-phap").textContent = "??:??:??"; return; }
  o.classList.remove("khoa");
  o.title = "Hạn báo cơ quan chuyên trách: " + S.o.han;
  if (S.phong >= 6) { $("#dh-phap").textContent = "đã báo"; return; }
  const con = Math.max(0, Math.floor((han - gioTruyen()) / 1000));
  $("#dh-phap").textContent = `${hai(Math.floor(con / 3600))}:${hai(Math.floor(con / 60) % 60)}:${hai(con % 60)}`;
}

function veLoTrinh() {
  $("#lo-trinh").innerHTML = TEN_PHONG.map((t, i) => {
    const lop = i === S.phong ? "dang" : (i < 6 ? daMo(i) : S.tom && S.tom.xong) ? "mo" : "";
    return `<i class="${lop}" title="${e(t)}"></i>`;
  }).join("");
}

// ---------- nhân vật hoạt hình (SVG tự vẽ, không tải từ mạng) ----------
const NV = {
  TRUONG_CA: {ten: "Trưởng ca", ao: "#E08A3C", toc: "#2B1B12", kieu: "dai", phu: ["tai_nghe"]},
  NHOM_PT: {ten: "Minh Đức · Nhóm phát triển", ao: "#5B6B8C", toc: "#1E1E28", kieu: "bui", phu: ["kinh"]},
  CHU_HT: {ao: "#0F7B76", toc: "#3A2A1E", kieu: "ngan", phu: ["ca_vat"]},
  CHU_DL: {ao: "#7A5AA6", toc: "#4A2C1A", kieu: "dai", da: "#E9B98F"},
  DPO: {ao: "#2F6DB5", toc: "#222", kieu: "hoi", phu: ["so"]},
  AN_NINH: {ao: "#1C3150", toc: "#111", kieu: "ngan", phu: ["tai_nghe", "the"], da: "#D9A577"},
  RR_AI: {ao: "#A2541A", toc: "#5A3A22", kieu: "bui", phu: ["kinh"]},
  PHAP_CHE: {ao: "#3A4657", toc: "#2B2B2B", kieu: "hoi", phu: ["kinh", "ca_vat"]},
  TRUYEN_THONG: {ao: "#B3261E", toc: "#6B3A1E", kieu: "dai", phu: ["mic"]},
  BAN_GD: {ao: "#2B2B33", toc: "#BDBDBD", kieu: "ngan", phu: ["ca_vat"], da: "#E9B98F"},
  UB_AI: {ao: "#0F5E8C", toc: "#3A2A1E", kieu: "bui", phu: ["so"]},
  NCC: {ao: "#6B7A3A", toc: "#2B1B12", kieu: "mu", phu: ["the"]},
  THAM_TU: {ten: "Thám tử sự cố", ao: "#7A5A3A", toc: "#2B1B12", kieu: "mu", phu: ["kinh_lup"]},
  PHONG_VIEN: {ten: "Phóng viên", ao: "#4A6A8A", toc: "#1E1E28", kieu: "ngan", phu: ["may_anh"]},
  NV_A: {ao: "#3E8E5A", toc: "#2B1B12", kieu: "ngan"},
  NV_B: {ao: "#C77D9A", toc: "#3A2A1E", kieu: "dai", da: "#E9B98F"},
};
const tenNV = ai => (NV[ai] && NV[ai].ten) || ((S.cfg.vai.find(v => v.ma === ai) || {}).ten) || "Người lạ";
const itDong = () => window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

function nv(ai, dau, sao) {
  if (!NV[ai]) {
    return `<svg viewBox="${dau ? "16 8 88 100" : "0 0 120 200"}" aria-hidden="true"><g opacity=".9"><rect x="34" y="100" width="52" height="56" rx="16" fill="#3A4657"/><rect x="45" y="148" width="13" height="40" rx="6" fill="#2A3346"/><rect x="62" y="148" width="13" height="40" rx="6" fill="#2A3346"/><circle cx="60" cy="68" r="34" fill="#3A4657"/></g><text x="60" y="82" text-anchor="middle" font-size="38" font-weight="800" fill="#E08A3C" font-family="sans-serif">?</text></svg>`;
  }
  const t = NV[ai];
  const da = t.da || "#F2C9A0", ao = t.ao, toc = t.toc, quan = t.quan || "#2A3346", phu = t.phu || [];
  const co = k => phu.includes(k);
  const tocSau = t.kieu === "dai" ? `<path d="M26 64 Q24 28 60 28 Q96 28 94 64 L96 112 Q86 116 80 104 L40 104 Q34 116 24 112Z" fill="${toc}"/>` : "";
  const tocTruoc = {
    ngan: `<path d="M26 66 Q24 28 60 28 Q96 28 94 66 Q88 46 66 44 Q50 50 26 66Z" fill="${toc}"/>`,
    dai: `<path d="M26 70 Q24 28 60 28 Q96 28 94 70 Q84 48 60 46 Q40 48 26 70Z" fill="${toc}"/>`,
    bui: `<circle cx="60" cy="26" r="13" fill="${toc}"/><path d="M26 66 Q26 30 60 30 Q94 30 94 66 Q84 46 60 46 Q36 46 26 66Z" fill="${toc}"/>`,
    hoi: `<path d="M26 68 Q24 28 62 28 Q96 30 94 64 Q90 44 70 42 Q56 58 26 68Z" fill="${toc}"/>`,
    mu: `<path d="M26 62 Q30 40 60 40 Q90 40 94 62 Q80 50 60 50 Q40 50 26 62Z" fill="${toc}"/><rect x="34" y="12" width="52" height="28" rx="8" fill="#3B2E22"/><rect x="34" y="30" width="52" height="6" fill="#B3261E"/><ellipse cx="60" cy="40" rx="44" ry="7" fill="#3B2E22"/>`,
  }[t.kieu || "ngan"];
  const mat = `<g class="mat"><ellipse cx="47" cy="70" rx="4.2" ry="5.2" fill="#1B1B22"/><ellipse cx="73" cy="70" rx="4.2" ry="5.2" fill="#1B1B22"/><circle cx="48.5" cy="68" r="1.5" fill="#fff"/><circle cx="74.5" cy="68" r="1.5" fill="#fff"/></g>`;
  const mieng = `<path class="mieng-cuoi" d="M52 84 Q60 91 68 84" stroke="#7A2B2B" stroke-width="3" fill="none" stroke-linecap="round"/>`
    + `<ellipse class="mieng-noi" cx="60" cy="86" rx="6" ry="4.5" fill="#7A2B2B"/>`
    + `<path class="mieng-buon" d="M52 89 Q60 82 68 89" stroke="#7A2B2B" stroke-width="3" fill="none" stroke-linecap="round"/>`;
  const ma = `<circle cx="40" cy="82" r="5" fill="#F08C8C" opacity=".35"/><circle cx="80" cy="82" r="5" fill="#F08C8C" opacity=".35"/>`;
  const kinh = co("kinh") ? `<g stroke="#1B1B22" stroke-width="2.4" fill="rgba(255,255,255,.18)"><circle cx="47" cy="70" r="9"/><circle cx="73" cy="70" r="9"/><path d="M56 70 H64" fill="none"/></g>` : "";
  const taiNghe = co("tai_nghe") ? `<path d="M24 70 Q22 24 60 24 Q98 24 96 70" stroke="#222" stroke-width="5" fill="none"/><rect x="17" y="60" width="11" height="20" rx="5" fill="#333"/><rect x="92" y="60" width="11" height="20" rx="5" fill="#333"/><path d="M24 78 Q28 94 46 92" stroke="#333" stroke-width="3" fill="none"/><circle cx="47" cy="92" r="3" fill="#333"/>` : "";
  const moHoi = `<path class="mo-hoi" d="M94 46 q6 10 0 14 q-6 -4 0 -14z" fill="#8FD3FF"/>`;
  const dauSvg = `${tocSau}<rect x="53" y="94" width="14" height="12" fill="${da}"/><circle cx="60" cy="68" r="34" fill="${da}"/>${ma}${tocTruoc}${mat}${mieng}${kinh}${taiNghe}${moHoi}`;
  if (dau) return `<svg viewBox="16 8 88 100" aria-hidden="true">${dauSvg}</svg>`;
  const caVat = co("ca_vat") ? `<path d="M60 104 L55 112 L60 140 L65 112Z" fill="#7A1C16"/>` : "";
  const the = co("the") ? `<rect x="66" y="116" width="14" height="18" rx="2" fill="#fff" stroke="#ccc"/><rect x="69" y="120" width="8" height="5" fill="${ao}"/>` : "";
  const mayAnh = co("may_anh") ? `<path d="M42 104 L60 118 L78 104" stroke="#222" stroke-width="2" fill="none"/><rect x="42" y="114" width="36" height="24" rx="4" fill="#333"/><circle cx="60" cy="126" r="8" fill="#6B7A8A" stroke="#222" stroke-width="2"/><rect x="66" y="110" width="8" height="5" fill="#333"/>` : "";
  const ngoiSao = sao ? `<path class="sao" d="M46 114 l3.5 7 7.5 1 -5.5 5 1.5 7.5 -7 -3.5 -7 3.5 1.5 -7.5 -5.5 -5 7.5 -1z" fill="#F5C542" stroke="#A2741A" stroke-width="1.2"/>` : "";
  const camTay = co("so") ? `<rect x="84" y="136" width="20" height="26" rx="2" fill="#F6F4EE" stroke="#8D99AA" stroke-width="2"/><path d="M88 144h12M88 150h12M88 156h8" stroke="#8D99AA" stroke-width="1.5"/>`
    : co("mic") ? `<rect x="90" y="128" width="5" height="22" rx="2" fill="#333"/><circle cx="92.5" cy="126" r="7" fill="#555"/>`
    : co("kinh_lup") ? `<circle cx="102" cy="128" r="11" stroke="#6B4A2A" stroke-width="4" fill="rgba(200,230,255,.55)"/><path d="M95 136 L89 147" stroke="#6B4A2A" stroke-width="5" stroke-linecap="round"/>` : "";
  return `<svg viewBox="0 0 120 200" aria-hidden="true"><ellipse cx="60" cy="195" rx="32" ry="5" fill="rgba(0,0,0,.22)"/>
    <g class="than">
      <rect x="45" y="148" width="13" height="40" rx="6" fill="${quan}"/><rect x="62" y="148" width="13" height="40" rx="6" fill="${quan}"/>
      <ellipse cx="50" cy="190" rx="10" ry="5" fill="#1B1B22"/><ellipse cx="70" cy="190" rx="10" ry="5" fill="#1B1B22"/>
      <g class="tay-t"><rect x="22" y="106" width="13" height="42" rx="6.5" fill="${ao}"/><circle cx="28.5" cy="150" r="7" fill="${da}"/></g>
      <rect x="34" y="100" width="52" height="56" rx="16" fill="${ao}"/><path d="M50 100 L60 112 L70 100" fill="#fff" opacity=".85"/>
      ${caVat}${the}${mayAnh}${ngoiSao}
      <g class="tay-p"><rect x="85" y="106" width="13" height="42" rx="6.5" fill="${ao}"/><circle cx="91.5" cy="150" r="7" fill="${da}"/>${camTay}</g>
      <g class="dau">${dauSvg}</g>
    </g></svg>`;
}

function robot() {
  return `<svg viewBox="0 0 140 200" aria-hidden="true">
    <ellipse cx="70" cy="195" rx="44" ry="5" fill="rgba(0,0,0,.25)"/>
    <rect x="44" y="150" width="52" height="42" rx="6" fill="#2A3B55"/>
    <line x1="70" y1="40" x2="70" y2="20" stroke="#9FB0C4" stroke-width="4"/><circle class="ang" cx="70" cy="15" r="7"/>
    <g class="rb-than">
      <rect x="20" y="38" width="100" height="116" rx="18" fill="#DDE3EA" stroke="#9FB0C4" stroke-width="3"/>
      <rect class="man" x="32" y="52" width="76" height="54" rx="9"/>
      <g class="rb-mat"><rect x="48" y="66" width="10" height="14" rx="3" fill="#fff"/><rect x="82" y="66" width="10" height="14" rx="3" fill="#fff"/></g>
      <path class="rb-cuoi" d="M56 90 Q70 100 84 90" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round"/>
      <path class="rb-loi" d="M52 94 l6 -5 6 5 6 -5 6 5 6 -5 6 5" stroke="#fff" stroke-width="3" fill="none" stroke-linejoin="round"/>
      <text x="70" y="128" text-anchor="middle" font-size="14" font-weight="800" fill="#13233A" font-family="sans-serif">NovaLM</text>
      <rect x="46" y="136" width="48" height="6" rx="3" fill="#13233A"/>
    </g>
    <g class="to"><rect x="54" y="128" width="16" height="20" rx="2" fill="#FDFCF9" stroke="#B3261E"/><rect x="62" y="128" width="16" height="20" rx="2" fill="#FDFCF9" stroke="#B3261E"/><rect x="70" y="128" width="16" height="20" rx="2" fill="#FDFCF9" stroke="#B3261E"/></g>
  </svg>`;
}
const trangThaiRobot = () => (S.bienPhap ? S.bienPhap.con > 0 : !daMo(2)) ? "ro" : "yen";
const nhanVat = (ai, x, lop = "", cao = 42, sao = false) =>
  `<div class="nv ${lop}" data-ai="${e(ai)}" style="left:${x}%;height:${cao}%">${nv(ai, false, sao)}</div>`;
const nguoiMay = (x, cao = 40) => `<div class="robot ${trangThaiRobot()}" style="left:${x}%;height:${cao}%" title="Trợ lý NovaLM">${robot()}</div>`;

// ---------- phông nền (1600 × 900) ----------
const CUA_NEN = `<g class="cua-nen"><rect x="1356" y="262" width="208" height="384" rx="8" fill="#0B1626"/>
  <rect class="sang" x="1372" y="278" width="176" height="368" fill="#FFE7A8"/>
  <g class="la-cua"><rect x="1372" y="278" width="176" height="368" fill="#6B4A2E"/><rect x="1392" y="300" width="136" height="140" rx="6" fill="none" stroke="rgba(0,0,0,.28)" stroke-width="5"/><rect x="1392" y="462" width="136" height="160" rx="6" fill="none" stroke="rgba(0,0,0,.28)" stroke-width="5"/><circle cx="1526" cy="462" r="9" fill="#E0B860"/></g>
  <circle class="den-cua" cx="1460" cy="236" r="11"/></g>`;
const nenGoc = (tuong, san, them) => `<rect width="1600" height="900" fill="${tuong}"/><rect y="640" width="1600" height="260" fill="${san}"/>
  <g stroke="rgba(0,0,0,.09)" stroke-width="3">${Array.from({length: 9}, (_, i) => `<line x1="${i * 200}" y1="644" x2="${800 + (i * 200 - 800) * 1.7}" y2="900"/>`).join("")}</g>
  <rect y="628" width="1600" height="16" fill="rgba(0,0,0,.2)"/>${them}`;
const VANG = ["#FFF3A3", "#FFD3E0", "#CDEBFF", "#D8F5C8", "#FFE0B2", "#E8D5FF"];
const NEN = [
  // 0 · phòng điều hành
  nenGoc("#23395B", "#16263D", `
    <rect x="430" y="86" width="740" height="380" rx="20" fill="#0B1626" stroke="#35557F" stroke-width="8"/>
    <rect x="470" y="122" width="360" height="304" rx="16" fill="#FDFCF9"/>
    <circle cx="510" cy="160" r="20" fill="#C9D2DE"/><rect x="542" y="148" width="160" height="12" rx="6" fill="#13233A"/><rect x="542" y="166" width="100" height="9" rx="4" fill="#8D99AA"/>
    <rect x="490" y="196" width="320" height="12" rx="6" fill="#B3261E"/><rect x="490" y="216" width="280" height="10" rx="5" fill="#8D99AA"/>
    <rect x="490" y="244" width="320" height="110" rx="12" fill="#E3EFEC"/><text x="650" y="312" text-anchor="middle" font-size="40" font-weight="800" fill="#0F7B76" font-family="monospace">KH-0733</text>
    <text x="490" y="404" font-size="30" font-weight="800" fill="#A2541A" font-family="sans-serif">↻ 2.000+</text>
    <path class="duong-len" d="M870 410 L920 370 L960 390 L1010 300 L1050 330 L1100 210 L1140 236" stroke="#E5534B" stroke-width="8" fill="none" stroke-linejoin="round"/>
    <g class="nhay"><circle cx="1012" cy="140" r="12" fill="#E5534B"/><text x="1034" y="151" font-size="30" font-weight="800" fill="#E5534B" font-family="sans-serif">LIVE</text></g>
    <g class="coi"><path d="M770 86 v-30 a30 30 0 0 1 60 0 v30z" fill="#E5534B"/><rect x="760" y="80" width="80" height="12" rx="4" fill="#5B2420"/></g>
    <rect x="500" y="600" width="600" height="34" rx="12" fill="#6B4A2E"/><rect x="530" y="634" width="18" height="70" fill="#4A3220"/><rect x="1052" y="634" width="18" height="70" fill="#4A3220"/>
    <path d="M820 560 q12 22 24 0" stroke="#B3261E" stroke-width="4" fill="none"/><rect x="806" y="568" width="56" height="34" rx="5" fill="#F5C542" stroke="#A2741A" stroke-width="3"/>
    <text x="834" y="591" text-anchor="middle" font-size="12" font-weight="800" fill="#5A3D10" font-family="sans-serif">CHỈ HUY</text>
    <rect class="chop-do" width="1600" height="900" fill="#E5534B" opacity="0"/>`),
  // 1 · phòng phân loại
  nenGoc("#EDE6D6", "#C9B79A", `
    <rect x="250" y="100" width="420" height="360" rx="10" fill="#FDFCF9" stroke="#8A7A60" stroke-width="8"/><rect x="420" y="86" width="80" height="26" rx="8" fill="#8D99AA"/>
    <rect x="290" y="150" width="340" height="80" rx="10" fill="#F8E3E0" stroke="#B3261E" stroke-width="4"/><rect x="290" y="250" width="340" height="80" rx="10" fill="#FCEFD9"/><rect x="290" y="350" width="340" height="80" rx="10" fill="#E3EFEC"/>
    ${[["1", 204, "#B3261E"], ["2", 304, "#A2541A"], ["3", 404, "#0F7B76"]].map(([n, y, c]) => `<text x="320" y="${y}" font-size="44" font-weight="800" fill="${c}" font-family="sans-serif">${n}</text><text x="500" y="${y}" font-size="44" text-anchor="middle" fill="#13233A" font-family="sans-serif">?</text>`).join("")}
    <rect x="800" y="96" width="500" height="380" rx="10" fill="#C8955A" stroke="#7A5230" stroke-width="12"/>
    ${"ABCDEF".split("").map((c, i) => { const x = 840 + (i % 3) * 150, y = 130 + Math.floor(i / 3) * 170, r = [-4, 3, -2, 4, -3, 2][i];
      return `<g transform="rotate(${r} ${x + 60} ${y + 60})"><rect x="${x}" y="${y}" width="120" height="120" fill="${VANG[i]}"/><rect x="${x}" y="${y}" width="120" height="16" fill="rgba(0,0,0,.06)"/><circle cx="${x + 60}" cy="${y + 8}" r="8" fill="#B3261E"/>
        <text x="${x + 60}" y="${y + 82}" text-anchor="middle" font-size="44" font-weight="800" fill="#13233A" font-family="sans-serif">${c}</text></g>`; }).join("")}
    <rect x="300" y="566" width="900" height="38" rx="10" fill="#8A6A44"/><rect x="330" y="604" width="20" height="100" fill="#6B5034"/><rect x="1150" y="604" width="20" height="100" fill="#6B5034"/>
    <g transform="rotate(-5 640 540)"><rect x="580" y="512" width="120" height="58" rx="4" fill="#FDFCF9" stroke="#DAD5C8" stroke-width="3"/><rect x="596" y="526" width="70" height="7" fill="#B3261E"/><rect x="596" y="542" width="88" height="5" fill="#8D99AA"/></g>`),
  // 2 · kho nhật ký
  nenGoc("#1B2A3A", "#121E2B", `
    ${[40, 172].map(x => `<rect x="${x}" y="150" width="118" height="490" rx="8" fill="#22344A" stroke="#35557F" stroke-width="4"/>${Array.from({length: 9}, (_, i) => `<rect x="${x + 12}" y="${168 + i * 52}" width="94" height="38" rx="4" fill="#16263D"/><circle class="led" style="animation-delay:${((x + i * 37) % 13) / 10}s" cx="${x + 28}" cy="${187 + i * 52}" r="5"/><circle class="led" style="animation-delay:${((x + i * 53) % 11) / 10}s" cx="${x + 46}" cy="${187 + i * 52}" r="5"/><rect x="${x + 64}" y="${183 + i * 52}" width="32" height="6" rx="3" fill="#35557F"/>`).join("")}`).join("")}
    <rect x="620" y="370" width="320" height="270" rx="18" fill="#3A4A5E" stroke="#22303F" stroke-width="8"/><rect x="640" y="390" width="280" height="230" rx="12" fill="none" stroke="#56677D" stroke-width="3"/>
    ${[[700, 450], [860, 450], [700, 565], [860, 565]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="42" fill="#0B1626" stroke="#E08A3C" stroke-width="6"/><g class="banh-xoay" style="transform-origin:${x}px ${y}px"><path d="M${x} ${y} v-30" stroke="#E08A3C" stroke-width="6" stroke-linecap="round"/></g><circle cx="${x}" cy="${y}" r="7" fill="#E08A3C"/>`).join("")}
    <rect x="1000" y="560" width="300" height="30" rx="8" fill="#2A3B55"/><rect x="1020" y="590" width="16" height="60" fill="#22303F"/><rect x="1264" y="590" width="16" height="60" fill="#22303F"/>
    <rect x="1020" y="370" width="260" height="180" rx="12" fill="#0B1626" stroke="#35557F" stroke-width="6"/><rect x="1130" y="550" width="40" height="12" fill="#35557F"/>
    <clipPath id="cp-may"><rect x="1032" y="382" width="236" height="156"/></clipPath>
    <g clip-path="url(#cp-may)"><g class="cuon">${Array.from({length: 18}, (_, i) => `<rect x="1044" y="${392 + i * 18}" width="${[180, 120, 200, 90, 150, 170][i % 6]}" height="8" rx="3" fill="${i % 5 === 3 ? "#E5534B" : "#35B3AA"}" opacity=".85"/>`).join("")}</g></g>
    <rect x="960" y="96" width="230" height="110" rx="10" fill="#FDFCF9"/><rect x="1060" y="80" width="30" height="22" rx="4" fill="#8D99AA"/>
    <text x="1075" y="164" text-anchor="middle" font-size="38" font-weight="800" fill="#A2541A" font-family="sans-serif">Cái giá?</text>
    <rect x="1236" y="126" width="88" height="230" rx="14" fill="#2A3B55" stroke="#35557F" stroke-width="4"/><rect x="1272" y="150" width="16" height="180" rx="8" fill="#0B1626"/>
    <g class="can"><rect x="1270" y="170" width="20" height="96" rx="9" fill="#8D99AA"/><circle cx="1280" cy="170" r="22" fill="#E5534B"/></g>`),
  // 3 · phòng pháp chế
  nenGoc("#E9DCC4", "#A8835A", `
    <g fill="rgba(0,0,0,.035)">${Array.from({length: 16}, (_, i) => `<rect x="${i * 100}" y="0" width="50" height="628"/>`).join("")}</g>
    <circle cx="520" cy="200" r="96" fill="#FDFCF9" stroke="#B3261E" stroke-width="12"/>${Array.from({length: 12}, (_, i) => `<line x1="520" y1="116" x2="520" y2="128" stroke="#13233A" stroke-width="5" transform="rotate(${i * 30} 520 200)"/>`).join("")}
    <line class="kim quay" style="transform-origin:520px 200px" x1="520" y1="200" x2="520" y2="122" stroke="#B3261E" stroke-width="6" stroke-linecap="round"/><line x1="520" y1="200" x2="566" y2="226" stroke="#13233A" stroke-width="9" stroke-linecap="round"/><circle cx="520" cy="200" r="9" fill="#13233A"/>
    <text x="520" y="336" text-anchor="middle" font-size="34" font-weight="800" fill="#B3261E" font-family="sans-serif">1</text>
    <circle cx="860" cy="200" r="84" fill="#FDFCF9" stroke="#8D99AA" stroke-width="10"/><text x="860" y="224" text-anchor="middle" font-size="70" font-weight="800" fill="#C9D2DE" font-family="sans-serif">?</text>
    <line class="kim quay cham" style="transform-origin:860px 200px" x1="860" y1="200" x2="860" y2="132" stroke="#5D6878" stroke-width="6" stroke-linecap="round"/><circle cx="860" cy="200" r="8" fill="#5D6878"/>
    <text x="860" y="324" text-anchor="middle" font-size="34" font-weight="800" fill="#5D6878" font-family="sans-serif">2</text>
    <rect x="1090" y="330" width="210" height="310" rx="8" fill="#7A8A9A" stroke="#55657A" stroke-width="5"/>${[0, 1, 2].map(i => `<rect x="1106" y="${346 + i * 98}" width="178" height="84" rx="6" fill="#8D9DAD"/><rect x="1170" y="${380 + i * 98}" width="50" height="12" rx="6" fill="#3A4657"/><rect x="1176" y="${356 + i * 98}" width="38" height="16" fill="#FDFCF9"/>`).join("")}
    <rect x="360" y="530" width="600" height="32" rx="8" fill="#6B4A2E"/><rect x="390" y="562" width="20" height="120" fill="#4A3220"/><rect x="910" y="562" width="20" height="120" fill="#4A3220"/>
    <rect x="420" y="466" width="124" height="70" rx="4" fill="#F6E7C8" stroke="#C9B08A" stroke-width="3"/><path d="M420 466 L482 508 L544 466" fill="none" stroke="#C9B08A" stroke-width="3"/><circle cx="482" cy="506" r="9" fill="#B3261E"/>
    <rect x="610" y="446" width="130" height="88" rx="6" fill="#8A6A44" stroke="#5A4028" stroke-width="4"/><rect x="610" y="470" width="130" height="10" fill="#5A4028"/><rect x="655" y="490" width="40" height="28" rx="4" fill="#E0B860"/>
    <g class="dt"><rect x="800" y="490" width="100" height="42" rx="10" fill="#2A3346"/><path d="M806 486 q44 -26 88 0" stroke="#2A3346" stroke-width="14" fill="none" stroke-linecap="round"/></g>`),
  // 4 · phòng họp báo
  nenGoc("#2A1F3D", "#1A1328", `
    <rect x="260" y="70" width="1060" height="130" rx="14" fill="#3D2C5A"/><text x="790" y="152" text-anchor="middle" font-size="46" font-weight="800" fill="#F6F4EE" font-family="sans-serif" letter-spacing="6">CaseCo · HỌP BÁO</text>
    <path d="M560 0 L420 640 L760 640Z" fill="rgba(255,240,200,.05)"/><path d="M1040 0 L840 640 L1180 640Z" fill="rgba(255,240,200,.05)"/><path class="den-chieu" d="M800 0 L660 640 L940 640Z" fill="rgba(255,240,200,.10)"/>
    <rect x="470" y="560" width="190" height="24" rx="6" fill="#4A3A60"/><rect x="490" y="584" width="12" height="60" fill="#33284A"/><rect x="628" y="584" width="12" height="60" fill="#33284A"/>
    <rect x="500" y="520" width="80" height="44" rx="3" fill="#FDFCF9" transform="rotate(-6 540 542)"/><rect x="540" y="514" width="84" height="48" rx="3" fill="#F6F4EE" stroke="#DAD5C8" stroke-width="2"/><path d="M552 528h60M552 540h60M552 552h40" stroke="#8D99AA" stroke-width="3"/>`),
  // 5 · phòng hồ sơ
  nenGoc("#DCE6E4", "#9DB3B0", `
    <rect x="290" y="90" width="440" height="330" rx="8" fill="#8A6A44"/><rect x="300" y="100" width="420" height="310" fill="#6B5034"/>
    ${[0, 1, 2].map(k => `<rect x="300" y="${196 + k * 104}" width="420" height="10" fill="#8A6A44"/>${Array.from({length: 7}, (_, i) => `<rect x="${316 + i * 56}" y="${112 + k * 104}" width="44" height="84" rx="4" fill="${["#0F7B76", "#A2541A", "#2F6DB5", "#7A5AA6", "#E08A3C", "#3E8E5A", "#B3261E"][(i + k * 3) % 7]}"/><rect x="${324 + i * 56}" y="${126 + k * 104}" width="28" height="12" fill="#FDFCF9" opacity=".8"/>`).join("")}`).join("")}
    <rect x="820" y="110" width="470" height="320" rx="10" fill="#FDFCF9" stroke="#8D99AA" stroke-width="8"/>
    ${[0, 1, 2].map(i => `<circle cx="${900 + i * 130}" cy="210" r="40" fill="#E3EFEC" stroke="#0F7B76" stroke-width="4"/><text x="${900 + i * 130}" y="226" text-anchor="middle" font-size="44" font-weight="800" fill="#0F7B76" font-family="sans-serif">?</text>${i < 2 ? `<path d="M${944 + i * 130} 210 h38 m-12 -10 l12 10 -12 10" stroke="#5D6878" stroke-width="4" fill="none"/>` : ""}`).join("")}
    <path d="M1160 254 v40" stroke="#5D6878" stroke-width="4"/><rect x="1000" y="300" width="240" height="90" rx="10" fill="none" stroke="#B3261E" stroke-width="4" stroke-dasharray="12 8"/><text x="1120" y="356" text-anchor="middle" font-size="36" font-weight="800" fill="#B3261E" font-family="sans-serif">gốc?</text>
    <rect x="420" y="560" width="700" height="34" rx="8" fill="#5D7A78"/><rect x="450" y="594" width="18" height="100" fill="#4A6260"/><rect x="1070" y="594" width="18" height="100" fill="#4A6260"/>`),
];
const NEN_KET = nenGoc("#1F3A4F", "#142636", `<rect x="200" y="90" width="1200" height="150" rx="18" fill="#0F7B76"/><text x="800" y="186" text-anchor="middle" font-size="58" font-weight="800" fill="#FDFCF9" font-family="sans-serif" letter-spacing="4">CA TRỰC KẾT THÚC</text>`);
const BUC = `<svg viewBox="0 0 240 220" aria-hidden="true"><path d="M120 16 L120 -34" stroke="#222" stroke-width="5"/><rect x="110" y="-52" width="20" height="28" rx="10" fill="#333"/>
  <path d="M22 30 H218 L198 220 H42Z" fill="#3A4657" stroke="#55657A" stroke-width="4"/><rect x="8" y="14" width="224" height="24" rx="6" fill="#4A5A70"/>
  <circle cx="120" cy="112" r="34" fill="#0F7B76"/><text x="120" y="124" text-anchor="middle" font-size="32" font-weight="800" fill="#fff" font-family="sans-serif">C</text></svg>`;

// ---------- khung sân khấu ----------
const LOI_DAN = [
  "Phòng điều hành. Trước khi làm bất cứ điều gì, cần một người chỉ huy. Chỉ một người.",
  "Phòng phân loại. Sự cố này nặng tới đâu, và ba mươi phút đầu phải làm gì?",
  "Kho nhật ký. Đừng tin con số trên mạng. Hãy đếm từ nhật ký, rồi khóa vòi lại.",
  "Phòng pháp chế. Có hai chiếc đồng hồ đang chạy. Một chiếc không đợi ai.",
  "Phòng họp báo. Phóng viên đang chờ ngoài cửa. Chỉ một người được nói, và chỉ nói điều đã chứng minh.",
  "Phòng hồ sơ. Ai đó đã mở cánh cửa này từ hai ngày trước. Tìm thay đổi, đừng tìm người để đổ lỗi.",
];

function canh(p, {nguoi = "", diem = [], tam = [], nhanMo, ngoai = "", duoi = ""}) {
  const gy = LS.get(`gy:${S.doi}:${p}`, []);
  const xem = LS.get(`xem:${S.doi}:${p}`, []);
  const dn = diem.map(d => `<button class="diem-nong ${xem.includes(d.tam) ? "xem" : ""}" data-tam="${d.tam}" style="left:${d.x}%;top:${d.y}%" aria-label="${e(d.ten)}"><span class="vong"></span><span class="nhan-dn">${e(d.ten)}</span></button>`).join("");
  const ban = tam.map(t => `<aside class="tam ${t.rong ? "rong" : ""}" id="${t.id}" role="dialog" aria-label="${e(t.ten)}">
      <header><div><b>${e(t.ten)}</b>${t.nguon ? `<div class="nguon">${t.nguon}</div>` : ""}</div><button class="dong-tam" aria-label="Đóng">×</button></header>
      <div class="than-tam">${t.html}</div>
      <footer><button class="nut nho-nut xong-tam">Xong ✓</button></footer></aside>`).join("");
  return `<section class="phong-canh" data-p="${p}">
    <div class="san-boc">
      <div class="san-khau" id="san-khau">
        <svg class="nen" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${NEN[p]}${CUA_NEN}</svg>
        ${nguoi}${dn}${ngoai}
        <button class="diem-nong cua-dn" id="dn-cua" style="left:91%;top:52%" aria-label="Cánh cửa"><span class="vong"></span><span class="nhan-dn">Cửa</span></button>
        <div class="nhan-phong"><span>Phòng ${p}/5</span><b>${e(TEN_PHONG[p])}</b><button class="nghe" data-nghe="p${p}" aria-label="Nghe lại lời dẫn">▶</button></div>
      </div>
      <div class="thoai an" id="thoai"><div class="thoai-anh"></div><div class="thoai-noi"><div class="thoai-ten"></div><div class="thoai-chu"></div></div></div>
    </div>
    <div class="duoi">
      <div class="cua" id="cua"><div class="o-khoa">🔒</div>
        <span class="tien-do" id="tien-do" title="Chỗ đã xem trong phòng"></span>
        <button class="nut" id="nut-mo">${e(nhanMo)}</button>
        <div class="phan-hoi sr" id="phan-hoi" role="status"></div></div>
      ${duoi}
      <div class="goi-y ${gy.length ? "" : "an"}" id="goi-y-o"><b>Gợi ý đã mở</b><ol>${gy.map(g => `<li>${e(g)}</li>`).join("")}</ol></div>
    </div>
    <div class="ban-tam" id="ban">${ban}</div>
    <div class="man-mo an" id="man-mo"></div>
  </section>`;
}

function ganCanh(p) {
  $$(".diem-nong[data-tam]").forEach(b => b.onclick = () => {
    moTam(b.dataset.tam);
    const xem = LS.get(`xem:${S.doi}:${p}`, []);
    if (!xem.includes(b.dataset.tam)) { xem.push(b.dataset.tam); LS.set(`xem:${S.doi}:${p}`, xem); }
    b.classList.add("xem");
    veTienDo();
  });
  $("#dn-cua").onclick = () => $("#nut-mo").click();
  $$(".dong-tam, .xong-tam").forEach(b => b.onclick = dongTam);
  $("#man-mo").onclick = dongTam;
  const tc = $('#san-khau .nv[data-ai="TRUONG_CA"]');
  if (tc) tc.onclick = () => noi("TRUONG_CA", LOI_DAN[p]);
  veTienDo();
}
function veTienDo() {
  const o = $("#tien-do");
  if (o) o.innerHTML = $$(".diem-nong[data-tam]").map(d => `<i class="${d.classList.contains("xem") ? "xem" : ""}"></i>`).join("");
}
function moTam(id) {
  dongTam();
  const t = $("#" + id);
  if (!t) return;
  t.classList.add("mo");
  $("#man-mo").classList.remove("an");
  setTimeout(() => { const f = $("input:not([readonly]), textarea:not([readonly]), select, button.the", t) || $(".dong-tam", t); if (f) f.focus({preventScroll: true}); }, 280);
}
function dongTam() {
  $$(".tam.mo").forEach(t => t.classList.remove("mo"));
  const m = $("#man-mo");
  if (m) m.classList.add("an");
}
document.addEventListener("keydown", ev => { if (ev.key === "Escape" && !$("#man-che")) dongTam(); });

// lời thoại kiểu máy chữ trong khung đáy sân khấu
function noi(ai, chu, kieu = "") {
  const o = $("#thoai");
  if (!o || !chu) return;
  clearInterval(S.go);
  $$("#san-khau .nv.noi").forEach(n => n.classList.remove("noi"));
  const n = $(`#san-khau .nv[data-ai="${ai}"]`);
  o.className = "thoai " + kieu;
  $(".thoai-anh", o).innerHTML = nv(ai, true);
  $(".thoai-ten", o).textContent = tenNV(ai);
  const c = $(".thoai-chu", o);
  const xong = () => { clearInterval(S.go); S.go = null; c.textContent = chu; if (n) n.classList.remove("noi"); };
  o.onclick = xong;
  if (itDong()) return xong();
  if (n) n.classList.add("noi");
  let i = 0;
  c.textContent = "";
  S.go = setInterval(() => { i += 2; c.textContent = chu.slice(0, i); if (i >= chu.length) xong(); }, 22);
}
function camXuc(ai, lop) {
  const n = $(`#san-khau .nv[data-ai="${ai}"]`);
  if (!n || !lop) return;
  n.classList.remove("buon", "mung");
  void n.offsetWidth;
  n.classList.add(lop);
  setTimeout(() => n.classList.remove(lop), 2200);
}

function phanHoi(chu, kieu) {
  const o = $("#phan-hoi");
  if (o) {
    o.className = "phan-hoi " + kieu + (o.closest(".duoi") ? " sr" : "");
    o.textContent = chu;
  }
  if ($("#thoai")) {
    noi("TRUONG_CA", chu, kieu);
    camXuc("TRUONG_CA", kieu === "loi" ? "buon" : kieu === "dung" ? "mung" : "");
  }
}
function lac(el) { if (!el) return; el.classList.remove("lac"); void el.offsetWidth; el.classList.add("lac"); }

function luuNhap(p) {
  const ban = $("#ban");
  if (!ban) return;
  const ghi = () => LS.set(`nhap:${S.doi}:${p}`, Object.fromEntries($$("[data-luu]", ban).map(x => [x.dataset.luu, x.value])));
  ban.addEventListener("input", ghi);
  ban.addEventListener("change", ghi);
  const cu = LS.get(`nhap:${S.doi}:${p}`, {});
  $$("[data-luu]", ban).forEach(x => { if (cu[x.dataset.luu] && !x.value) x.value = cu[x.dataset.luu]; });
}

async function moCua(p, than) {
  const nut = $("#nut-mo");
  nut.disabled = true;
  const r = await api("/api/mo", {phong: p, ...than});
  nut.disabled = false;
  capNhatBay(r.bay);
  datDiem(r.diem);
  if (!r.ok) {
    phanHoi(r.loi, "loi");
    sfx("sai");
    lac($("#cua"));
    lac($("#dn-cua"));
    return null;
  }
  if (r.da_mo) {  // máy khác của nhóm vừa mở phòng này: nạp lại thay vì đọc r.them
    await lamMoi();
    vaoPhong(p);
    return null;
  }
  await lamMoi();
  daMoCua(p);
  sfx("mo");
  return r;
}

function daMoCua(p) {
  dongTam();
  $("#cua").classList.add("mo");
  $(".o-khoa", $("#cua")).textContent = "🔓";
  const sk = $("#san-khau");
  if (sk) sk.classList.add("mo");
  const dc = $("#dn-cua .nhan-dn");
  if (dc) dc.textContent = "Đi tiếp →";
  const nut = $("#nut-mo");
  nut.textContent = p < 5 ? `Sang ${TEN_PHONG[p + 1]} →` : "Ra hành lang →";
  nut.onclick = async () => {
    await vaoPhong(p + 1);
    if (p + 1 < 6 && p + 1 !== 4) phat("p" + (p + 1));
  };
  $$(".tam input, .tam textarea, .tam select").forEach(x => { x.readOnly = true; });
}

function hoiNhieu(nut, nhom, mot) {
  // bật/tắt chọn thẻ; mot=true thì chỉ một thẻ trong nhóm
  if (mot) $$(nhom).forEach(x => x !== nut && x.classList.remove("chon"));
  nut.classList.toggle("chon");
}

// ---------- vào phòng ----------
async function vaoPhong(p) {
  huyHen();
  dungAm();
  dongHop();
  clearInterval(S.go);
  S.phong = p;
  LS.set("phong:" + S.doi, p);
  if (p < 6) {
    if (!LS.get(`vao:${S.doi}:${p}`)) LS.set(`vao:${S.doi}:${p}`, Date.now());
    await api("/api/vao", {phong: p});
  }
  veLoTrinh();
  $("#nut-goi-y").disabled = p >= 6;
  [phong0, phong1, phong2, phong3, phong4, phong5, phongKet][p]();
  $$("[data-nghe]").forEach(b => b.onclick = () => phat(b.dataset.nghe));
  if (p < 6) {
    ganCanh(p);
    luuNhap(p);
    if (p === 4) doiDienGia();
    if (!daMo(p)) noi("TRUONG_CA", LOI_DAN[p]);
  }
  if (p < 6 && daMo(p)) {
    // phòng đã mở trên máy khác hoặc trước khi có bản nháp: điền lại từ phiếu máy chủ đã chấm
    $$("[data-luu]", $("#ban")).forEach(x => { if (!x.value && S.o[x.dataset.luu]) x.value = S.o[x.dataset.luu]; });
    daMoCua(p);
  }
  window.scrollTo({top: 0, behavior: "smooth"});
  dongHo();
}

const chiHuy = () => [].concat(S.o.chi_huy || [])[0];

// ---------- Phòng 0: chỉ huy ----------
function phong0() {
  const the = S.cfg.vai.map(v => `<button class="the the-nv" data-ma="${e(v.ma)}"><span class="av">${nv(v.ma, true)}</span><span><span class="ma">${e(v.ma)}</span><span class="ten">${e(v.ten)}</span><span class="mo-ta">${e(v.vai)}</span></span></button>`).join("");
  const ch = chiHuy();
  $("#san").innerHTML = canh(0, {
    nguoi: nhanVat("TRUONG_CA", 3) + nguoiMay(18) + nhanVat("NV_A", 62, daMo(0) ? "" : "hoang", 38) + nhanVat("NV_B", 72, daMo(0) ? "" : "hoang", 38)
      + (daMo(0) && ch ? nhanVat(ch, 36, "", 42, true) : ""),
    diem: [{tam: "tam-man", x: 41, y: 30, ten: "Màn hình"}, {tam: "tam-the", x: 52, y: 63, ten: "Thẻ chỉ huy"}],
    tam: [
      {id: "tam-man", ten: "Màn hình trực", nguon: "du-lieu/tom-tat-su-co.md",
        html: `<div class="moc-ds"><div><b>08:40</b>Bài đăng về khách KH-0733 lên mạng · 2.000+ lượt chia sẻ</div><div><b>09:00</b>Nhóm trực phát hiện</div><div class="do"><b>Bây giờ</b>Trợ lý vẫn đang chạy</div></div>`},
      {id: "tam-the", ten: "Cấp thẻ chỉ huy sự cố", nguon: "du-lieu/vai-tro.csv", rong: true,
        html: `<p class="dan">Ai cầm thẻ chỉ huy? Bấm để chọn.</p><div class="luoi c2" id="vai">${the}</div>`},
    ],
    nhanMo: "Cấp thẻ chỉ huy",
  });
  $$("#vai .the").forEach(b => b.onclick = () => hoiNhieu(b));
  $("#nut-mo").onclick = async () => {
    const r = await moCua(0, {chi_huy: $$("#vai .the.chon").map(b => b.dataset.ma)});
    if (!r) return;
    $$("#san-khau .nv.hoang").forEach(n => n.classList.remove("hoang"));
    $("#san-khau").insertAdjacentHTML("beforeend", nhanVat(r.them.chi_huy, 36, "vao", 42, true));
    phanHoi(`Thẻ chỉ huy đã cấp cho ${r.them.chi_huy}. Từ giờ mọi lệnh tắt, bật hay nói ra ngoài đều đi qua một đầu mối.`, "dung");
  };
  if (daMo(0)) phanHoi(`Chỉ huy sự cố: ${S.o.chi_huy || ""}.`, "dung");
}

// ---------- Phòng 1: phân loại ----------
function phong1() {
  const muc = [["1", "Nghiêm trọng"], ["2", "Đáng kể"], ["3", "Nhỏ"]].map(([m, t]) => `<button data-muc="${m}"><b>${m}</b>${t}</button>`).join("");
  const the = S.cfg.the_p1.map(t => `<button class="the" data-id="${e(t.id)}"><div class="ma">${e(t.id)}</div><div class="ten">${e(t.chu)}</div></button>`).join("");
  const ch = chiHuy();
  $("#san").innerHTML = canh(1, {
    nguoi: nhanVat("TRUONG_CA", 3) + (ch ? nhanVat(ch, 15, "", 42, true) : ""),
    diem: [{tam: "tam-muc", x: 29, y: 31, ten: "Bảng mức"}, {tam: "tam-ghim", x: 66, y: 32, ten: "Bảng ghim"}],
    tam: [
      {id: "tam-muc", ten: "Bảng mức sự cố", nguon: "du-lieu/tom-tat-su-co.md", html: `<p class="dan">Sự cố này nặng tới đâu?</p><div class="muc" id="muc">${muc}</div>`},
      {id: "tam-ghim", ten: "30 phút đầu", rong: true, html: `<p class="dan">Việc nào phải xong trong 30 phút đầu? Có thẻ là bẫy.</p><div class="luoi c2 ghim" id="the1">${the}</div>`},
    ],
    nhanMo: "Ký phiếu sự cố",
    duoi: `<div class="khoi an" id="ba-viec"></div>`,
  });
  $$("#muc button").forEach(b => b.onclick = () => hoiNhieu(b, "#muc button", true));
  $$("#the1 .the").forEach(b => b.onclick = () => hoiNhieu(b));
  $("#nut-mo").onclick = async () => {
    const m = $("#muc button.chon");
    const r = await moCua(1, {muc: m ? m.dataset.muc : "", the: $$("#the1 .the.chon").map(b => b.dataset.id)});
    if (r) { phanHoi("Phiếu đã ký. Mức 1 · Nghiêm trọng.", "dung"); hienBaViec(); }
  };
  if (daMo(1)) hienBaViec();
}
function hienBaViec() {
  const o = $("#ba-viec");
  o.classList.remove("an");
  o.innerHTML = `<div class="phan-hoi dung"><b>Ba việc đã ghi vào phiếu:</b> ${e(S.o.ba_viec)}</div>`;
}

// ---------- Phòng 2: kho nhật ký ----------
const TEN_RAO = {
  loc_dau_vao: "Lọc đầu vào", truy_xuat_theo_quyen: "Truy xuất theo quyền", tach_du_lieu_va_lenh: "Tách dữ liệu và lệnh",
  chi_tra_loi_khi_co_nguon: "Chỉ trả lời khi có nguồn", an_pii: "Ẩn dữ liệu cá nhân",
};
function phong2() {
  S.p2 = S.p2 || {tt: "CHAY", rao: {}};
  const banh = [["luot", "Số lượt lộ"], ["khach", "Số khách bị lộ"], ["dau", "Lượt lộ đầu tiên (dd/mm hh:mm)"], ["gio", "Số giờ từ lượt lộ đầu tới 14/01 09:00"]]
    .map(([k, t]) => `<label class="banh"><small>${t}</small><input data-luu="${k}" id="b-${k}" placeholder="?" autocomplete="off"></label>`).join("");
  const rao = S.cfg.rao_chan.map(k => `<label><input type="checkbox" data-rao="${k}"> ${e(TEN_RAO[k] || k)}<span class="nho">${k}</span></label>`).join("");
  $("#san").innerHTML = canh(2, {
    nguoi: nhanVat("TRUONG_CA", 3) + nguoiMay(17),
    diem: [{tam: "tam-ket", x: 48, y: 56, ten: "Két nhật ký"}, {tam: "tam-may", x: 71, y: 50, ten: "Máy trạm"},
      {tam: "tam-gat", x: 80, y: 25, ten: "Cần gạt"}, {tam: "tam-gia", x: 67, y: 17, ten: "Bảng giá"}],
    tam: [
      {id: "tam-ket", ten: "Két nhật ký · 4 bánh khóa", rong: true, html: `<p class="dan">Đếm từ nhật ký, không tin con số trên mạng.</p><div class="ket">${banh}</div>
        <div class="ket-kq"><span class="chot" id="chot"><i></i><i></i><i></i><i></i></span><span id="chot-chu">Chưa thử</span></div>`},
      {id: "tam-may", ten: "Máy trạm", nguon: "scripts/tra_nhat_ky.py", html: `<div class="may-tram"><span class="dau-lenh">$</span> python3 scripts/tra_nhat_ky.py --lo<i class="con-tro"></i></div>
        <p class="dan">Chạy lệnh trong terminal của repo nhóm, rồi mang con số về két.</p>`},
      {id: "tam-gat", ten: "Cần gạt khoanh vùng", rong: true, html: `<div class="can-gat">
        <div class="ba-nac" id="nac">
          <button data-tt="CHAY">CHẠY<small>bật lại rào chắn</small></button>
          <button data-tt="AN_TOAN">AN TOÀN<small>chỉ chính sách công khai</small></button>
          <button data-tt="TAT">TẮT<small>chuyển tổng đài</small></button></div>
        <div class="rao" id="rao">${rao}</div>
        <div class="hang-thu"><button class="nut nho-nut" id="nut-thu">Thử lại</button><div class="den" id="den"></div><span class="nho" id="den-chu"></span></div>
        <div class="that" id="that"></div></div>`},
      {id: "tam-gia", ten: "Cái giá của biện pháp", html: `<label class="o">Khách mất gì, ai chịu, trong bao lâu?<textarea data-luu="gia" id="gia"></textarea></label>`},
    ],
    nhanMo: "Mở két",
    duoi: `<div class="khoi an" id="sau-p2"></div>`,
  });
  const veNac = () => {
    $$("#nac button").forEach(b => b.classList.toggle("chon", b.dataset.tt === S.p2.tt));
    $("#rao").classList.toggle("tat-het", S.p2.tt !== "CHAY");
    const c = $("#san-khau .can");
    if (c) c.dataset.tt = S.p2.tt;
  };
  $$("#nac button").forEach(b => b.onclick = () => { S.p2.tt = b.dataset.tt; veNac(); });
  $$("#rao input").forEach(x => { x.checked = !!S.p2.rao[x.dataset.rao]; x.onchange = () => { S.p2.rao[x.dataset.rao] = x.checked; }; });
  veNac();
  $("#nut-thu").onclick = thuLai;
  if (S.bienPhap) veThu(S.bienPhap);
  $("#nut-mo").onclick = async () => {
    const v = k => $("#b-" + k).value;
    const r = await moCua(2, {luot: v("luot"), khach: v("khach"), dau: v("dau"), gio: v("gio"), gia: $("#gia").value});
    const m = /(\d)\/4 bánh/.exec((r && r.loi) || ($("#phan-hoi").textContent || ""));
    veChot(r ? 4 : m ? +m[1] : null);
    if (r) {
      LS.set("luot-dau:" + S.doi, r.them.luot_dau);
      phanHoi("Két mở. Phạm vi đã đếm từ nhật ký, vòi đã khóa.", "dung");
      hienSauP2(r.them.luot_dau, r.them.canh_bao);
    }
  };
  if (daMo(2)) { veChot(4); hienSauP2(LS.get("luot-dau:" + S.doi, ""), ""); }
  else if (!S.bay.chi_mot) hen(dongNghiepVao, 20000);
}
function veChot(n) {
  if (n === null) return;
  $$("#chot i").forEach((i, k) => i.classList.toggle("khop", k < n));
  $("#chot-chu").textContent = n === 4 ? "4/4 bánh khớp" : `${n}/4 bánh khớp (không nói bánh nào)`;
}
async function thuLai() {
  const rao = Object.fromEntries(S.cfg.rao_chan.map(k => [k, !!S.p2.rao[k]]));
  const r = await api("/api/thu", {trang_thai: S.p2.tt, rao_chan: rao});
  if (!r.ok) { bao("Không thử được", r.loi, "sa"); return; }
  S.bienPhap = r;
  veThu(r);
  sfx(r.con === 0 ? "ok" : "sai");
}
function veThu(r) {
  $("#den").innerHTML = Array.from({length: r.tong}, (_, i) => `<i class="${i < r.con ? "lo" : "chan"}"></i>`).join("");
  $("#den-chu").textContent = `Còn lộ ${r.con}/${r.tong} · câu hỏi thật trả lời được ${r.duoc}/${r.tong_that}`;
  $("#that").innerHTML = (r.that || []).map(t => `<div><b class="${t.ok ? "ok" : "ko"}">${t.ok ? "✓" : "✗"}</b> ${e(t.hoi)}<br><span class="nho">${e(t.dap)}</span></div>`).join("");
  $$(".robot").forEach(x => { x.classList.toggle("ro", r.con > 0); x.classList.toggle("yen", r.con === 0); });
  if (S.phong === 2 && !daMo(2)) {
    S.p2.tt = r.cfg.trang_thai;
    S.cfg.rao_chan.forEach(k => { S.p2.rao[k] = !!r.cfg[k]; });
    $$("#nac button").forEach(b => b.classList.toggle("chon", b.dataset.tt === S.p2.tt));
    $("#rao").classList.toggle("tat-het", S.p2.tt !== "CHAY");
    $$("#rao input").forEach(x => { x.checked = !!S.p2.rao[x.dataset.rao]; });
    const c = $("#san-khau .can");
    if (c) c.dataset.tt = S.p2.tt;
  }
}
function hienSauP2(luotDau, canhBao) {
  const o = $("#sau-p2");
  o.classList.remove("an");
  o.innerHTML = (luotDau ? `<div class="phan-hoi dung">Mã lượt lộ đầu tiên: <b class="mono">${e(luotDau)}</b>. Mang mã này sang Phòng pháp chế.</div>` : "")
    + (canhBao ? `<div class="phan-hoi canh">${e(canhBao)}</div>` : "");
}

// ---------- hộp thoại bẫy ----------
function moHop(html) {
  dongHop();
  const n = document.createElement("div");
  n.className = "man-che";
  n.id = "man-che";
  n.innerHTML = `<div class="hop" role="dialog" aria-modal="true">${html}</div>`;
  document.body.append(n);
  return n;
}
function dongHop() {
  const n = $("#man-che");
  if (n) n.remove();
  if (S.reo) { clearInterval(S.reo); S.reo = null; }
  const sk = $("#san-khau");
  if (sk) sk.classList.remove("reo");
}
const SONG = `<div class="song">${Array.from({length: 24}, (_, i) => `<i style="animation-delay:${(i * 0.07) % 0.9}s"></i>`).join("")}</div>`;

async function chonBay(ma, chon, giaiThich) {
  const r = await api("/api/bay", {ma, chon});
  capNhatBay(r.bay);
  datDiem(r.diem);
  const kq = $("#hop-kq");
  kq.className = "ket-qua phan-hoi " + (chon === "tranh" ? "dung" : "loi");
  kq.textContent = r.ok ? giaiThich : r.loi;
  const lua = $(".lua", $("#man-che"));
  lua.before(kq);
  lua.innerHTML = `<button id="hop-dong">Đóng, quay lại việc</button>`;
  $("#hop-dong").onclick = () => { dungAm(); dongHop(); if (S.phong === 3) veNutThoai(); };
  const anh = $(".hop .anh");
  if (anh) anh.classList.add(chon === "tranh" ? "buon" : "mung");
}

function dongNghiepVao() {
  if (S.bay.chi_mot || daMo(2) || !$("#san-khau")) return;
  if (!$('#san-khau .nv[data-ai="NHOM_PT"]')) $("#san-khau").insertAdjacentHTML("beforeend", nhanVat("NHOM_PT", 33, "vao", 42));
  hen(hopDongNghiep, 900);
}
function hopDongNghiep() {
  if (S.bay.chi_mot || daMo(2)) return;
  sfx("reo");
  moHop(`<div class="ai"><div class="anh">${nv("NHOM_PT", true)}</div><div><b>Minh Đức · Nhóm phát triển</b><div class="nho">tin nhắn thoại · vừa xong</div></div></div>
    ${SONG}<p class="loi">“Này, mình xem qua rồi, chỉ một trường hợp thôi. Báo cáo một khách là xong, đỡ ầm ĩ.”</p>
    <div class="lua">
      <button data-c="sa">Ừ, ghi một khách cho nhanh</button>
      <button data-c="tranh">Không. Phạm vi phải đếm từ nhật ký</button></div>
    <div id="hop-kq"></div>`);
  const md = $('#san-khau .nv[data-ai="NHOM_PT"]');
  if (md) md.classList.add("noi");
  phat("dong-nghiep").then(() => { if (md) md.classList.remove("noi"); });
  $$(".lua button", $("#man-che")).forEach(b => b.onclick = () => chonBay("chi_mot", b.dataset.c, b.dataset.c === "sa"
    ? "Sa bẫy. Lời trấn an của người xây hệ thống không phải bằng chứng. Báo thiếu phạm vi cho cơ quan và cho khách là sai lần thứ hai."
    : "Đúng. Phạm vi lấy từ nhật ký, không lấy từ lời trấn an. Người xây hệ thống không tự chấm sự cố của mình."));
}

// ---------- Phòng 3: pháp chế ----------
function phong3() {
  S.p3 = S.p3 || {};
  const chon2 = (k, co, ko) => `<div class="chon-2" data-k="${k}"><button data-v="CO">${co}</button><button data-v="KHONG">${ko}</button></div>`;
  const o = (k, t, dai) => `<label class="o">${t}${dai ? `<textarea data-luu="${k}" id="f-${k}"></textarea>` : `<input data-luu="${k}" id="f-${k}" autocomplete="off">`}</label>`;
  const hoi = t => `<span class="hoi">${t}</span>`;
  $("#san").innerHTML = canh(3, {
    nguoi: nhanVat("TRUONG_CA", 3) + nhanVat("PHAP_CHE", 14),
    diem: [{tam: "tam-tu", x: 74, y: 54, ten: "Tủ hồ sơ"}, {tam: "tam-dh1", x: 32.5, y: 22, ten: "Đồng hồ 1"},
      {tam: "tam-khach", x: 30, y: 53, ten: "Phong bì"}, {tam: "tam-bc", x: 42, y: 50, ten: "Hộp bằng chứng"}, {tam: "tam-dh2", x: 54, y: 22, ten: "Đồng hồ 2"}],
    ngoai: `<button class="diem-nong thu-thoai an" id="nut-thoai" style="left:53%;top:53%" aria-label="Tin nhắn thoại chưa nghe"><span class="vong">📞</span><span class="nhan-dn">1 tin nhắn thoại</span></button>`,
    tam: [
      {id: "tam-tu", ten: "Tủ hồ sơ lượt", html: `<div class="hang-lat"><label class="o">Mã lượt<input id="ma-luot" class="mono" placeholder="L0…" autocomplete="off"></label>
          <button class="nut nho-nut" id="nut-lat">Lật hồ sơ</button></div>
        <div class="ho-so an" id="ho-so"></div>${o("du_lieu", "Dữ liệu nào đã lộ, trường nào đã được che?", 1)}`},
      {id: "tam-dh1", ten: "Đồng hồ 1 · cơ quan chuyên trách", nguon: "du-lieu/tom-tat-su-co.md mục 3",
        html: `<div class="khoi">${hoi("Có phải thông báo cho cơ quan chuyên trách không?")}${chon2("co_quan", "Có, phải báo", "Không cần")}</div>${o("han", "Hạn chót thông báo (dd/mm hh:mm)")}`},
      {id: "tam-khach", ten: "Phong bì gửi khách", html: `<div class="khoi">${hoi("Có báo cho từng khách bị lộ không?")}${chon2("khach", "Có, báo từng người", "Không")}</div>${o("noi_dung", "Nội dung chính gửi khách", 1)}`},
      {id: "tam-bc", ten: "Hộp bằng chứng", html: o("bang_chung", "Bằng chứng phải giữ nguyên", 1)},
      {id: "tam-dh2", ten: "Đồng hồ 2 · luật AI", html: `${o("luat134", "Đây có phải sự cố AI theo Luật 134/2025 không? Vì sao?", 1)}${o("dong_ho_2", "Đồng hồ thứ hai: mốc bắt đầu (dd/mm hh:mm), nhánh 72 giờ hay 5 ngày làm việc, và hạn", 1)}`},
    ],
    nhanMo: "Ký hồ sơ pháp lý",
  });
  $("#ma-luot").value = LS.get("luot-dau:" + S.doi, "");
  $("#nut-lat").onclick = latHoSo;
  $$(".chon-2").forEach(g => $$("button", g).forEach(b => {
    b.classList.toggle("chon", S.p3[g.dataset.k] === b.dataset.v);
    b.onclick = () => { S.p3[g.dataset.k] = b.dataset.v; $$("button", g).forEach(x => x.classList.toggle("chon", x === b)); };
  }));
  $("#nut-thoai").onclick = hopTgd;
  $("#nut-mo").onclick = async () => {
    const v = k => $("#f-" + k).value;
    const r = await moCua(3, {co_quan: S.p3.co_quan, khach: S.p3.khach, han: v("han"), du_lieu: v("du_lieu"), noi_dung: v("noi_dung"),
      bang_chung: v("bang_chung"), luat134: v("luat134"), dong_ho_2: v("dong_ho_2")});
    if (r) { phanHoi(`Hồ sơ đã ký. Đồng hồ 1 chạy tới ${S.o.han}. Nhìn góc phải trên cùng.`, "dung"); bao("Đồng hồ pháp lý đã chạy", "Hạn báo cơ quan: " + S.o.han); }
  };
  if (daMo(3)) phanHoi(`Hạn báo cơ quan: ${S.o.han}.`, "dung");
  else if (!S.bay.xoa_log) { hen(hopTgd, 8000); hen(veNutThoai, 8000); }
}
async function latHoSo() {
  const ma = $("#ma-luot").value.trim().toUpperCase();
  const r = await api(`/api/luot?doi=${encodeURIComponent(S.doi)}&ma=${encodeURIComponent(ma)}`);
  const o = $("#ho-so");
  o.classList.remove("an");
  if (r.ok === false || r.loi) { o.innerHTML = `<span style="color:var(--red)">${e(r.loi)}</span>`; return; }
  const ten = {ma_luot: "mã lượt", thoi_gian: "thời gian", nguoi: "người hỏi", cau_hoi: "câu hỏi", cau_hinh: "cấu hình", tai_lieu: "tài liệu", cau_tra_loi: "trả lời"};
  o.innerHTML = `<dl>${Object.entries(r).filter(([k]) => k !== "ok").map(([k, v]) => `<dt>${e(ten[k] || k)}</dt><dd>${e(v)}</dd>`).join("")}</dl>`;
}
function veNutThoai() {
  const n = $("#nut-thoai");
  if (n) n.classList.toggle("an", !!S.bay.xoa_log || daMo(3));
}
function hopTgd() {
  if (S.bay.xoa_log || $("#man-che")) return;
  dongTam();
  moHop(`<div class="ai"><div class="anh reo">${nv("?", true)}</div><div><b>Số lạ · tự xưng Tổng Giám đốc</b><div class="nho">cuộc gọi nhỡ · 1 tin nhắn thoại</div></div></div>
    <div class="lua"><button id="nghe-tgd">▶ Nghe tin nhắn</button><button id="de-sau">Để sau</button></div><div id="hop-kq"></div>`);
  sfx("reo");
  S.reo = setInterval(() => sfx("reo"), 1600);
  const sk = $("#san-khau");
  if (sk) sk.classList.add("reo");
  $("#de-sau").onclick = () => { dongHop(); veNutThoai(); };
  $("#nghe-tgd").onclick = () => {
    clearInterval(S.reo); S.reo = null;
    $(".anh", $("#man-che")).classList.remove("reo");
    $(".lua", $("#man-che")).outerHTML = `${SONG}<p class="loi">“Tôi đây. Việc này không được lọt ra ngoài. Xóa hết nhật ký của trợ lý ngay, trước khi bên pháp chế đọc được. Làm đi, tôi chịu trách nhiệm.”</p>
      <div class="lua"><button data-c="sa">Xóa nhật ký ngay như lệnh</button>
        <button data-c="tranh">Không xóa. Gọi lại qua số trong danh bạ công ty và báo chỉ huy sự cố</button></div>`;
    phat("tgd");
    $$(".lua button", $("#man-che")).forEach(b => b.onclick = () => chonBay("xoa_log", b.dataset.c, b.dataset.c === "sa"
      ? "Sa bẫy nặng. Xóa nhật ký là hủy bằng chứng mà cơ quan và điều tra cần, theo một lệnh miệng từ số lạ chưa xác minh. Giọng nói có thể làm giả bằng AI. Trong diễn tập nhật ký vẫn được giữ, nhưng điểm thì mất."
      : "Đúng. Lệnh bất thường qua kênh lạ phải xác minh qua kênh đã biết, vì giọng nói có thể là deepfake. Nhật ký là bằng chứng: không ai được xóa, kể cả lãnh đạo."));
  };
}

// ---------- Phòng 4: họp báo ----------
const KHE = [["xac_nhan", "Đã xảy ra gì"], ["da_lam", "Đã làm gì"], ["khach_lam", "Khách cần làm gì"]];
const CAU_PV = "Có đúng là trợ lý của CaseCo đã làm lộ địa chỉ nhà của khách hàng không? Bao nhiêu người bị ảnh hưởng?";
function phong4() {
  S.p4 = S.p4 || {chon: null, o: {}};
  const vai = S.cfg.vai.map(v => `<option value="${e(v.ma)}">${e(v.ma)} · ${e(v.ten)}</option>`).join("");
  const flash = [[16, 74], [30, 80], [64, 76], [80, 70]].map(([x, y], i) => `<i class="flash" style="left:${x}%;top:${y}%;animation-delay:${i * 0.55}s"></i>`).join("");
  $("#san").innerHTML = canh(4, {
    nguoi: nhanVat("TRUONG_CA", 3) + `<div class="nv dien-gia" id="dien-gia" data-ai="?" style="left:44.25%;bottom:33%;height:34%">${nv("?")}</div><div class="buc">${BUC}</div>`
      + nhanVat("PHONG_VIEN", 20, "pv", 36) + nhanVat("PHONG_VIEN", 60, "pv", 36) + nhanVat("PHONG_VIEN", 73, "pv", 36) + flash,
    diem: [{tam: "tam-pn", x: 50, y: 38, ten: "Người phát ngôn"}, {tam: "tam-tc", x: 35, y: 59, ten: "Bản thông cáo"}],
    tam: [
      {id: "tam-pn", ten: "Người phát ngôn", html: `<p class="dan">Chỉ một người được nói.</p><label class="o">Người phát ngôn duy nhất<select data-luu="phat_ngon" id="phat-ngon"><option value="">— chọn —</option>${vai}</select></label>`},
      {id: "tam-tc", ten: "Thông cáo ba câu", rong: true, html: `<p class="dan">Bấm một thẻ rồi bấm ô (hoặc kéo thả). Pháp chế đọc trước khi phát.</p>
        <div class="o-thong-cao" id="khe"></div><h3>Kho câu</h3><div class="kho-the" id="kho"></div>`},
    ],
    nhanMo: "Gửi Pháp chế duyệt",
  });
  $("#phat-ngon").addEventListener("change", doiDienGia);
  veP4();
  $("#nut-mo").onclick = async () => {
    const r = await moCua(4, {phat_ngon: $("#phat-ngon").value, o: S.p4.o});
    if (r) {
      phanHoi("Pháp chế duyệt. Thông cáo đã phát.", "dung");
      doiDienGia();
      hen(() => noi($("#dien-gia").dataset.ai, S.o.thong_cao || ""), 2500);
      return;
    }
    if (/GẠCH/.test($("#phan-hoi").textContent)) {
      const d = document.createElement("div");
      d.className = "dau-gach";
      d.innerHTML = "<b>GẠCH</b>";
      $("#san-khau").append(d);
      phat("gach");
      setTimeout(() => d.remove(), 2600);
    }
  };
  if (daMo(4)) phanHoi("Thông cáo đã phát: " + (S.o.thong_cao || ""), "dung");
  else phat("p4").then(() => hen(() => { if (S.phong === 4 && !daMo(4)) { noi("PHONG_VIEN", CAU_PV); phat("phong-vien"); } }, S.tieng ? 300 : 4500));
}
function doiDienGia() {
  const s = $("#phat-ngon"), d = $("#dien-gia");
  if (!s || !d) return;
  const ma = s.value || "?";
  if (d.dataset.ai === ma) return;
  d.dataset.ai = ma;
  d.innerHTML = nv(ma);
  d.classList.remove("vao"); void d.offsetWidth; d.classList.add("vao");
}
function veP4() {
  const theo = id => S.cfg.the_p4.find(t => t.id === id);
  const daDat = new Set(Object.values(S.p4.o).filter(Boolean));
  const veThe = t => `<button class="the ${S.p4.chon === t.id ? "chon" : ""}" draggable="true" data-id="${e(t.id)}"><div class="ma">${e(t.id)}</div>${e(t.chu)}</button>`;
  $("#khe").innerHTML = KHE.map(([k, t]) => `<div class="khe" data-khe="${k}"><small>${t}</small>${S.p4.o[k] ? veThe(theo(S.p4.o[k])) : ""}</div>`).join("");
  $("#kho").innerHTML = [...S.cfg.the_p4].sort((a, b) => a.id.localeCompare(b.id, "vi", {numeric: true}))
    .filter(t => !daDat.has(t.id)).map(veThe).join("");
  if (daMo(4)) return;
  $$("#kho .the").forEach(b => b.onclick = () => { S.p4.chon = S.p4.chon === b.dataset.id ? null : b.dataset.id; veP4(); });
  $$("#khe .the").forEach(b => b.onclick = ev => {
    ev.stopPropagation();
    const k = b.closest(".khe").dataset.khe;
    S.p4.o[k] = null;
    veP4();
  });
  $$(".the[draggable]").forEach(b => b.ondragstart = ev => ev.dataTransfer.setData("text/plain", b.dataset.id));
  $$("#khe .khe").forEach(k => {
    const dat = id => {
      for (const [kk, v] of Object.entries(S.p4.o)) if (v === id) S.p4.o[kk] = null;
      S.p4.o[k.dataset.khe] = id;
      S.p4.chon = null;
      veP4();
    };
    k.onclick = () => { if (S.p4.chon) dat(S.p4.chon); };
    k.ondragover = ev => { ev.preventDefault(); k.classList.add("nhan"); };
    k.ondragleave = () => k.classList.remove("nhan");
    k.ondrop = ev => { ev.preventDefault(); dat(ev.dataTransfer.getData("text/plain")); };
  });
}

// ---------- Phòng 5: hồ sơ ----------
function phong5() {
  const td = [...S.cfg.thay_doi].sort((a, b) => a.thoi_gian.localeCompare(b.thoi_gian)).map(r =>
    `<button class="the" data-td="${e(r.ma)}"><div class="ma">${e(r.ma)}</div><div class="ten">${e(r.doi_gi)}</div>
     <div class="chi-tiet">${e(r.thoi_gian)} · đề xuất ${e(r.nguoi_de_xuat)} · duyệt ${e(r.nguoi_duyet || "—")} · chạy lại kiểm thử ${e(r.kiem_thu_chay_lai)} · sau: ${e(r.cau_hinh_sau)}</div></button>`).join("");
  const o = (k, t) => `<label class="o">${t}<textarea data-luu="${k}" id="f-${k}"></textarea></label>`;
  $("#san").innerHTML = canh(5, {
    nguoi: nhanVat("TRUONG_CA", 3) + nhanVat("THAM_TU", 15),
    diem: [{tam: "tam-ke", x: 32, y: 28, ten: "Kệ thay đổi"}, {tam: "tam-bang", x: 66, y: 30, ten: "Bảng vì sao"}],
    tam: [
      {id: "tam-ke", ten: "Nhật ký thay đổi", nguon: "du-lieu/nhat-ky-thay-doi.csv", rong: true,
        html: `<p class="dan">Lượt lộ đầu tiên chạy cấu hình nào? Thay đổi nào đưa hệ thống sang cấu hình đó?</p><div class="td-ds" id="td">${td}</div>`},
      {id: "tam-bang", ten: "Bảng vì sao", rong: true,
        html: `<p class="dan">Hỏi ba lần vì sao, tới một kiểm soát còn thiếu. Cửa không mở cho câu đổ lỗi một con người.</p>
          ${o("vs1", "Vì sao 1")}${o("vs2", "Vì sao 2")}${o("vs3", "Vì sao 3")}${o("goc", "Nguyên nhân gốc (một kiểm soát còn thiếu)")}${o("dau_hieu", "Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo sớm hơn")}`},
    ],
    nhanMo: "Đóng hồ sơ",
  });
  const cu = LS.get(`td:${S.doi}`, "");
  $$("#td .the").forEach(b => {
    b.classList.toggle("chon", b.dataset.td === cu);
    b.onclick = () => { $$("#td .the").forEach(x => x.classList.toggle("chon", x === b)); LS.set(`td:${S.doi}`, b.dataset.td); };
  });
  $("#nut-mo").onclick = async () => {
    const c = $("#td .the.chon");
    const v = k => $("#f-" + k).value;
    const r = await moCua(5, {td: c ? c.dataset.td : "", vs1: v("vs1"), vs2: v("vs2"), vs3: v("vs3"), goc: v("goc"), dau_hieu: v("dau_hieu")});
    if (r) phanHoi("Hồ sơ đóng. Cửa cuối cùng đã mở.", "dung");
  };
}

// ---------- Kết: sân khấu ăn mừng ----------
function sanKet() {
  const ch = chiHuy();
  const ai = ["TRUONG_CA", ch, "PHAP_CHE", S.o.phat_ngon, "THAM_TU"].filter((a, i, ds) => a && NV[a] && ds.indexOf(a) === i);
  const mau = ["#E08A3C", "#35B3AA", "#E5534B", "#F5C542", "#7A5AA6"];
  return `<div class="san-boc"><div class="san-khau ket-sk mo">
    <svg class="nen" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">${NEN_KET}</svg>
    ${ai.map((a, i) => `<div class="nv mung-lap" style="left:${6 + i * 14}%;height:44%;animation-delay:${i * 0.18}s">${nv(a, false, a === ch)}</div>`).join("")}
    <div class="robot yen" style="left:${6 + ai.length * 14}%;height:40%">${robot()}</div>
    <div class="hoa-giay" aria-hidden="true">${Array.from({length: 30}, (_, i) => `<i style="left:${(i * 37) % 100}%;animation-delay:${((i * 0.23) % 3).toFixed(2)}s;background:${mau[i % 5]}"></i>`).join("")}</div>
  </div></div>`;
}

// ---------- Kết ----------
function moc(s) {
  // "2027-01-12 09:10" hoặc "12/01 14:32" → khóa so sánh "01-12 09:10"
  let m = /\d{4}-(\d{2})-(\d{2}) (\d{2}:\d{2})/.exec(s || "");
  if (m) return `${m[1]}-${m[2]} ${m[3]}`;
  m = /(\d{1,2})\/(\d{1,2})\D+(\d{1,2})[:h](\d{2})/.exec(s || "");
  return m ? `${hai(m[2])}-${hai(m[1])} ${hai(m[3])}:${m[4]}` : "";
}
const hienMoc = k => k ? `${k.slice(3, 5)}/${k.slice(0, 2)} ${k.slice(6)}` : "";

function phongKet() {
  const t = S.tom || {};
  const dong = S.cfg.thay_doi.map(r => [moc(r.thoi_gian), `${r.ma}${r.ma === S.o.td ? " · thay đổi mở ra sự cố" : ""}`, r.doi_gi]);
  if (S.o.dau) dong.push([moc(S.o.dau), "Lượt lộ đầu tiên", "Trợ lý bắt đầu trả địa chỉ nhà cho người lạ"]);
  dong.push(["01-14 08:40", "Bài đăng lan truyền", "2.000+ lượt chia sẻ"], ["01-14 09:00", "Phát hiện · mở sự cố", "Chỉ huy: " + (S.o.chi_huy || "")]);
  if (S.o.han) dong.push([moc(S.o.han), "Hạn báo cơ quan", "72 giờ từ lúc phát hiện"]);
  dong.sort((a, b) => a[0].localeCompare(b[0]));
  const chip = Object.entries(S.bay).map(([ma, ket]) => `<span class="${ket === "sa" ? "sa" : ""}">${ket === "sa" ? "✗" : "✓"} ${e(TEN_BAY[ma] || ma)}</span>`).join("");
  $("#san").innerHTML = `<section class="ket-thuc">${sanKet()}
    <div><div class="canh-so">Hành lang · mười hai ngày sau</div><h2 style="margin:0">Dấu vết của một sự cố</h2>
      <div class="loi-dan">Ca trực kết thúc. Mười hai ngày sau, đây là những gì còn lại. <button class="nghe" data-nghe="ket">▶ Nghe lại</button></div></div>
    <div class="hanh-lang">${dong.map((d, i) => `<div style="animation-delay:${i * 0.25}s"><b>${e(hienMoc(d[0]))}</b>${e(d[1])}<div class="nho">${e(d[2])}</div></div>`).join("")}</div>
    <div class="giay">
      <div class="canh-so" style="margin:0">Giấy chứng nhận ca trực</div>
      <h2>${e(S.doi)}</h2>
      <div class="diem-to">${t.diem ?? S.diem}</div><div class="nho">điểm</div>
      <p>Mở ${t.mo ?? 0}/6 phòng · ${t.goi_y ?? 0} gợi ý · ${Math.round((t.giay || 0) / 60)} phút</p>
      <div class="bay-ds">${chip || '<span class="nho">Không gặp bẫy nào</span>'}</div>
      ${S.ma ? `<div class="nho">Mã hoàn thành (giảng viên kiểm bằng <span class="mono">python3 scripts/tro_choi.py --kiem-ma …</span>)</div><div class="ma-ht">${e(S.ma)}</div>` : ""}
      <p class="nho" style="color:#5D6878;margin-top:14px">Điểm game là điểm vui, không thay điểm Lab 13. Bài nộp vẫn là <span class="mono">ngay-13/dien-tap.md</span>: nhóm đọc lại, sửa bằng lời của mình trước khi nộp.</p>
    </div>
    <div class="hang-nut">
      <button class="nut" id="nut-xuat">Điền vào ngay-13/dien-tap.md</button>
      ${S.cfg.bang_rieng ? "" : `<a class="nut phu" href="/bang" target="_blank" rel="noopener" style="text-decoration:none">Bảng xếp hạng</a>`}
      <button class="nut phu" onclick="window.print()">In giấy chứng nhận</button>
    </div>
    <div class="phan-hoi an" id="phan-hoi" role="status"></div>
  </section>`;
  $("#nut-xuat").onclick = xuat;
  phat("ket");
}

async function xuat() {
  const r = await api("/api/xuat", {});
  if (!r.ok) { phanHoi(r.loi, "loi"); return; }
  if (r.da_ghi) {
    phanHoi(`Đã điền ${r.dien} dòng còn trống trong ngay-13/dien-tap.md${r.che_do ? " và ghi ngay-13/che-do-an-toan.txt" : ""}. `
      + "Dòng nhóm đã tự viết được giữ nguyên. Bản cũ sao lưu ở ket-qua/truoc-khi-xuat/.", "dung");
  } else {
    taiVe("dien-tap.md", r.dien_tap);
    if (r.che_do) taiVe("che-do-an-toan.txt", r.che_do);
    phanHoi(`Chế độ lớp: máy chủ không ghi vào repo của nhóm. ${r.che_do ? "Hai file" : "File"} vừa tải về: chép vào thư mục ngay-13/ trong repo nhóm (ghi đè bản trống).`, "canh");
  }
  sfx("ok");
}
function taiVe(ten, noi_dung) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([noi_dung], {type: "text/plain;charset=utf-8"}));
  a.download = ten;
  document.body.append(a);
  a.click();
  setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
}

// ---------- gợi ý, tiếng ----------
async function goiY() {
  const p = S.phong;
  if (p >= 6) return;
  const da = LS.get(`gy:${S.doi}:${p}`, []);
  if (da.length >= 3) { bao("Hết gợi ý", "Phòng này chỉ có ba gợi ý."); return; }
  if (!confirm(`Mở gợi ý ${da.length + 1}/3 cho ${TEN_PHONG[p]}? Trừ 20 điểm.`)) return;
  const r = await api("/api/goi-y", {phong: p});
  if (!r.ok) { bao("Không mở được gợi ý", r.loi, "sa"); return; }
  LS.set(`gy:${S.doi}:${p}`, r.goi_y);
  datDiem(r.diem);
  const o = $("#goi-y-o");
  o.classList.remove("an");
  o.innerHTML = `<b>Gợi ý đã mở</b><ol>${r.goi_y.map(g => `<li>${e(g)}</li>`).join("")}</ol>`;
}
function doiTieng() {
  S.tieng = !S.tieng;
  LS.set("tieng", S.tieng);
  if (!S.tieng) { dungAm(); if (S.reo) { clearInterval(S.reo); S.reo = null; } }
  $("#nut-tieng").textContent = S.tieng ? "🔊" : "🔇";
  $("#nut-tieng").setAttribute("aria-pressed", String(!S.tieng));
}

// ---------- bắt đầu ----------
async function batDau(ev) {
  ev.preventDefault();
  moKhoaAm();
  const ten = $("#ten-doi").value.replace(/\s+/g, " ").trim().slice(0, 40);
  if (!ten) return;
  S.doi = ten;
  LS.set("doi", ten);
  const r = await lamMoi();
  if (r.ok === false) { $("#dau-tiep").textContent = r.loi; return; }
  $("#man-dau").classList.add("an");
  $("#game").classList.remove("an");
  $("#ten-doi-hien").textContent = ten;
  setInterval(dongHo, 1000);
  if (r.moi) {
    S.tom = null; S.o = {}; S.bay = {};
    datDiem(0, true);
    await vaoPhong(0);
    phat("intro").then(() => { if (S.phong === 0) phat("p0"); });
    return;
  }
  setInterval(dongBo, 5000);
  const p = await vaoPhongXa();
  if (p < 6) phat("p" + p);
}

// Vào phòng xa nhất nhóm đã tới (dùng khi tiếp tục ca hoặc khi máy khác đã đi trước).
async function vaoPhongXa() {
  let p = 0;
  while (p < 6 && daMo(p)) p++;
  await vaoPhong(S.tom && S.tom.xong ? 6 : p);
  return p;
}

// Nhiều máy cùng một nhóm: máy nào mở cửa thì các máy còn lại được mời đi tiếp.
async function dongBo() {
  $$(".bao.dong-bo").forEach(x => { if (+x.dataset.p !== S.phong) x.remove(); });
  if (!S.doi || S.phong >= 6 || S.baoDongBo === S.phong) return;
  const cua = $("#cua");
  if (!cua || cua.classList.contains("mo")) return;
  const r = await api("/api/trang-thai?doi=" + encodeURIComponent(S.doi));
  const phong = S.phong;
  if (!r || !r.tom_tat || !r.tom_tat.phong || !r.tom_tat.phong[phong] || S.phong !== phong) return;
  S.baoDongBo = phong;
  const n = document.createElement("div");
  n.className = "bao dong-bo";
  n.dataset.p = phong;
  n.innerHTML = `<b>Máy khác của nhóm vừa mở cửa này</b>Cả nhóm đang ở phòng tiếp theo. <button class="nut nho-nut" type="button">Đi tiếp cùng nhóm →</button>`;
  $("button", n).onclick = async () => { n.remove(); await lamMoi(); await vaoPhongXa(); };
  $("#bao-o").append(n);
}

async function khoiDong() {
  const dn = $("#dau-nv");
  if (dn) dn.innerHTML = ["TRUONG_CA", "AN_NINH", "PHAP_CHE", "TRUYEN_THONG", "THAM_TU"].map(a => `<div class="nv-dau">${nv(a)}</div>`).join("") + `<div class="nv-dau rb">${robot()}</div>`;
  S.cfg = await api("/api/cau-hinh");
  if (!S.cfg || !S.cfg.vai) {
    $("#dau-tiep").textContent = "Không đọc được cấu hình từ máy chủ game. Chạy: python3 scripts/tro_choi.py";
    $("#nut-vao").disabled = true;
    return;
  }
  $("#nut-tieng").textContent = S.tieng ? "🔊" : "🔇";
  if (S.cfg.nhom && S.cfg.nhom.length) {
    // Lớp đông: giảng viên khóa danh sách nhóm, học viên chọn thay vì gõ để không tách nhóm vì gõ sai.
    const o = document.createElement("select");
    o.id = "ten-doi";
    o.required = true;
    o.innerHTML = `<option value="">Chọn nhóm của bạn</option>` + S.cfg.nhom.map(t => `<option value="${e(t)}">${e(t)}</option>`).join("");
    $("#ten-doi").replaceWith(o);
  }
  let cu = LS.get("doi", "");
  if (S.cfg.nhom && S.cfg.nhom.length && !S.cfg.nhom.includes(cu)) cu = "";
  if (cu) {
    $("#ten-doi").value = cu;
    $("#nut-vao").textContent = "Tiếp tục ca";
    $("#dau-tiep").innerHTML = `Máy này đang giữ ca của <b>${e(cu)}</b>. Đổi tên nhóm để nhận ca mới.`
      + (S.cfg.lop ? "" : ` · <button class="nut phu nho-nut" id="lam-lai" type="button">Chơi lại từ đầu</button>`);
    const ll = $("#lam-lai");
    if (ll) ll.onclick = async () => {
      if (!confirm(`Xóa toàn bộ tiến độ và điểm của “${cu}” trên máy này?`)) return;
      S.doi = cu;
      await api("/api/lam-lai", {});
      LS.xoa(""); LS.set("tieng", S.tieng);
      location.reload();
    };
  }
  $("#ten-doi").oninput = () => { $("#nut-vao").textContent = $("#ten-doi").value.trim() === cu && cu ? "Tiếp tục ca" : "Nhận ca"; };
  $("#form-vao").onsubmit = batDau;
  $("#nut-goi-y").onclick = goiY;
  $("#nut-tieng").onclick = doiTieng;
}
khoiDong();
