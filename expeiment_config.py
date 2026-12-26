# expeiment_config.py

# ==============================================================================
# 1. 評価実験用アンケートURL・ログ送信先URL
# ==============================================================================
# MID_SURVEY_URL = "https://forms.gle/sARsF6L1Qtm5ir7Y7"      # 中間アンケート（対話のみ閲覧後）
# CONFIRM_SURVEY_URL = "https://forms.gle/KLZhUtB9QWMkMtU79"  # 確認アンケート（対話＋認知構造閲覧後）
OVERALL_FINAL_SURVEY_URL = "https://forms.gle/c8bXDJUq1fiMZyvW6"  # 最終評価アンケート（全3ケース完了後）

# Google Apps Script ウェブアプリURL（操作ログ・時間計測データの送信先）
LOG_ENDPOINT_URL = "https://script.google.com/macros/s/AKfycbyZE1YDeut-vtU5WqsRNFwVpGt9FXS5QhPhUUBtpUgzQMWTCTJ4P48rI0aCI4SN9M1A/exec"

# ==============================================================================
# 2. 事前参考資料（ナラティブ・アプローチのサンプル対話）
# ==============================================================================
REFERENCE_THERAPY_HTML = "reference_therapy.html"

# ==============================================================================
# 3. 評価対象シナリオ定義（ネガティブ2種類・ポジティブ1種類）
# ==============================================================================
SCENARIOS = {
    "NEG_1": {
        "case_id": "case1",
        "valence": "negative",
        "title": "試験の不合格",
        "vis_dir": "case_neg1/output_vis",
        "json_dir": "case_neg1/output_json",
        "entry_html": "case_neg1/output_vis/chat_dialogue.html",
    },
    "NEG_2": {
        "case_id": "case2",
        "valence": "negative",
        "title": "チームスポーツ",
        "vis_dir": "case_neg2/output_vis",
        "json_dir": "case_neg2/output_json",
        "entry_html": "case_neg2/output_vis/chat_dialogue.html",
    },
    "POS_1": {
        "case_id": "case3",
        "valence": "positive",
        "title": "挑戦と協働",
        "vis_dir": "case_pos1/output_vis",
        "json_dir": "case_pos1/output_json",
        "entry_html": "case_pos1/output_vis/chat_dialogue.html",
    },
}

# ==============================================================================
# 4. ラテン方格法（3×3）による被験者グループ別提示順序
# ==============================================================================
LATIN_SQUARE_GROUPS = {
    "A": {
        "label": "グループ A",
        "order": ["NEG_1", "NEG_2", "POS_1"],
    },
    "B": {
        "label": "グループ B",
        "order": ["NEG_2", "POS_1", "NEG_1"],
    },
    "C": {
        "label": "グループ C",
        "order": ["POS_1", "NEG_1", "NEG_2"],
    },
}

# 特定の被験者番号を明示的にグループへ固定割り当てしたい場合のみ記述
PARTICIPANT_GROUP_MAP = {}