# 疲労度予測サンプルコード（疲労度1〜3の整数版）

from collections import defaultdict

# 過去のタスク疲労度データ（疲労度は1〜3の整数）
past_tasks = [
    {"categories": ["仕事", "会議"], "fatigue_actual": 3},
    {"categories": ["家事"], "fatigue_actual": 2},
    {"categories": ["仕事", "資料作成"], "fatigue_actual": 2},
    {"categories": ["通院"], "fatigue_actual": 3},
    {"categories": ["仕事", "会議"], "fatigue_actual": 3},
    {"categories": ["家事"], "fatigue_actual": 1},
]

def calculate_category_averages(tasks):
    """
    カテゴリごとの平均疲労度を計算する関数（小数点以下は四捨五入して整数化）。
    :param tasks: 過去のタスクデータリスト（辞書形式）
    :return: {カテゴリ: 平均疲労度(整数)} の辞書
    """
    sums = defaultdict(int)
    counts = defaultdict(int)

    for task in tasks:
        fatigue = task["fatigue_actual"]
        for cat in task["categories"]:
            sums[cat] += fatigue
            counts[cat] += 1

    averages = {}
    for cat in sums:
        avg = sums[cat] / counts[cat]
        averages[cat] = int(round(avg))  # 四捨五入して整数化

    return averages

def predict_fatigue_for_task(task_categories, category_averages):
    """
    タスクのカテゴリ群から疲労度を予測する関数。
    カテゴリ平均疲労度の単純平均を算出し、1〜3で丸める。
    :param task_categories: 新しいタスクのカテゴリリスト
    :param category_averages: カテゴリごとの平均疲労度辞書
    :return: 予測疲労度（整数：1〜3）
    """
    fatigue_values = []

    for cat in task_categories:
        if cat in category_averages:
            fatigue_values.append(category_averages[cat])
        else:
            # 過去データにないカテゴリは中間値の2で仮置き
            fatigue_values.append(2)

    if not fatigue_values:
        return 2  # カテゴリなしも中間値

    avg = sum(fatigue_values) / len(fatigue_values)
    predicted = int(round(avg))

    # 予測値を1〜3の範囲に制限
    predicted = max(1, min(3, predicted))

    return predicted

# メイン処理
if __name__ == "__main__":
    category_avg = calculate_category_averages(past_tasks)
    print("カテゴリ別平均疲労度 (1〜3整数):")
    for cat, avg in category_avg.items():
        print(f"  {cat}: {avg}")

    new_task_categories = ["仕事", "資料作成"]
    predicted = predict_fatigue_for_task(new_task_categories, category_avg)
    print(f"\n新しいタスク（カテゴリ: {new_task_categories}）の予測疲労度: {predicted}")
