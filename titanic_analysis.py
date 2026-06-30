import pandas as pd

def main():
    print("--- タイタニックデータ分析処理 ---")
    
    # テスト用のサンプルデータ
    dummy_data = {
        'PassengerId': [1, 2, 3, 4, 5],
        'Survived': [0, 1, 1, 1, 0], 
        'Pclass': [3, 1, 3, 1, 3],   
        'Sex': ['male', 'female', 'female', 'female', 'male'],
        'Age': [22.0, 38.0, 26.0, 35.0, None], 
        'Fare': [7.25, 71.28, 7.92, 53.10, 8.05]
    }
    
    # データフレームに変換
    df = pd.DataFrame(dummy_data)
    print("\n[初期データ]")
    print(df)
    
    print("-" * 40)
    
    # 年齢の欠損値を平均値で補完
    mean_age = df['Age'].mean()
    print(f"\n年齢の平均値: {mean_age}歳")
    
    df['Age'] = df['Age'].fillna(mean_age)
    print("\n[欠損値補完後]")
    print(df)
    
    print("-" * 40)
    
    # 性別を数値（0/1）に変換
    df['Sex_code'] = df['Sex'].map({'female': 1, 'male': 0})
    print("\n[性別数値化後]")
    print(df[['PassengerId', 'Sex', 'Sex_code']])
    
    print("-" * 40)
    
    # 性別ごとの生存率を集計
    survival_rate = df.groupby('Sex')['Survived'].mean()
    print("\n[性別ごとの生存率集計]")
    for sex, rate in survival_rate.items():
        print(f"・{sex} の生存率: {int(rate * 100)}%")

if __name__ == "__main__":
    main()
