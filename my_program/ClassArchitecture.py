import data
import random
import tkinter as tk
from tkinter import ttk, messagebox, filedialog 
import copy


# ==========================================
# 2. モデル層 (Weapon Class)
# ==========================================
# 武器の現在の状態を保持し、状態を変更するメソッドを持つ。
class Weapon: 
    # 武器の現在の状態
    def __init__(self, weapon_type):
        self.weapon_type = weapon_type
        self.name = data.artian_weapons[weapon_type]
        self.is_gogmazios = False
        self.bonuses = []   # アーティア: strのリスト, 巨戟: dictのリスト
        self.group_skill = None
        self.series_skill = None

    # 巨戟武器に進化するときの処理
    def evolve(self):
        if self.is_gogmazios:
            return # 既に進化済み
        self.is_gogmazios = True
        self.name = data.gogmazios_weapons[self.weapon_type]
        # アーティアのボーナスがある場合、種類を引き継いで全てレベルⅠにする
        if self.bonuses and not isinstance(self.bonuses[0], dict):
            new_bonuses = []
            for b_type in self.bonuses:
                new_bonuses.append({"type": b_type, "level": "Ⅰ"})
            self.bonuses = new_bonuses


# ==========================================
# 3. ロジック層 (GachaLogic Class)
# ==========================================
# 乱数を用いた抽選処理と、ルールチェック（上限バリデーション）を担当する。
class GachaLogic:
    # 渡されたボーナスのリストが、アーティア・巨戟それぞれの上限ルール（EX2個まで等）を破っていないか判定し、True/False を返すプライベートメソッド
    @staticmethod
    def _check_limit(bonus_list):
        if not bonus_list:
            return True

        # 巨戟武器チェック
        is_gogmazios = isinstance(bonus_list[0], dict)

        # アーティアの各種別の個数チェック
        if not is_gogmazios:
            for bonus_type in bonus_list:
                count = bonus_list.count(bonus_type)

                if bonus_type == "属性強化" and count > 4:
                    return False
                elif bonus_type == "会心強化" and count > 3:
                    return False
                elif bonus_type == "切れ味・装填数強化" and count > 2:
                    return False
            return True
        # 巨戟武器のレベルチェックと切れ味・装填数強化の個数チェック
        else:
            sharpness_count = 0
            attack_ex_count = 0
            elem_ex_count = 0
            clit_ex_count = 0
            sharp_ex_count = 0

            for bonus in bonus_list:
                b_type = bonus["type"]
                b_level = bonus["level"]

                # 切れ味・装填数強化の個数カウント
                if b_type == "切れ味・装填数強化":
                    sharpness_count += 1

                # レベルの個数上限チェック
                if b_type == "基礎攻撃力強化" and b_level == "EX":
                    attack_ex_count += 1
                elif b_type == "属性強化" and b_level == "EX":
                    elem_ex_count += 1
                elif b_type == "会心強化" and b_level == "EX":
                    clit_ex_count += 1
                elif b_type == "切れ味・装填数強化" and b_level == "EX":
                    sharp_ex_count += 1

            if sharpness_count > 2 or attack_ex_count > 2 or elem_ex_count > 2 or clit_ex_count > 2 or sharp_ex_count > 2:
                return False
            return True

    # アーティア用5枠抽選
    @staticmethod
    def roll_artian_bonuses(weapon_type):
        bow_gun = ["ライト", "ヘヴィ"]
        bonus_list = []

        while True:
            if weapon_type in bow_gun:
                bonus_list = random.sample(data.artian_weapons_bonus["bow_gun"], 5)
            else:
                bonus_list = random.sample(data.artian_weapons_bonus["normal_weapon"], 5)

            if GachaLogic._check_limit(bonus_list):
                return bonus_list
                
    # 巨戟用フル抽選（種類＋レベル）
    @staticmethod
    def roll_gogmazios_full(weapon_type):
        bow_gun = ["ライト", "ヘヴィ"]
        bonus_list = [
            {"type": "", "level": ""},
            {"type": "", "level": ""},
            {"type": "", "level": ""},
            {"type": "", "level": ""},
            {"type": "", "level": ""}
        ]

        # ボーナスのタイプを抽選
        while True:
            if weapon_type in bow_gun:
                bonus = random.sample(data.gogmazios_weapons_bonus["bow_gun"], 5)
                for i in range(5):
                    bonus_list[i]["type"] = bonus[i]
            else:
                bonus = random.sample(data.gogmazios_weapons_bonus["normal_weapon"], 5)
                for i in range(5):
                    bonus_list[i]["type"] = bonus[i]

            for bonus in bonus_list:
                bonus["level"] = random.choice(data.weapons_bonus_level[bonus["type"]])

            if GachaLogic._check_limit(bonus_list):
                return bonus_list

    # 巨戟用レベルのみ再抽選
    @staticmethod
    def roll_gogmazios_levels_only(current_bonuses):
        while True:
            new_bonus = copy.deepcopy(current_bonuses)
            for bonus in new_bonus:
                bonus["level"] = random.choice(data.weapons_bonus_level[bonus["type"]])

            if GachaLogic._check_limit(new_bonus):
                return new_bonus

    # グループスキルとシリーズスキルを1つずつランダムに選び、返す
    @staticmethod
    def roll_skills():
        group_skill = random.choice(data.group_skills)
        series_skill = random.choice(data.series_skills)

        return group_skill, series_skill



# ==========================================
# 4. UI層・コントローラー (SimulatorApp Class)
# ==========================================
class SimulatorApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("モンハン 武器厳選シミュレーター")
        self.geometry("700x750")
        
        self.current_weapon = None
        self.is_auto_running = False
        
        self.create_widgets()

    def create_widgets(self):
        # --- Top: 武器生成 ---
        frame_top = ttk.LabelFrame(self, text="1. 武器の生成", padding=10)
        frame_top.pack(fill="x", padx=10, pady=5)
        
        ttk.Label(frame_top, text="武器種:").pack(side="left")
        self.weapon_var = tk.StringVar()
        self.weapon_cb = ttk.Combobox(frame_top, textvariable=self.weapon_var, values=list(data.artian_weapons.keys()), state="readonly", width=15)
        self.weapon_cb.current(0)
        self.weapon_cb.pack(side="left", padx=5)
        
        ttk.Button(frame_top, text="アーティア武器を生成", command=self.on_create_weapon).pack(side="left", padx=5)
        
        # --- Middle: ステータスと基本操作 ---
        frame_middle = ttk.Frame(self)
        frame_middle.pack(fill="x", padx=10, pady=5)
        
        self.status_text = tk.Text(frame_middle, height=10, width=50, state="disabled")
        self.status_text.pack(side="left", fill="both", expand=True)
        
        frame_controls = ttk.Frame(frame_middle)
        frame_controls.pack(side="right", fill="y", padx=10)
        
        self.btn_evolve = ttk.Button(frame_controls, text="巨戟武器へ進化", command=self.on_evolve_clicked, state="disabled")
        self.btn_evolve.pack(pady=5, fill="x")
        self.btn_save = ttk.Button(frame_controls, text="結果を保存", command=self.on_save_clicked, state="disabled")
        self.btn_save.pack(pady=5, fill="x")
        
        # --- Bottom: 厳選タブ ---
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=5)
        
        self.setup_bonus_tab()
        self.setup_skill_tab()

    def setup_bonus_tab(self):
        self.tab_bonus = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(self.tab_bonus, text="ボーナス厳選")
        
        # モード選択（巨戟用）
        self.bonus_mode_var = tk.StringVar(value="full")
        frame_mode = ttk.Frame(self.tab_bonus)
        frame_mode.pack(fill="x", pady=5)
        self.rb_full = ttk.Radiobutton(frame_mode, text="全て引き直す(種類+レベル)", variable=self.bonus_mode_var, value="full", state="disabled")
        self.rb_level = ttk.Radiobutton(frame_mode, text="レベルのみ引き直す(巨戟限定)", variable=self.bonus_mode_var, value="level", state="disabled")
        self.rb_full.pack(side="left", padx=5)
        self.rb_level.pack(side="left", padx=5)
        
        # 目標設定
        ttk.Label(self.tab_bonus, text="【自動厳選 目標設定】 (空白は指定なし)").pack(anchor="w", pady=5)
        self.target_bonus_vars = []
        for i in range(5):
            f = ttk.Frame(self.tab_bonus)
            f.pack(fill="x", pady=2)
            ttk.Label(f, text=f"枠{i+1}:").pack(side="left")
            
            # 種類
            type_var = tk.StringVar()
            types = [""] + list(data.weapons_bonus_level.keys())
            type_cb = ttk.Combobox(f, textvariable=type_var, values=types, state="readonly", width=18)
            type_cb.pack(side="left", padx=5)
            
            # レベル
            level_var = tk.StringVar()
            levels = ["", "EX", "Ⅲ", "Ⅱ", "Ⅰ"]
            level_cb = ttk.Combobox(f, textvariable=level_var, values=levels, state="readonly", width=5)
            level_cb.pack(side="left", padx=5)
            
            self.target_bonus_vars.append((type_var, level_var))
            
        # ボタン
        frame_btns = ttk.Frame(self.tab_bonus)
        frame_btns.pack(fill="x", pady=15)
        self.btn_bonus_1 = ttk.Button(frame_btns, text="1回引く", command=self.on_bonus_gacha_clicked, state="disabled")
        self.btn_bonus_auto = ttk.Button(frame_btns, text="目標まで自動で引く", command=self.on_auto_bonus_clicked, state="disabled")
        self.btn_bonus_1.pack(side="left", padx=5)
        self.btn_bonus_auto.pack(side="left", padx=5)

    def setup_skill_tab(self):
        self.tab_skill = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(self.tab_skill, text="スキル厳選 (巨戟専用)")
        
        ttk.Label(self.tab_skill, text="※巨戟武器に進化後のみ実行可能です").pack(anchor="w", pady=5)
        
        ttk.Label(self.tab_skill, text="【自動厳選 目標設定】 (空白は指定なし)").pack(anchor="w", pady=10)
        
        f1 = ttk.Frame(self.tab_skill)
        f1.pack(fill="x", pady=5)
        ttk.Label(f1, text="グループスキル:", width=12).pack(side="left")
        self.target_gskill_var = tk.StringVar()
        gskill_cb = ttk.Combobox(f1, textvariable=self.target_gskill_var, values=[""] + data.group_skills, state="readonly", width=20)
        gskill_cb.pack(side="left", padx=5)
        
        f2 = ttk.Frame(self.tab_skill)
        f2.pack(fill="x", pady=5)
        ttk.Label(f2, text="シリーズスキル:", width=12).pack(side="left")
        self.target_sskill_var = tk.StringVar()
        sskill_cb = ttk.Combobox(f2, textvariable=self.target_sskill_var, values=[""] + data.series_skills, state="readonly", width=20)
        sskill_cb.pack(side="left", padx=5)
        
        frame_btns = ttk.Frame(self.tab_skill)
        frame_btns.pack(fill="x", pady=15)
        self.btn_skill_1 = ttk.Button(frame_btns, text="1回引く", command=self.on_skill_gacha_clicked, state="disabled")
        self.btn_skill_auto = ttk.Button(frame_btns, text="目標まで自動で引く", command=self.on_auto_skill_clicked, state="disabled")
        self.btn_skill_1.pack(side="left", padx=5)
        self.btn_skill_auto.pack(side="left", padx=5)

    def on_create_weapon(self):
        wt = self.weapon_var.get()
        self.current_weapon = Weapon(wt)
        self.update_status_display()
        self.update_ui_state()
        
    def on_evolve_clicked(self):
        if self.current_weapon:
            self.current_weapon.evolve()
            self.update_status_display()
            self.update_ui_state()

    def update_ui_state(self):
        if not self.current_weapon:
            return
            
        self.btn_save.config(state="normal")
        
        if self.current_weapon.is_gogmazios:
            self.btn_evolve.config(state="disabled")
            self.rb_full.config(state="normal")
            self.rb_level.config(state="normal" if self.current_weapon.bonuses else "disabled")
            
            self.btn_skill_1.config(state="normal")
            self.btn_skill_auto.config(state="normal")
        else:
            self.btn_evolve.config(state="normal")
            self.rb_full.config(state="disabled")
            self.rb_level.config(state="disabled")
            self.bonus_mode_var.set("full")
            
            self.btn_skill_1.config(state="disabled")
            self.btn_skill_auto.config(state="disabled")
            
        self.btn_bonus_1.config(state="normal")
        self.btn_bonus_auto.config(state="normal")

    def on_bonus_gacha_clicked(self):
        if not self.current_weapon: return
        self._roll_bonus_once()
        self.update_status_display()
        self.update_ui_state()

    def _roll_bonus_once(self):
        wt = self.current_weapon.weapon_type
        if not self.current_weapon.is_gogmazios:
            self.current_weapon.bonuses = GachaLogic.roll_artian_bonuses(wt)
        else:
            mode = self.bonus_mode_var.get()
            if mode == "level" and self.current_weapon.bonuses:
                self.current_weapon.bonuses = GachaLogic.roll_gogmazios_levels_only(self.current_weapon.bonuses)
            else:
                self.current_weapon.bonuses = GachaLogic.roll_gogmazios_full(wt)

    def on_auto_bonus_clicked(self):
        if not self.current_weapon: return
        
        # 目標リストの構築
        targets = []
        for t_var, l_var in self.target_bonus_vars:
            t = t_var.get()
            l = l_var.get()
            if t: 
                targets.append({"type": t, "level": l})
                
        if not targets:
            messagebox.showinfo("お知らせ", "目標が設定されていません。")
            return
            
        # ボタン無効化
        self.is_auto_running = True
        self.btn_bonus_auto.config(state="disabled", text="実行中...")
        self.update()
        
        count = 0
        while self.is_auto_running:
            self._roll_bonus_once()
            count += 1
            
            if self._check_bonus_goal(targets):
                break
                
            # UIのフリーズ防止（1000回ごとに画面更新）
            if count % 1000 == 0:
                self.update()

        self.is_auto_running = False
        self.btn_bonus_auto.config(state="normal", text="目標まで自動で引く")
        self.update_status_display()
        self.update_ui_state()
        messagebox.showinfo("自動厳選完了", f"{count}回の抽選で目標を達成しました！")

    def _check_bonus_goal(self, targets):
        current = self.current_weapon.bonuses
        if not current: return False
        
        # 現在のリストのコピーを作成し、目標が見つかるたびに削除していく（順不同チェック）
        curr_copy = copy.deepcopy(current)
        
        for target in targets:
            found = False
            for i, item in enumerate(curr_copy):
                # アーティアの場合（文字列）
                if isinstance(item, str):
                    if item == target["type"]:
                        found = True
                        curr_copy.pop(i)
                        break
                # 巨戟の場合（辞書）
                else:
                    type_match = (item["type"] == target["type"])
                    # 目標のレベルが空なら種類だけ合っていればOKとする
                    level_match = (target["level"] == "" or item["level"] == target["level"])
                    
                    if type_match and level_match:
                        found = True
                        curr_copy.pop(i)
                        break
            
            if not found:
                return False
                
        return True

    def on_skill_gacha_clicked(self):
        if not self.current_weapon or not self.current_weapon.is_gogmazios: return
        g, s = GachaLogic.roll_skills()
        self.current_weapon.group_skill = g
        self.current_weapon.series_skill = s
        self.update_status_display()

    def on_auto_skill_clicked(self):
        if not self.current_weapon or not self.current_weapon.is_gogmazios: return
        
        t_g = self.target_gskill_var.get()
        t_s = self.target_sskill_var.get()
        
        if not t_g and not t_s:
            messagebox.showinfo("お知らせ", "目標スキルが設定されていません。")
            return
            
        self.btn_skill_auto.config(state="disabled", text="実行中...")
        self.update()
        
        count = 0
        while True:
            g, s = GachaLogic.roll_skills()
            self.current_weapon.group_skill = g
            self.current_weapon.series_skill = s
            count += 1
            
            match_g = (t_g == "" or g == t_g)
            match_s = (t_s == "" or s == t_s)
            
            if match_g and match_s:
                break
                
            if count % 1000 == 0:
                self.update()
                
        self.btn_skill_auto.config(state="normal", text="目標まで自動で引く")
        self.update_status_display()
        messagebox.showinfo("自動厳選完了", f"{count}回の抽選で目標スキルを達成しました！")

    def update_status_display(self):
        w = self.current_weapon
        if not w: return
        
        text = f"【武器名】\n{w.name} ({w.weapon_type})\n"
        text += f"状態: {'巨戟武器' if w.is_gogmazios else 'アーティア武器'}\n\n"
        
        text += "【付与ボーナス】\n"
        if not w.bonuses:
            text += "なし\n"
        else:
            for b in w.bonuses:
                if isinstance(b, str):
                    text += f"・{b}\n"
                else:
                    text += f"・{b['type']} {b['level']}\n"
                    
        text += "\n【スキル】\n"
        text += f"グループスキル: {w.group_skill if w.group_skill else 'なし'}\n"
        text += f"シリーズスキル: {w.series_skill if w.series_skill else 'なし'}\n"
        
        self.status_text.config(state="normal")
        self.status_text.delete(1.0, tk.END)
        self.status_text.insert(tk.END, text)
        self.status_text.config(state="disabled")

    def on_save_clicked(self):
        if not self.current_weapon: return
        
        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
            title="結果を保存"
        )
        
        if filepath:
            try:
                # 画面の表示と同じ内容をファイルに書き込む
                with open(filepath, "w", encoding="utf-8") as f:
                    w = self.current_weapon
                    f.write(f"武器種: {w.weapon_type}\n")
                    f.write(f"武器名: {w.name}\n")
                    f.write(f"状態: {'巨戟' if w.is_gogmazios else 'アーティア'}\n\n")
                    
                    f.write("[ボーナス]\n")
                    if w.bonuses:
                        for b in w.bonuses:
                            if isinstance(b, str):
                                f.write(f"{b}\n")
                            else:
                                f.write(f"{b['type']} {b['level']}\n")
                    else:
                        f.write("なし\n")
                        
                    f.write("\n[スキル]\n")
                    f.write(f"グループ: {w.group_skill if w.group_skill else 'なし'}\n")
                    f.write(f"シリーズ: {w.series_skill if w.series_skill else 'なし'}\n")
                    
                messagebox.showinfo("保存完了", "結果を保存しました。")
            except Exception as e:
                messagebox.showerror("エラー", f"保存に失敗しました:\n{e}")

if __name__ == "__main__":
    app = SimulatorApp()
    app.mainloop()