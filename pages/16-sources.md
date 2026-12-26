# 16. 데이터 출처와 이용 조건

## 실습 데이터

| 데이터 | 원자료 | 가공 내용 | 이용 조건 |
|---|---|---|---|
| `sido`, `seoul_gu` | 통계청 SGIS 행정동 경계, 가공 [vuski/admdongkor](https://github.com/vuski/admdongkor) (2026-07-01) | 단순화, EPSG:5179 변환, 필드 정리 | 공공누리 제1유형, CC BY 4.0 |
| `sido_aging_202611.csv` | [행정안전부 주민등록 인구통계](https://jumin.mois.go.kr/etcStatOldAge.do) (2026년 11월) | 시도별 전체 인구와 65세 이상 인구 정리 | 출처 표시 |
| `library` | [Overture Maps](https://overturemaps.org/) Places (2026-12-16.0) | 서울, 신뢰도 0.75 이상, 이름이 "도서관"으로 끝나는 곳, 중복 정리 | CDLA-Permissive-2.0 (Meta, Microsoft), Apache-2.0 (Foursquare) |
| `station`, `park` | © OpenStreetMap contributors, Overture Maps Base (2026-12-16.0) | 서울, 이름별 중복 정리, 1,000 m² 이상 공원 | ODbL 1.0 |
| `dem_gwanak.tif` | Copernicus DEM GLO-30 | 관악산 일대 잘라내기, EPSG:32652 변환 | Copernicus DEM 라이선스 |
| `s2_gwanak_20260531.tif` | Copernicus Sentinel-2 L2A (2026-05-31), Earth Search COG | 4개 밴드 묶기, 잘라내기 | Copernicus 자유 이용, 출처 표시 |
| `palaces.csv` | 직접 작성 | 궁궐의 대략적인 중심 좌표 | 자유 이용 |

경계 데이터의 출처 표기는 다음과 같습니다.

> 본 데이터는 통계청 통계지리정보서비스(SGIS, https://sgis.kostat.go.kr)에서 공공누리 제1유형으로 개방한 행정동 경계를 가공한 것이며(가공: vuski/admdongkor, https://github.com/vuski/admdongkor), CC BY 4.0으로 배포됩니다.

Copernicus DEM의 표기는 다음과 같습니다.

> © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

위성영상에는 `Contains modified Copernicus Sentinel data 2026`이라고 적습니다.

## 데이터의 한계

- `library`는 공개 지도에서 모은 자료라 빠지거나 잘못 분류된 곳이 있을 수 있습니다. 공식 도서관 통계가 아닙니다.
- `park`는 OpenStreetMap에서 공원으로 표시한 곳만 담았습니다. 남산이나 북한산처럼 다른 유형으로 표시된 녹지는 빠질 수 있습니다.
- `station`은 이름이 같은 가까운 역을 하나로 합쳤습니다. 환승역은 하나로 셉니다.
- 도서관 수, 밀도, 비율은 모두 실습 방법을 익히기 위한 값입니다.

## QGIS 버전 정보

- [QGIS 배포 일정](https://qgis.org/resources/roadmap/) (2026년 12월 25일 확인)
- [QGIS 4.4 변경 사항](https://qgis.org/project/visual-changelogs/visualchangelog44/)
- [QGIS 공식 문서](https://docs.qgis.org/)

## 교재 이미지

QGIS 화면은 QGIS 4.4.1 한국어 화면을 직접 캡처했습니다. 개념 그림과 분석 지도는 이 교재의 실습 데이터로 직접 만들었습니다.
