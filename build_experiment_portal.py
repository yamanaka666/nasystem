# build_experiment_portal.py
import json
import os
import expeiment_config as config


def build_portal(output_filename: str = "experiment_portal.html") -> None:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(base_dir, output_filename)

    log_endpoint_url = getattr(config, "LOG_ENDPOINT_URL", "")

    portal_data = {
        "reference_html": config.REFERENCE_THERAPY_HTML,
        # "mid_survey_url": config.MID_SURVEY_URL,
        # "confirm_survey_url": config.CONFIRM_SURVEY_URL,
        "overall_final_survey_url": config.OVERALL_FINAL_SURVEY_URL,
        "scenarios": config.SCENARIOS,
        "groups": config.LATIN_SQUARE_GROUPS,
        "participant_group_map": getattr(config, "PARTICIPANT_GROUP_MAP", {}),
    }

    html_content = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<title>評価実験ポータル</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; font-family: "Hiragino Sans", "Meiryo", sans-serif;
    background: #f1f5f9; color: #1e293b; line-height: 1.65;
  }}
  header {{
    background: #0f172a; color: #fff; padding: 16px 28px;
    display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;
  }}
  header h1 {{ margin: 0; font-size: 18px; }}
  .container {{
    max-width: 900px; margin: 28px auto; padding: 0 20px 60px;
  }}
  .card {{
    background: #fff; border-radius: 12px; padding: 22px 26px;
    margin-bottom: 20px; box-shadow: 0 2px 8px rgba(15, 23, 42, 0.06);
    border: 1px solid #e2e8f0;
    transition: opacity 0.2s, background-color 0.2s;
  }}
  .card.pid-card {{
    border: 2px solid #2563eb;
    background: #f8fafc;
  }}
  .card h2 {{
    margin: 0 0 10px; font-size: 16px; color: #0f172a;
    display: flex; align-items: center; gap: 10px; flex-wrap: wrap;
  }}
  .step-badge {{
    background: #2563eb; color: #fff; font-size: 12px; font-weight: bold;
    padding: 3px 10px; border-radius: 999px;
  }}
  .step-badge.ref {{ background: #0d9488; }}
  .step-badge.final {{ background: #059669; }}
  .case-subtag {{
    font-size: 13px;
    font-weight: bold;
    color: #92400e;
    background: #fef3c7;
    border: 1.5px solid #f59e0b;
    padding: 3px 10px;
    border-radius: 6px;
    letter-spacing: 0.03em;
  }}

  .pid-form-row {{
    display: flex; align-items: center; gap: 12px; margin-top: 12px; flex-wrap: wrap;
  }}
  .pid-input {{
    padding: 10px 14px; font-size: 15px; font-weight: bold;
    border: 2px solid #94a3b8; border-radius: 8px; width: 200px;
    background: #fff; color: #0f172a;
  }}
  .pid-input:focus {{ outline: none; border-color: #2563eb; }}
  .pid-input:disabled {{ background: #e2e8f0; color: #475569; }}
  .pid-submit-btn {{
    padding: 10px 20px; border-radius: 8px; border: none;
    background: #2563eb; color: #fff; font-weight: bold; font-size: 14px; cursor: pointer;
  }}
  .pid-submit-btn:hover {{ background: #1d4ed8; }}
  .pid-reset-btn {{
    padding: 9px 14px; border-radius: 8px; border: 1px solid #cbd5e1;
    background: #fff; color: #475569; font-weight: bold; font-size: 13px; cursor: pointer;
  }}
  .pid-reset-btn:hover {{ background: #f1f5f9; }}
  .pid-status {{ margin-top: 10px; font-size: 13.5px; font-weight: bold; color: #1d4ed8; }}
  .pid-error {{ margin-top: 8px; font-size: 13px; font-weight: bold; color: #dc2626; }}

  .action-row {{
    display: flex; align-items: center; gap: 12px; flex-wrap: wrap; margin-top: 12px;
  }}
  .btn-link {{
    display: inline-block; padding: 10px 18px; border-radius: 8px;
    text-decoration: none; font-weight: bold; font-size: 13.5px;
    background: #2563eb; color: #fff;
  }}
  .btn-link:hover {{ background: #1d4ed8; }}
  .btn-link.teal {{ background: #0d9488; }}
  .btn-link.teal:hover {{ background: #0f766e; }}
  .btn-link.green {{ background: #059669; }}
  .btn-link.green:hover {{ background: #047857; }}

  .complete-btn {{
    padding: 10px 18px; border-radius: 8px; border: none;
    background: #f59e0b; color: #fff; font-weight: bold; font-size: 13.5px; cursor: pointer;
  }}
  .complete-btn:hover {{ background: #d97706; }}
  .complete-btn.completed {{ background: #64748b; cursor: default; }}

  .card.locked {{
    background: #f8fafc; border: 1.5px dashed #cbd5e1; opacity: 0.65;
  }}
  .card.locked .btn-link {{ background: #94a3b8; pointer-events: none; cursor: not-allowed; }}
  .card.locked .complete-btn {{
    background: #cbd5e1; color: #64748b; pointer-events: none; cursor: not-allowed;
  }}
  .lock-notice {{
    display: inline-block; font-size: 12px; font-weight: bold;
    color: #64748b; background: #e2e8f0; padding: 3px 10px;
    border-radius: 6px; margin-bottom: 8px;
  }}

  .card.done {{ background: #f8fafc; border-color: #cbd5e1; }}
  .note {{ font-size: 12.5px; color: #64748b; margin-top: 6px; margin-bottom: 0; }}
  .hidden {{ display: none !important; }}
</style>
</head>
<body>
<header>
  <h1>ナラティブ・セラピー対話＆認知構造可視化 評価実験ポータル</h1>
  <span id="currentParticipantLabel" style="font-size:13px; color:#93c5fd; font-weight:bold;">被験者番号：未入力</span>
</header>

<div class="container">
  <!-- STEP 0: 被験者番号入力 -->
  <div class="card pid-card" id="step-card-0">
    <h2><span class="step-badge">STEP 0</span> 被験者番号の入力</h2>
    <p style="margin:0; font-size:13.5px;">
      実験担当者から案内された<strong>被験者番号</strong>を入力し、「確定して開始」を押してください。
    </p>
    <div class="pid-form-row">
      <input type="text" id="pidInput" class="pid-input" placeholder="例: 1, 2, 3..." onkeydown="if(event.key==='Enter') confirmParticipantId()">
      <button type="button" id="pidSubmitBtn" class="pid-submit-btn" onclick="confirmParticipantId()">確定して開始</button>
      <button type="button" id="pidResetBtn" class="pid-reset-btn hidden" onclick="resetParticipantId()">番号を変更する</button>
    </div>
    <div id="pidError" class="pid-error hidden"></div>
    <div id="pidStatus" class="pid-status hidden"></div>
  </div>

  <!-- STEP 1: サンプル対話 -->
  <div class="card locked" id="step-card-1">
    <div class="lock-notice" id="lock-notice-1">🔒 上の欄に被験者番号を入力して「確定して開始」を押すと開けるようになります</div>
    <h2><span class="step-badge ref">STEP 1</span> ナラティブ・アプローチのサンプル対話（事前確認）</h2>
    <p style="margin:0 0 10px; font-size:13.5px;">
      評価を始める前に、ナラティブ・アプローチにおける対話の基本的な流れ（サンプル対話）をご確認ください。
    </p>
    <div class="action-row">
      <a class="btn-link teal" id="refLink" href="#" target="_blank" rel="noopener noreferrer" onclick="return handleStepLinkClick(1, 'reference')">
        📖 サンプル対話（reference_therapy.html）を開く ↗
      </a>
      <button class="complete-btn" id="complete-btn-1" onclick="completeStep(1, 'reference')">
        ✅ STEP 1 完了（STEP 2 を解放）
      </button>
    </div>
  </div>

  <!-- STEP 2〜4: 観察ケース一覧（動的生成） -->
  <div id="scenarioList"></div>

  <!-- STEP 5: 最終評価アンケート -->
  <div class="card locked" id="step-card-5">
    <div class="lock-notice" id="lock-notice-5">🔒 STEP 4 の完了ボタンを押すと開けるようになります</div>
    <h2><span class="step-badge final">STEP 5</span> 最終的な評価アンケート（全3ケース完了後）</h2>
    <p style="margin:0 0 10px; font-size:13.5px;">
      3つのケースすべての観察および各ケース内の中間・確認アンケートが完了しましたら、最後にシステム全体に関する最終評価アンケートへご回答ください。
    </p>
    <div class="action-row">
      <a class="btn-link green" id="overallFinalLink" href="#" target="_blank" rel="noopener noreferrer" onclick="return handleStepLinkClick(5, 'final_survey')">
        📝 最終的な評価アンケートを開く ↗
      </a>
    </div>
  </div>
</div>

<script>
  const LOG_ENDPOINT_URL = {json.dumps(log_endpoint_url, ensure_ascii=False)};

  const PORTAL_DATA = {json.dumps(portal_data, ensure_ascii=False, indent=2)};

  let currentPid = "";
  let selectedGroup = "A";
  let unlockedStep = 0;

  // 時間計測用の状態
  let stepOpenTimestamps = {{}}; // {{ stepNum: epochMs }}

  function recordEvent(stepNum, caseId, action, durationSec = "") {{
    const entry = {{
      timestamp: new Date().toISOString(),
      participant_id: currentPid || "UNKNOWN",
      group: selectedGroup,
      step: stepNum,
      case_id: caseId || "",
      action: action, // "confirm_pid" | "open_link" | "complete_step"
      duration_sec: durationSec
    }};

    if (LOG_ENDPOINT_URL) {{
      fetch(LOG_ENDPOINT_URL, {{
        method: "POST",
        mode: "no-cors",
        headers: {{ "Content-Type": "text/plain;charset=utf-8" }},
        body: JSON.stringify(entry)
      }}).catch(err => console.warn("ログ送信に失敗しました:", err));
    }}
  }}

  function normalizeDigits(str) {{
    return str.replace(/[０-９]/g, s => String.fromCharCode(s.charCodeAt(0) - 0xFEE0)).trim();
  }}

  function resolveGroupFromPid(rawPid) {{
    const normalized = normalizeDigits(rawPid);
    if (!normalized) return null;

    const upperKey = normalized.toUpperCase();
    if (PORTAL_DATA.participant_group_map && PORTAL_DATA.participant_group_map[upperKey]) {{
      return PORTAL_DATA.participant_group_map[upperKey];
    }}

    const numMatch = normalized.match(/(\\d+)/);
    if (!numMatch) return null;

    const num = parseInt(numMatch[1], 10);
    if (isNaN(num) || num <= 0) return null;

    const groupKeys = Object.keys(PORTAL_DATA.groups);
    const idx = (num - 1) % groupKeys.length;
    return groupKeys[idx];
  }}

  function init() {{
    document.getElementById("refLink").href = PORTAL_DATA.reference_html;
    document.getElementById("overallFinalLink").href = PORTAL_DATA.overall_final_survey_url;

    renderScenarioCards("A");

    const params = new URLSearchParams(window.location.search);
    const qPid = params.get("pid") || params.get("id");
    if (qPid) {{
      document.getElementById("pidInput").value = qPid;
      confirmParticipantId();
    }}
  }}

  function confirmParticipantId() {{
    const inputEl = document.getElementById("pidInput");
    const errEl = document.getElementById("pidError");
    const statusEl = document.getElementById("pidStatus");
    const normalized = normalizeDigits(inputEl.value);

    const groupKey = resolveGroupFromPid(normalized);
    if (!groupKey || !PORTAL_DATA.groups[groupKey]) {{
      errEl.textContent = "有効な被験者番号（1以上の数字を含む番号）を入力してください。";
      errEl.classList.remove("hidden");
      statusEl.classList.add("hidden");
      return;
    }}

    errEl.classList.add("hidden");
    currentPid = normalized;
    selectedGroup = groupKey;
    unlockedStep = 1;
    stepOpenTimestamps = {{}};

    recordEvent(0, "portal", "confirm_pid");

    inputEl.value = currentPid;
    inputEl.disabled = true;
    document.getElementById("pidSubmitBtn").classList.add("hidden");
    document.getElementById("pidResetBtn").classList.remove("hidden");

    statusEl.textContent = `被験者番号「${{currentPid}}」を確認しました。STEP 1 から順にお進みください。`;
    statusEl.classList.remove("hidden");
    document.getElementById("currentParticipantLabel").textContent = `被験者番号：${{currentPid}}`;

    const step1Card = document.getElementById("step-card-1");
    const step1Notice = document.getElementById("lock-notice-1");
    const step1Btn = document.getElementById("complete-btn-1");
    step1Card.classList.remove("locked", "done");
    step1Notice.style.display = "none";
    step1Btn.classList.remove("completed");
    step1Btn.disabled = false;
    step1Btn.textContent = "✅ STEP 1 完了（STEP 2 を解放）";

    const step5Card = document.getElementById("step-card-5");
    const step5Notice = document.getElementById("lock-notice-5");
    step5Card.classList.add("locked");
    step5Notice.style.display = "inline-block";

    renderScenarioCards(groupKey);
  }}

  function resetParticipantId() {{
    if (!confirm("被験者番号を変更すると、現在の進行状況がリセットされます。よろしいですか？")) {{
      return;
    }}
    currentPid = "";
    unlockedStep = 0;
    stepOpenTimestamps = {{}};

    const inputEl = document.getElementById("pidInput");
    inputEl.disabled = false;
    inputEl.value = "";
    inputEl.focus();

    document.getElementById("pidSubmitBtn").classList.remove("hidden");
    document.getElementById("pidResetBtn").classList.add("hidden");
    document.getElementById("pidStatus").classList.add("hidden");
    document.getElementById("pidError").classList.add("hidden");
    document.getElementById("currentParticipantLabel").textContent = "被験者番号：未入力";

    const step1Card = document.getElementById("step-card-1");
    const step1Notice = document.getElementById("lock-notice-1");
    step1Card.classList.add("locked");
    step1Card.classList.remove("done");
    step1Notice.style.display = "inline-block";

    const step5Card = document.getElementById("step-card-5");
    const step5Notice = document.getElementById("lock-notice-5");
    step5Card.classList.add("locked");
    step5Notice.style.display = "inline-block";

    renderScenarioCards("A");
  }}

  function renderScenarioCards(gKey) {{
    const groupObj = PORTAL_DATA.groups[gKey];
    const list = document.getElementById("scenarioList");
    list.innerHTML = "";

    groupObj.order.forEach((scKey, idx) => {{
      const sc = PORTAL_DATA.scenarios[scKey];
      const stepNum = idx + 2;
      const nextStepNum = stepNum + 1;
      const cardId = `step-card-${{stepNum}}`;

      const card = document.createElement("div");
      card.className = "card locked";
      card.id = cardId;
      card.innerHTML = `
        <div class="lock-notice" id="lock-notice-${{stepNum}}">🔒 STEP ${{stepNum - 1}} の完了ボタンを押すと開けるようになります</div>
        <h2>
          <span class="step-badge">STEP ${{stepNum}}</span>
          <span>観察ケース ${{idx + 1}} / 3：${{sc.title}}</span>
          <span class="case-subtag">${{sc.case_id}}</span>
        </h2>
        <p class="note">
          ※ リンク先の画面内で「① 対話のみ閲覧 → 中間アンケート回答」「② 認知構造の閲覧 → 確認アンケート回答」の順に進めてください。<br>
          ※ <strong> アンケート上のケース番号は自動で選択されます </strong>（万が一未選択の場合のみ「${{sc.case_id}}」をお選びください）。
        </p>
        <div class="action-row">
          <a class="btn-link" href="${{sc.entry_html}}" target="_blank" rel="noopener noreferrer" onclick="return handleStepLinkClick(${{stepNum}}, '${{sc.case_id}}')">
            💬 このケースの対話・認知構造画面を開く ↗
          </a>
          <button class="complete-btn" id="complete-btn-${{stepNum}}" onclick="completeStep(${{stepNum}}, '${{sc.case_id}}')">
            ✅ STEP ${{stepNum}} 完了（STEP ${{nextStepNum}} を解放）
          </button>
        </div>
      `;
      list.appendChild(card);
    }});
  }}

  function handleStepLinkClick(stepNum, caseId) {{
    if (unlockedStep === 0) {{
      alert("先に一番上の欄に被験者番号を入力して「確定して開始」を押してください。");
      return false;
    }}
    if (stepNum > unlockedStep) {{
      alert(`先に STEP ${{stepNum - 1}} の作業を終えて完了ボタンを押してください。`);
      return false;
    }}
    // 最初にリンクを開いた時刻を開始時刻として保持
    if (!stepOpenTimestamps[stepNum]) {{
      stepOpenTimestamps[stepNum] = Date.now();
    }}
    recordEvent(stepNum, caseId, "open_link");
    return true;
  }}

  function completeStep(stepNum, caseId) {{
    if (unlockedStep === 0 || stepNum > unlockedStep) return;

    // 開始時刻からの経過秒数を計算
    let durationSec = "";
    if (stepOpenTimestamps[stepNum]) {{
      durationSec = ((Date.now() - stepOpenTimestamps[stepNum]) / 1000).toFixed(1);
    }}
    recordEvent(stepNum, caseId, "complete_step", durationSec);

    const currentCard = document.getElementById(`step-card-${{stepNum}}`);
    const currentBtn = document.getElementById(`complete-btn-${{stepNum}}`);
    if (currentCard) currentCard.classList.add("done");
    if (currentBtn) {{
      currentBtn.classList.add("completed");
      currentBtn.disabled = true;
      currentBtn.textContent = `✅ STEP ${{stepNum}} 完了済み`;
    }}

    const nextStep = stepNum + 1;
    if (nextStep > unlockedStep) {{
      unlockedStep = nextStep;
    }}

    const nextCard = document.getElementById(`step-card-${{nextStep}}`);
    const nextNotice = document.getElementById(`lock-notice-${{nextStep}}`);
    if (nextCard) nextCard.classList.remove("locked");
    if (nextNotice) nextNotice.style.display = "none";
  }}

  window.onload = init;
</script>
</body>
</html>
"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"実験ポータルを生成しました: {output_path}")


if __name__ == "__main__":
    build_portal()
