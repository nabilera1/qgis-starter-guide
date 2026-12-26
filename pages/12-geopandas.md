# 12. 12차시: QGIS 밖으로, 공간데이터 분석

> **연구 질문** QGIS에서 얻은 답을 파이썬으로도 똑같이 얻을 수 있을까요?

| 시간 | 준비물 | 오늘의 결과물 |
|---|---|---|
| 50분 | 파이썬 또는 구글 코랩, `geolab.gpkg` | GeoPandas로 그린 분석 지도 |

## 학습 목표

- GeoPandas가 QGIS와 어떻게 이어지는지 설명할 수 있습니다.
- 공간 결합과 버퍼 분석을 코드로 다시 할 수 있습니다.
- 앞으로 배울 기술의 이름과 쓰임새를 말할 수 있습니다.

## 핵심 개념

![QGIS 다음의 기술 지도](../assets/l12-stack.png)

**GeoPandas**는 엑셀 같은 표를 다루는 파이썬 라이브러리 pandas에 `geometry` 열을 더한 것입니다. 2차시에서 본 속성 테이블을 코드로 다룬다고 생각하면 됩니다.

| QGIS에서 하던 일 | GeoPandas 코드 |
|---|---|
| 레이어 불러오기 | `gpd.read_file("geolab.gpkg", layer="library")` |
| 재투영 | `gdf.to_crs(5179)` |
| 면적 | `gdf.area` |
| 버퍼 | `gdf.buffer(500)` |
| 공간 결합 | `gdf.sjoin(other)` |
| 단계구분도 | `gdf.plot("열 이름", legend=True)` |

QGIS는 눈으로 살펴보고 지도를 다듬기에 좋고, GeoPandas는 통계 분석과 반복 작업, 기록에 좋습니다. 하나를 고르는 것이 아니라 **번갈아** 씁니다.

## 실습

### 1단계. 준비하기

**구글 코랩을 쓴다면**

1. [구글 코랩](https://colab.research.google.com/)에서 새 노트를 만듭니다.
2. 왼쪽 폴더 아이콘을 눌러 `geolab.gpkg`를 올립니다.
3. 첫 칸에서 다음을 실행합니다.

```python
!pip install -q geopandas
```

**내 컴퓨터를 쓴다면** 터미널에서 `pip install geopandas matplotlib`을 실행하고, `geolab.gpkg`가 있는 폴더에서 작업합니다.

### 2단계. 불러오기

```python
import geopandas as gpd

DATA = "geolab.gpkg"
gu = gpd.read_file(DATA, layer="seoul_gu")
library = gpd.read_file(DATA, layer="library")
station = gpd.read_file(DATA, layer="station")
print(gu.crs.to_epsg(), len(library), len(station))
```

> **확인** `5179 179 309`가 출력됩니다.

### 3단계. 자치구별 도서관 밀도 (7차시 다시 하기)

```python
joined = library.sjoin(gu[["gu_nm", "geometry"]], predicate="within")
gu["lib_cnt"] = gu["gu_nm"].map(joined["gu_nm"].value_counts()).fillna(0).astype(int)
gu["density"] = gu["lib_cnt"] / (gu.area / 1_000_000)
gu.sort_values("density", ascending=False)[["gu_nm", "lib_cnt", "density"]].head(3)
```

> **확인** 중구 8곳(0.79), 강남구 21곳(0.55), 종로구 12곳(0.50)입니다. 7차시의 결과와 같습니다.

### 4단계. 역세권 도서관 (8차시 다시 하기)

```python
zone = station.buffer(500).union_all()
near = library[library.intersects(zone)]
print(len(near), round(len(near) / len(library) * 100, 1))
```

> **확인** `99 55.3`이 출력됩니다. 서로 다른 도구로 같은 답을 얻었으니 결과를 더 믿을 수 있습니다.

### 5단계. 지도 그리기

```python
ax = gu.plot("density", cmap="YlGnBu", edgecolor="white", legend=True, figsize=(9, 7))
library.plot(ax=ax, color="#bbbbbb", markersize=12)
near.plot(ax=ax, color="#e4572e", markersize=14)
ax.set_axis_off()
```

![GeoPandas로 그린 지도](../assets/l12-geopandas.png)

한글 글꼴까지 설정한 전체 코드는 데이터 폴더의 `lab12_geopandas.py`에 있습니다. 코랩에는 한글 글꼴이 없어서 제목을 한글로 쓰면 네모로 보일 수 있습니다.

## 지금 주목받는 기술

| 이름 | 한 줄 설명 | 우리가 배운 것과의 연결 |
|---|---|---|
| GeoParquet | 큰 벡터 데이터를 작고 빠르게 저장하는 형식 | GeoPackage의 대용량 친구 |
| COG | 필요한 부분만 인터넷으로 읽는 GeoTIFF | 10차시 영상을 만들 때 사용 |
| STAC | 위성영상을 찾는 공통 목록 규격 | QGIS 탐색기에서 바로 검색 |
| DuckDB | 노트북에서도 수억 행을 다루는 데이터베이스 | 7차시 개수 세기를 SQL로 |
| GeoAI | 영상에서 건물, 도로, 토지피복을 찾는 인공지능 | 5차시에서 그린 면이 학습 자료 |

이 교재의 실습 데이터도 이 기술로 만들었습니다. 전 세계 장소가 담긴 GeoParquet에서 서울 부분만, 위성영상 COG에서 관악산 부근만 읽어 왔습니다.

## 핵심 퀴즈

### Q1. GeoPandas가 pandas와 다른 점은 무엇인가요?

- ① 표를 다룰 수 없다
- ② 도형을 담는 `geometry` 열이 있다
- ③ QGIS가 있어야만 실행된다
- ④ 글자만 저장할 수 있다

### Q2. `station.buffer(500)`이 500 m를 뜻하려면 어떤 조건이 필요한가요?

- ① 데이터의 좌표계 단위가 미터여야 한다
- ② 역이 500개여야 한다
- ③ 인터넷에 연결되어 있어야 한다
- ④ 파일 이름이 영문이어야 한다

### Q3. 도서관이 어느 구에 있는지 찾는 코드는 무엇인가요?

- ① `library.plot()`
- ② `library.to_crs(5179)`
- ③ `library.sjoin(gu, predicate="within")`
- ④ `library.head()`

### Q4. QGIS와 GeoPandas에서 모두 99곳이 나왔습니다. 이 확인이 중요한 까닭은 무엇인가요?

- ① 99가 좋은 숫자여서
- ② 두 번 하면 데이터가 늘어나서
- ③ 파이썬이 항상 옳아서
- ④ 서로 다른 방법으로 같은 결과를 얻으면 실수했을 가능성이 줄어들어서

### Q5. 위성영상 파일 전체를 받지 않고 필요한 부분만 읽을 수 있게 만든 형식은 무엇인가요?

- ① CSV
- ② COG
- ③ PDF
- ④ QGZ

### Q6. GeoAI가 찾은 건물 지도를 사용할 때 알맞은 태도는 무엇인가요?

- ① 인공지능이 만들었으니 확인 없이 쓴다
- ② 인공지능 결과는 절대로 쓰지 않는다
- ③ 일부를 실제 영상과 비교해 정확도를 확인하고 한계를 함께 적는다
- ④ 색만 예쁘면 된다

## 정답과 해설

### Q1 정답: ②

`geometry` 열 덕분에 면적, 거리, 겹침을 계산할 수 있습니다. 나머지는 pandas와 거의 같아서 배운 것을 그대로 활용할 수 있습니다.

### Q2 정답: ①

GeoPandas는 좌표의 단위를 그대로 씁니다. 5179는 미터라서 500이 500 m입니다. 4326이라면 500도가 됩니다. 3차시에서 배운 원리가 코드에서도 똑같이 적용됩니다.

### Q3 정답: ③

`sjoin`은 spatial join, 곧 공간 결합입니다. `within`은 "안에 있음"이라는 관계입니다.

### Q4 정답: ④

이런 확인을 교차 검증이라고 합니다. 두 도구가 똑같이 틀릴 수도 있지만, 설정 실수나 클릭 실수를 찾는 데 매우 효과적입니다.

### Q5 정답: ②

COG는 Cloud Optimized GeoTIFF의 줄임말입니다. 수백 MB인 영상에서 우리 동네 부분만 몇 초 만에 읽을 수 있습니다.

### Q6 정답: ③

인공지능은 그림자나 비닐하우스를 건물로 착각하기도 합니다. 표본을 골라 직접 확인하고, 정확도와 한계를 결과에 함께 적는 것이 연구자의 태도입니다.

## 더 나아가기

- `library.sjoin_nearest(station, distance_col="dist")`로 가장 가까운 역까지의 거리를 구하고 히스토그램을 그려 보세요.
- 이제 배운 도구로 나만의 질문에 답할 차례입니다.
