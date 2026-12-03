import pandas as pd


def 정제(df):
	df = df.copy()

	# 점수가 비어 있는 행을 삭제한다.
	df = df.dropna(subset=["점수"])
	print(len(df))

	# 모든 열이 같은 중복 행을 삭제한다.
	df = df.drop_duplicates()
	print(len(df))

	# 반과 과목의 앞뒤 공백을 제거한다.
	df["반"] = df["반"].str.strip()
	df["과목"] = df["과목"].str.strip()
	print(len(df))

	# 점수가 0~100 범위의 정수가 아닌 행을 삭제한다.
	scores = pd.to_numeric(df["점수"], errors="coerce")
	valid = scores.between(0, 100) & scores.mod(1).eq(0)
	df = df.loc[valid].copy()
	df["점수"] = scores.loc[valid].astype(int)
	print(len(df))

	return df


def 반별평균(df):
	통계 = df.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2)
	print(통계)
	return 통계["mean"]
