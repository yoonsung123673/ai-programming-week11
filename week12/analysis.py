import pandas as pd
from pathlib import Path


def 정제(df):
    df_clean = df.copy()  # 원본은 그대로 두고 복사본을 만든다

    df_clean = df_clean.dropna(subset=["점수"])  # 점수가 비어 있는 행을 삭제한다
    print("점수 비어 있는 행 삭제 후:", len(df_clean))

    df_clean = df_clean.drop_duplicates()  # 완전히 같은 행은 하나만 남긴다
    print("중복 행 삭제 후:", len(df_clean))

    df_clean["반"] = df_clean["반"].str.strip()  # 반의 앞뒤 공백을 제거한다
    df_clean["과목"] = df_clean["과목"].str.strip()  # 과목의 앞뒤 공백을 제거한다
    print("공백 제거 후:", len(df_clean))

    df_clean = df_clean[(df_clean["점수"] >= 0) & (df_clean["점수"] <= 100)]  # 점수가 0~100 밖인 행을 삭제한다
    print("점수 범위 정제 후:", len(df_clean))

    return df_clean


csv_path = Path(__file__).resolve().parent / "scores_2026.csv"
df = pd.read_csv(csv_path)
정제된_df = 정제(df)

print(sorted(정제된_df["반"].unique()))  # ['1반', '2반']       ← 세 개에서 두 개로
print(sorted(정제된_df["과목"].unique()))  # ['수학','영어','프로그래밍'] ← 네 개에서 세 개로
# 시작        114
# 빈 칸 제거  108      ← 114 - 108 = 6    진단표의 「빈 칸」과 같은가?
# 중복 제거   104      ← 108 - 104 = 4    진단표의 「중복」과 같은가?
# 범위 밖 제거 100     ← 104 - 100 = 4    999 세 개 + 음수 하나

수학_df = 정제된_df[정제된_df["과목"] == "수학"]  # 과목이 '수학'인 행만 남긴다
print("수학 과목 행 수:", len(수학_df))

반별_평균 = 정제된_df.groupby("반")["점수"].mean()  # 반을 기준으로 점수 평균을 구한다
print("반별 평균 점수:")
print(반별_평균)

과목반별_평균 = 정제된_df.groupby(["과목", "반"])["점수"].mean()  # 과목과 반을 기준으로 점수 평균을 구한다
print("과목 및 반별 평균 점수:")
print(과목반별_평균)

반별_요약 = 정제된_df.groupby("반")["점수"].agg(
    개수="count",
    평균="mean",
    중앙값="median",
    최댓값="max"
)  # 반을 기준으로 개수, 평균, 중앙값, 최댓값을 한 표로 만든다

반별_요약[["평균", "중앙값", "최댓값"]] = 반별_요약[["평균", "중앙값", "최댓값"]].round(2)  # 통계 값을 소수 둘째 자리까지 반올림한다
print("반별 점수 요약:")
print(반별_요약)



