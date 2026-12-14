# expeiment_config.py

# ==============================================================================
# 1. 評価実験用アンケートURL（全シナリオ共通・ケース番号で区別）
# ==============================================================================
# 各シナリオ内のチャット画面で開くアンケート（ケース番号をUI上で案内して回答してもらう）
MID_SURVEY_URL = "https://forms.gle/sARsF6L1Qtm5ir7Y7"      # 中間アンケート（対話のみ閲覧後）
CONFIRM_SURVEY_URL = "https://forms.gle/KLZhUtB9QWMkMtU79"  # 確認アンケート（対話＋認知構造閲覧後）

# 全3ケース（ネガティブ2種＋ポジティブ1種）完了後に回答する最終評価アンケート
OVERALL_FINAL_SURVEY_URL = "https://forms.gle/aabLLYs2Eqc3nQuu6"

# ==============================================================================
# 2. 事前参考資料（ナラティブ・アプローチのサンプル対話）
# ==============================================================================
# experiment_portal.html と同階層に配置
REFERENCE_THERAPY_HTML = "reference_therapy.html"

# ==============================================================================
# 3. 評価対象シナリオ定義（ネガティブ2種類・ポジティブ1種類）
# ==============================================================================
# experiment_portal.html と同階層にある case_neg1 / case_neg2 / case_pos1 を参照
SCENARIOS = {
    "NEG_1": {
        "case_id": "case1",
        "valence": "negative",
        "title": "プレゼン準備",
        # "description": "リーダーからの指摘をきっかけに無能感と孤立の悪循環に陥るケース",
        "vis_dir": "case_neg1/output_vis",
        "json_dir": "case_neg1/output_json",
        "entry_html": "case_neg1/output_vis/chat_dialogue.html",
    },
    "NEG_2": {
        "case_id": "case2",
        "valence": "negative",
        "title": "旅行計画",
        # "description": "ネガティブ事例2つ目の観察・評価ケース",
        "vis_dir": "case_neg2/output_vis",
        "json_dir": "case_neg2/output_json",
        "entry_html": "case_neg2/output_vis/chat_dialogue.html",
    },
    "POS_1": {
        "case_id": "case3",
        "valence": "positive",
        "title": "システム開発",
        # "description": "ポジティブなナラティブに対する認知構造抽出・対話の妥当性評価ケース",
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