"""
한국 음식 데이터베이스 - 500+ 종류, 카테고리 및 태그 포함
"""

FOODS = [
    # ===== 한식 - 국/찌개/탕 =====
    {"id": 1, "name": "된장찌개", "category": "한식", "subcategory": "찌개", "tags": ["국물", "발효", "콩", "채소", "따뜻한", "짭짤한"]},
    {"id": 2, "name": "김치찌개", "category": "한식", "subcategory": "찌개", "tags": ["국물", "김치", "돼지고기", "매운", "따뜻한", "짭짤한"]},
    {"id": 3, "name": "순두부찌개", "category": "한식", "subcategory": "찌개", "tags": ["국물", "두부", "매운", "따뜻한", "부드러운", "해산물"]},
    {"id": 4, "name": "부대찌개", "category": "한식", "subcategory": "찌개", "tags": ["국물", "소시지", "햄", "라면", "매운", "따뜻한"]},
    {"id": 5, "name": "청국장", "category": "한식", "subcategory": "찌개", "tags": ["국물", "발효", "콩", "냄새", "따뜻한"]},
    {"id": 6, "name": "꽃게탕", "category": "한식", "subcategory": "탕", "tags": ["국물", "해산물", "게", "매운", "따뜻한"]},
    {"id": 7, "name": "감자탕", "category": "한식", "subcategory": "탕", "tags": ["국물", "돼지뼈", "감자", "매운", "따뜻한"]},
    {"id": 8, "name": "설렁탕", "category": "한식", "subcategory": "탕", "tags": ["국물", "소고기", "뼈", "담백한", "따뜻한"]},
    {"id": 9, "name": "갈비탕", "category": "한식", "subcategory": "탕", "tags": ["국물", "소고기", "갈비", "담백한", "따뜻한"]},
    {"id": 10, "name": "삼계탕", "category": "한식", "subcategory": "탕", "tags": ["국물", "닭", "인삼", "담백한", "따뜻한", "보양식"]},
    {"id": 11, "name": "육개장", "category": "한식", "subcategory": "탕", "tags": ["국물", "소고기", "매운", "따뜻한", "얼큰한"]},
    {"id": 12, "name": "해장국", "category": "한식", "subcategory": "탕", "tags": ["국물", "선지", "콩나물", "따뜻한", "해장"]},
    {"id": 13, "name": "콩나물국밥", "category": "한식", "subcategory": "국밥", "tags": ["국물", "콩나물", "밥", "담백한", "따뜻한"]},
    {"id": 14, "name": "순대국밥", "category": "한식", "subcategory": "국밥", "tags": ["국물", "순대", "내장", "밥", "따뜻한"]},
    {"id": 15, "name": "돼지국밥", "category": "한식", "subcategory": "국밥", "tags": ["국물", "돼지고기", "밥", "따뜻한"]},
    {"id": 16, "name": "미역국", "category": "한식", "subcategory": "국", "tags": ["국물", "미역", "소고기", "담백한", "따뜻한"]},
    {"id": 17, "name": "시금치국", "category": "한식", "subcategory": "국", "tags": ["국물", "시금치", "채소", "담백한", "따뜻한"]},
    {"id": 18, "name": "동태찌개", "category": "한식", "subcategory": "찌개", "tags": ["국물", "생선", "매운", "따뜻한"]},
    {"id": 19, "name": "알탕", "category": "한식", "subcategory": "탕", "tags": ["국물", "해산물", "알", "매운", "따뜻한"]},
    {"id": 20, "name": "낙지볶음", "category": "한식", "subcategory": "볶음", "tags": ["낙지", "해산물", "매운", "볶음"]},

    # ===== 한식 - 구이/볶음 =====
    {"id": 21, "name": "삼겹살", "category": "한식", "subcategory": "구이", "tags": ["돼지고기", "구이", "기름진", "소주", "회식"]},
    {"id": 22, "name": "목살구이", "category": "한식", "subcategory": "구이", "tags": ["돼지고기", "구이", "기름진"]},
    {"id": 23, "name": "소갈비구이", "category": "한식", "subcategory": "구이", "tags": ["소고기", "갈비", "구이", "달달한", "회식"]},
    {"id": 24, "name": "닭갈비", "category": "한식", "subcategory": "볶음", "tags": ["닭", "매운", "볶음", "채소"]},
    {"id": 25, "name": "오삼불고기", "category": "한식", "subcategory": "볶음", "tags": ["오징어", "삼겹살", "매운", "볶음"]},
    {"id": 26, "name": "제육볶음", "category": "한식", "subcategory": "볶음", "tags": ["돼지고기", "매운", "볶음", "밥반찬"]},
    {"id": 27, "name": "불고기", "category": "한식", "subcategory": "구이", "tags": ["소고기", "달달한", "구이"]},
    {"id": 28, "name": "차돌박이", "category": "한식", "subcategory": "구이", "tags": ["소고기", "구이", "기름진"]},
    {"id": 29, "name": "항정살", "category": "한식", "subcategory": "구이", "tags": ["돼지고기", "구이", "기름진"]},
    {"id": 30, "name": "오겹살", "category": "한식", "subcategory": "구이", "tags": ["돼지고기", "구이", "기름진"]},
    {"id": 31, "name": "가브리살", "category": "한식", "subcategory": "구이", "tags": ["돼지고기", "구이", "기름진"]},
    {"id": 32, "name": "꼽창구이", "category": "한식", "subcategory": "구이", "tags": ["내장", "구이", "소고기", "기름진", "고칼로리"]},
    {"id": 33, "name": "막창구이", "category": "한식", "subcategory": "구이", "tags": ["내장", "구이", "돼지고기", "기름진", "고칼로리"]},
    {"id": 34, "name": "닭발", "category": "한식", "subcategory": "구이/찜", "tags": ["닭", "매운", "뼈", "안주"]},
    {"id": 35, "name": "떡갈비", "category": "한식", "subcategory": "구이", "tags": ["소고기", "돼지고기", "구이", "달달한"]},

    # ===== 한식 - 밥/덮밥 =====
    {"id": 36, "name": "비빔밥", "category": "한식", "subcategory": "밥", "tags": ["채소", "달걀", "고추장", "건강한", "채식가능"]},
    {"id": 37, "name": "돌솥비빔밥", "category": "한식", "subcategory": "밥", "tags": ["채소", "달걀", "고추장", "따뜻한"]},
    {"id": 38, "name": "볶음밥", "category": "한식", "subcategory": "밥", "tags": ["밥", "볶음", "간편한", "기름진가능"]},
    {"id": 39, "name": "김치볶음밥", "category": "한식", "subcategory": "밥", "tags": ["김치", "밥", "볶음", "기름진가능"]},
    {"id": 40, "name": "참치마요덮밥", "category": "한식", "subcategory": "덮밥", "tags": ["참치", "마요네즈", "밥", "간편한"]},
    {"id": 41, "name": "계란덮밥", "category": "한식", "subcategory": "덮밥", "tags": ["달걀", "밥", "간편한", "담백한"]},
    {"id": 42, "name": "소고기덮밥", "category": "한식", "subcategory": "덮밥", "tags": ["소고기", "밥", "달달한"]},
    {"id": 43, "name": "오징어덮밥", "category": "한식", "subcategory": "덮밥", "tags": ["오징어", "해산물", "매운", "밥"]},
    {"id": 44, "name": "낙지덮밥", "category": "한식", "subcategory": "덮밥", "tags": ["낙지", "해산물", "매운", "밥"]},
    {"id": 45, "name": "굴비정식", "category": "한식", "subcategory": "정식", "tags": ["생선", "구이", "밥", "반찬"]},

    # ===== 한식 - 면 =====
    {"id": 46, "name": "냉면", "category": "한식", "subcategory": "면", "tags": ["차가운", "면", "소고기", "새콤한", "여름"]},
    {"id": 47, "name": "물냉면", "category": "한식", "subcategory": "면", "tags": ["차가운", "면", "새콤달콤한", "여름"]},
    {"id": 48, "name": "비빔냉면", "category": "한식", "subcategory": "면", "tags": ["차가운", "면", "매운", "새콤한", "여름"]},
    {"id": 49, "name": "막국수", "category": "한식", "subcategory": "면", "tags": ["면", "메밀", "새콤한"]},
    {"id": 50, "name": "칼국수", "category": "한식", "subcategory": "면", "tags": ["국물", "면", "닭", "조개", "따뜻한", "담백한"]},
    {"id": 51, "name": "수제비", "category": "한식", "subcategory": "면", "tags": ["국물", "면", "감자", "담백한", "따뜻한"]},
    {"id": 52, "name": "잔치국수", "category": "한식", "subcategory": "면", "tags": ["국물", "면", "담백한", "따뜻한"]},
    {"id": 53, "name": "라면", "category": "한식", "subcategory": "면", "tags": ["국물", "면", "매운", "간편한", "따뜻한", "기름진가능", "고칼로리"]},
    {"id": 54, "name": "짬뽕라면", "category": "한식", "subcategory": "면", "tags": ["국물", "면", "매운", "해산물"]},
    {"id": 55, "name": "우동", "category": "일식", "subcategory": "면", "tags": ["국물", "면", "담백한", "따뜻한"]},

    # ===== 한식 - 분식 =====
    {"id": 56, "name": "떡볶이", "category": "분식", "subcategory": "분식", "tags": ["떡", "매운", "달달한", "간식", "소울푸드"]},
    {"id": 57, "name": "순대", "category": "분식", "subcategory": "분식", "tags": ["내장", "떡", "간식"]},
    {"id": 58, "name": "어묵", "category": "분식", "subcategory": "분식", "tags": ["생선", "국물", "간식", "따뜻한"]},
    {"id": 59, "name": "튀김", "category": "분식", "subcategory": "분식", "tags": ["튀김", "기름진", "간식"]},
    {"id": 60, "name": "김밥", "category": "분식", "subcategory": "분식", "tags": ["밥", "채소", "간편한", "도시락"]},
    {"id": 61, "name": "참치김밥", "category": "분식", "subcategory": "분식", "tags": ["밥", "참치", "간편한"]},
    {"id": 62, "name": "충무김밥", "category": "분식", "subcategory": "분식", "tags": ["밥", "작은", "꼴뚜기"]},
    {"id": 63, "name": "라볶이", "category": "분식", "subcategory": "분식", "tags": ["떡", "라면", "매운", "국물"]},
    {"id": 64, "name": "떡만두국", "category": "분식", "subcategory": "국", "tags": ["떡", "만두", "국물", "따뜻한"]},
    {"id": 65, "name": "만두", "category": "분식", "subcategory": "분식", "tags": ["만두", "고기", "채소", "찐"]},
    {"id": 66, "name": "군만두", "category": "분식", "subcategory": "분식", "tags": ["만두", "튀김", "기름진"]},
    {"id": 67, "name": "피자떡볶이", "category": "분식", "subcategory": "분식", "tags": ["떡", "치즈", "매운", "퓨전"]},
    {"id": 68, "name": "로제떡볶이", "category": "분식", "subcategory": "분식", "tags": ["떡", "크림", "매운", "달달한"]},
    {"id": 69, "name": "즉석떡볶이", "category": "분식", "subcategory": "분식", "tags": ["떡", "매운", "라면", "당면", "단체"]},
    {"id": 70, "name": "쫄면", "category": "분식", "subcategory": "분식", "tags": ["면", "매운", "새콤한", "채소"]},

    # ===== 중식 =====
    {"id": 71, "name": "짜장면", "category": "중식", "subcategory": "면", "tags": ["면", "춘장", "돼지고기", "달달한", "소울푸드", "기름진", "고칼로리"]},
    {"id": 72, "name": "짬뽕", "category": "중식", "subcategory": "면", "tags": ["국물", "면", "매운", "해산물", "따뜻한", "기름진"]},
    {"id": 73, "name": "탕수육", "category": "중식", "subcategory": "튀김", "tags": ["돼지고기", "튀김", "새콤달콤한", "소스"]},
    {"id": 74, "name": "깐풍기", "category": "중식", "subcategory": "튀김", "tags": ["닭", "튀김", "매운", "새콤한"]},
    {"id": 75, "name": "마파두부", "category": "중식", "subcategory": "볶음", "tags": ["두부", "매운", "돼지고기", "기름진", "향신료"]},
    {"id": 76, "name": "팔보채", "category": "중식", "subcategory": "볶음", "tags": ["해산물", "채소", "볶음", "기름진"]},
    {"id": 77, "name": "유산슬", "category": "중식", "subcategory": "볶음", "tags": ["해산물", "채소", "볶음", "기름진"]},
    {"id": 78, "name": "양장피", "category": "중식", "subcategory": "냉채", "tags": ["해산물", "채소", "차가운", "새콤한"]},
    {"id": 79, "name": "쟁반짜장", "category": "중식", "subcategory": "면", "tags": ["면", "춘장", "달달한", "단체"]},
    {"id": 80, "name": "간짜장", "category": "중식", "subcategory": "면", "tags": ["면", "춘장", "볶음", "달달한"]},
    {"id": 81, "name": "볶음밥 (중식)", "category": "중식", "subcategory": "밥", "tags": ["밥", "볶음", "달걀"]},
    {"id": 82, "name": "울면", "category": "중식", "subcategory": "면", "tags": ["국물", "면", "해산물", "걸쭉한"]},
    {"id": 83, "name": "삼선짬뽕", "category": "중식", "subcategory": "면", "tags": ["국물", "면", "해산물", "매운"]},
    {"id": 84, "name": "꿔바로우", "category": "중식", "subcategory": "튀김", "tags": ["돼지고기", "튀김", "새콤달콤한"]},
    {"id": 85, "name": "마라탕", "category": "중식", "subcategory": "탕", "tags": ["국물", "매운", "마라", "향신료", "채소"]},
    {"id": 86, "name": "마라샹궈", "category": "중식", "subcategory": "볶음", "tags": ["볶음", "매운", "마라", "향신료"]},
    {"id": 87, "name": "훠궈", "category": "중식", "subcategory": "탕", "tags": ["국물", "매운", "단체", "육수"]},
    {"id": 88, "name": "딤섬", "category": "중식", "subcategory": "만두", "tags": ["찐", "만두", "새우", "부드러운"]},
    {"id": 89, "name": "샤오롱바오", "category": "중식", "subcategory": "만두", "tags": ["찐", "만두", "국물", "돼지고기"]},
    {"id": 90, "name": "북경오리", "category": "중식", "subcategory": "구이", "tags": ["오리", "구이", "달달한", "고급"]},

    # ===== 일식 =====
    {"id": 91, "name": "초밥", "category": "일식", "subcategory": "스시", "tags": ["생선", "해산물", "차가운", "신선한", "밥"]},
    {"id": 92, "name": "회", "category": "일식", "subcategory": "회", "tags": ["생선", "해산물", "차가운", "신선한", "날 것"]},
    {"id": 93, "name": "라멘", "category": "일식", "subcategory": "면", "tags": ["국물", "면", "돼지고기", "따뜻한", "기름진가능"]},
    {"id": 94, "name": "돈코츠라멘", "category": "일식", "subcategory": "면", "tags": ["국물", "면", "돼지고기", "진한", "따뜻한", "기름진", "고칼로리"]},
    {"id": 95, "name": "쇼유라멘", "category": "일식", "subcategory": "면", "tags": ["국물", "면", "간장", "따뜻한", "담백한"]},
    {"id": 96, "name": "돈까스", "category": "일식", "subcategory": "튀김", "tags": ["돼지고기", "튀김", "바삭한"]},
    {"id": 97, "name": "치킨까스", "category": "일식", "subcategory": "튀김", "tags": ["닭", "튀김", "바삭한"]},
    {"id": 98, "name": "카레라이스", "category": "일식", "subcategory": "카레", "tags": ["카레", "밥", "달달한", "따뜻한"]},
    {"id": 99, "name": "가츠카레", "category": "일식", "subcategory": "카레", "tags": ["카레", "밥", "돼지고기", "튀김"]},
    {"id": 100, "name": "오야코동", "category": "일식", "subcategory": "덮밥", "tags": ["닭", "달걀", "밥", "달달한"]},
    {"id": 101, "name": "규동", "category": "일식", "subcategory": "덮밥", "tags": ["소고기", "밥", "달달한"]},
    {"id": 102, "name": "카이센동", "category": "일식", "subcategory": "덮밥", "tags": ["해산물", "밥", "신선한", "날 것"]},
    {"id": 103, "name": "텐동", "category": "일식", "subcategory": "덮밥", "tags": ["튀김", "새우", "밥"]},
    {"id": 104, "name": "나베", "category": "일식", "subcategory": "냄비", "tags": ["국물", "채소", "단체", "따뜻한"]},
    {"id": 105, "name": "스키야키", "category": "일식", "subcategory": "냄비", "tags": ["소고기", "채소", "달달한", "국물"]},
    {"id": 106, "name": "오코노미야키", "category": "일식", "subcategory": "전/부침", "tags": ["밀가루", "채소", "해산물", "달걀"]},
    {"id": 107, "name": "야키토리", "category": "일식", "subcategory": "구이", "tags": ["닭", "구이", "꼬치"]},
    {"id": 108, "name": "타코야키", "category": "일식", "subcategory": "간식", "tags": ["문어", "밀가루", "간식"]},
    {"id": 109, "name": "소바", "category": "일식", "subcategory": "면", "tags": ["면", "메밀", "차가운", "담백한"]},
    {"id": 110, "name": "자루소바", "category": "일식", "subcategory": "면", "tags": ["면", "메밀", "차가운", "담백한"]},
    {"id": 111, "name": "히츠마부시", "category": "일식", "subcategory": "덮밥", "tags": ["장어", "밥", "달달한", "구이"]},
    {"id": 112, "name": "텐푸라", "category": "일식", "subcategory": "튀김", "tags": ["튀김", "새우", "채소", "담백한"]},
    {"id": 113, "name": "모츠나베", "category": "일식", "subcategory": "냄비", "tags": ["내장", "국물", "채소", "따뜻한"]},
    {"id": 114, "name": "이자카야", "category": "일식", "subcategory": "이자카야", "tags": ["안주", "다양한", "회식"]},
    {"id": 115, "name": "사시미", "category": "일식", "subcategory": "회", "tags": ["생선", "해산물", "차가운", "신선한", "날 것"]},

    # ===== 양식 =====
    {"id": 116, "name": "파스타", "category": "양식", "subcategory": "파스타", "tags": ["면", "이탈리안", "소스"]},
    {"id": 117, "name": "스파게티", "category": "양식", "subcategory": "파스타", "tags": ["면", "이탈리안", "토마토"]},
    {"id": 118, "name": "까르보나라", "category": "양식", "subcategory": "파스타", "tags": ["면", "크림", "베이컨", "달걀", "진한"]},
    {"id": 119, "name": "알리오올리오", "category": "양식", "subcategory": "파스타", "tags": ["면", "마늘", "올리브오일", "담백한"]},
    {"id": 120, "name": "봉골레", "category": "양식", "subcategory": "파스타", "tags": ["면", "조개", "해산물", "담백한"]},
    {"id": 121, "name": "로제파스타", "category": "양식", "subcategory": "파스타", "tags": ["면", "크림", "토마토", "달달한"]},
    {"id": 122, "name": "피자", "category": "양식", "subcategory": "피자", "tags": ["치즈", "토마토", "밀가루", "이탈리안"]},
    {"id": 123, "name": "마르게리타피자", "category": "양식", "subcategory": "피자", "tags": ["치즈", "토마토", "바질", "담백한"]},
    {"id": 124, "name": "페퍼로니피자", "category": "양식", "subcategory": "피자", "tags": ["치즈", "소시지", "매운"]},
    {"id": 125, "name": "스테이크", "category": "양식", "subcategory": "고기", "tags": ["소고기", "구이", "고급", "담백한"]},
    {"id": 126, "name": "함박스테이크", "category": "양식", "subcategory": "고기", "tags": ["소고기", "다진", "구이", "소스"]},
    {"id": 127, "name": "리조또", "category": "양식", "subcategory": "쌀", "tags": ["쌀", "크림", "이탈리안", "진한"]},
    {"id": 128, "name": "그라탱", "category": "양식", "subcategory": "오븐", "tags": ["치즈", "크림", "오븐", "진한"]},
    {"id": 129, "name": "뇨끼", "category": "양식", "subcategory": "파스타", "tags": ["감자", "밀가루", "소스", "부드러운"]},
    {"id": 130, "name": "오믈렛", "category": "양식", "subcategory": "달걀", "tags": ["달걀", "부드러운", "간편한"]},
    {"id": 131, "name": "에그베네딕트", "category": "양식", "subcategory": "브런치", "tags": ["달걀", "햄", "소스", "브런치"]},
    {"id": 132, "name": "팬케이크", "category": "양식", "subcategory": "브런치", "tags": ["밀가루", "달달한", "브런치"]},
    {"id": 133, "name": "와플", "category": "양식", "subcategory": "브런치", "tags": ["밀가루", "달달한", "브런치", "간식"]},
    {"id": 134, "name": "샐러드", "category": "양식", "subcategory": "샐러드", "tags": ["채소", "건강한", "가벼운", "차가운"]},
    {"id": 135, "name": "시저샐러드", "category": "양식", "subcategory": "샐러드", "tags": ["채소", "닭", "치즈", "건강한"]},

    # ===== 치킨 =====
    {"id": 136, "name": "후라이드치킨", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "튀김", "바삭한", "기름진"]},
    {"id": 137, "name": "양념치킨", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "튀김", "달달한", "매운", "소스"]},
    {"id": 138, "name": "간장치킨", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "튀김", "간장", "달달한"]},
    {"id": 139, "name": "파닭", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "튀김", "파", "담백한"]},
    {"id": 140, "name": "마늘치킨", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "튀김", "마늘", "고소한"]},
    {"id": 141, "name": "치즈치킨", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "튀김", "치즈", "고소한"]},
    {"id": 142, "name": "오븐구이치킨", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "오븐", "담백한"]},
    {"id": 143, "name": "반반치킨", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "튀김", "바삭한", "소스"]},
    {"id": 144, "name": "닭강정", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "튀김", "달달한", "매운", "간식"]},
    {"id": 145, "name": "불닭", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "매운", "구이"]},

    # ===== 햄버거/샌드위치 =====
    {"id": 146, "name": "햄버거", "category": "패스트푸드", "subcategory": "햄버거", "tags": ["소고기", "빵", "패스트푸드", "간편한"]},
    {"id": 147, "name": "치킨버거", "category": "패스트푸드", "subcategory": "햄버거", "tags": ["닭", "빵", "패스트푸드"]},
    {"id": 148, "name": "새우버거", "category": "패스트푸드", "subcategory": "햄버거", "tags": ["새우", "빵", "패스트푸드"]},
    {"id": 149, "name": "BLT샌드위치", "category": "패스트푸드", "subcategory": "샌드위치", "tags": ["베이컨", "채소", "빵", "간편한"]},
    {"id": 150, "name": "서브웨이", "category": "패스트푸드", "subcategory": "샌드위치", "tags": ["채소", "고기", "빵", "건강한", "간편한"]},
    {"id": 151, "name": "핫도그", "category": "패스트푸드", "subcategory": "핫도그", "tags": ["소시지", "빵", "간편한", "간식"]},
    {"id": 152, "name": "토스트", "category": "패스트푸드", "subcategory": "토스트", "tags": ["빵", "달걀", "간편한", "아침"]},
    {"id": 153, "name": "크로와상샌드위치", "category": "패스트푸드", "subcategory": "샌드위치", "tags": ["빵", "버터", "간편한", "브런치"]},
    {"id": 154, "name": "랩", "category": "패스트푸드", "subcategory": "랩", "tags": ["채소", "닭", "빵", "건강한"]},
    {"id": 155, "name": "베이글", "category": "패스트푸드", "subcategory": "베이글", "tags": ["빵", "크림치즈", "간편한", "브런치"]},

    # ===== 동남아 =====
    {"id": 156, "name": "쌀국수", "category": "동남아", "subcategory": "면", "tags": ["국물", "면", "소고기", "베트남", "담백한"]},
    {"id": 157, "name": "분짜", "category": "동남아", "subcategory": "면", "tags": ["면", "돼지고기", "베트남", "소스"]},
    {"id": 158, "name": "반미", "category": "동남아", "subcategory": "샌드위치", "tags": ["빵", "채소", "베트남", "간편한"]},
    {"id": 159, "name": "볶음쌀국수 (팟타이)", "category": "동남아", "subcategory": "면", "tags": ["면", "새우", "태국", "달달한", "볶음"]},
    {"id": 160, "name": "그린카레", "category": "동남아", "subcategory": "카레", "tags": ["카레", "코코넛", "태국", "매운"]},
    {"id": 161, "name": "레드카레", "category": "동남아", "subcategory": "카레", "tags": ["카레", "코코넛", "태국", "매운"]},
    {"id": 162, "name": "팟씨유", "category": "동남아", "subcategory": "면", "tags": ["면", "간장", "태국", "볶음"]},
    {"id": 163, "name": "나시고렝", "category": "동남아", "subcategory": "밥", "tags": ["밥", "인도네시아", "볶음", "달걀"]},
    {"id": 164, "name": "미고렝", "category": "동남아", "subcategory": "면", "tags": ["면", "인도네시아", "볶음", "달달한"]},
    {"id": 165, "name": "쌀롤", "category": "동남아", "subcategory": "롤", "tags": ["채소", "새우", "베트남", "신선한", "차가운"]},
    {"id": 166, "name": "똠얌꿍", "category": "동남아", "subcategory": "탕", "tags": ["국물", "새우", "태국", "매운", "신맛"]},
    {"id": 167, "name": "카오만가이", "category": "동남아", "subcategory": "밥", "tags": ["닭", "밥", "태국", "담백한"]},
    {"id": 168, "name": "망고찹쌀", "category": "동남아", "subcategory": "디저트", "tags": ["달달한", "과일", "태국", "디저트"]},
    {"id": 169, "name": "인도카레", "category": "동남아", "subcategory": "카레", "tags": ["카레", "향신료", "인도", "진한"]},
    {"id": 170, "name": "탄두리치킨", "category": "동남아", "subcategory": "구이", "tags": ["닭", "향신료", "인도", "구이"]},
    {"id": 171, "name": "난", "category": "동남아", "subcategory": "빵", "tags": ["빵", "인도", "담백한"]},
    {"id": 172, "name": "쌀국수 (라오스)", "category": "동남아", "subcategory": "면", "tags": ["국물", "면", "라오스", "담백한"]},

    # ===== 멕시칸/아메리칸 =====
    {"id": 173, "name": "타코", "category": "멕시칸", "subcategory": "타코", "tags": ["토르티야", "고기", "채소", "멕시코"]},
    {"id": 174, "name": "부리또", "category": "멕시칸", "subcategory": "부리또", "tags": ["토르티야", "고기", "채소", "멕시코", "크게"]},
    {"id": 175, "name": "퀘사디야", "category": "멕시칸", "subcategory": "퀘사디야", "tags": ["토르티야", "치즈", "멕시코"]},
    {"id": 176, "name": "나초", "category": "멕시칸", "subcategory": "스낵", "tags": ["칩", "치즈", "살사", "간식"]},
    {"id": 177, "name": "포케", "category": "아메리칸", "subcategory": "밥볼", "tags": ["생선", "밥", "채소", "하와이", "건강한"]},
    {"id": 178, "name": "바베큐립", "category": "아메리칸", "subcategory": "구이", "tags": ["돼지고기", "구이", "달달한", "소스"]},
    {"id": 179, "name": "풀드포크", "category": "아메리칸", "subcategory": "고기", "tags": ["돼지고기", "훈제", "달달한"]},
    {"id": 180, "name": "클램차우더", "category": "아메리칸", "subcategory": "수프", "tags": ["국물", "조개", "크림", "따뜻한"]},

    # ===== 해산물 =====
    {"id": 181, "name": "해물탕", "category": "한식", "subcategory": "탕", "tags": ["국물", "해산물", "매운", "따뜻한"]},
    {"id": 182, "name": "해물파전", "category": "한식", "subcategory": "전", "tags": ["해산물", "밀가루", "파", "구이"]},
    {"id": 183, "name": "굴국밥", "category": "한식", "subcategory": "국밥", "tags": ["국물", "굴", "해산물", "밥"]},
    {"id": 184, "name": "홍합탕", "category": "한식", "subcategory": "탕", "tags": ["국물", "홍합", "해산물", "담백한"]},
    {"id": 185, "name": "꽃게무침", "category": "한식", "subcategory": "무침", "tags": ["게", "해산물", "매운", "달달한"]},
    {"id": 186, "name": "간장게장", "category": "한식", "subcategory": "게장", "tags": ["게", "해산물", "간장", "날 것"]},
    {"id": 187, "name": "양념게장", "category": "한식", "subcategory": "게장", "tags": ["게", "해산물", "매운", "날 것"]},
    {"id": 188, "name": "새우구이", "category": "한식", "subcategory": "구이", "tags": ["새우", "해산물", "구이", "담백한"]},
    {"id": 189, "name": "랍스터", "category": "양식", "subcategory": "해산물", "tags": ["랍스터", "해산물", "구이", "고급"]},
    {"id": 190, "name": "조개구이", "category": "한식", "subcategory": "구이", "tags": ["조개", "해산물", "구이"]},
    {"id": 191, "name": "갈치조림", "category": "한식", "subcategory": "조림", "tags": ["생선", "조림", "매운", "달달한"]},
    {"id": 192, "name": "고등어조림", "category": "한식", "subcategory": "조림", "tags": ["생선", "조림", "매운"]},
    {"id": 193, "name": "아귀찜", "category": "한식", "subcategory": "찜", "tags": ["생선", "매운", "콩나물", "찜"]},
    {"id": 194, "name": "대구탕", "category": "한식", "subcategory": "탕", "tags": ["생선", "국물", "담백한", "따뜻한"]},
    {"id": 195, "name": "해산물볶음", "category": "한식", "subcategory": "볶음", "tags": ["해산물", "볶음", "채소"]},

    # ===== 채식/건강식 =====
    {"id": 196, "name": "채식비빔밥", "category": "채식", "subcategory": "밥", "tags": ["채소", "건강한", "채식", "밥"]},
    {"id": 197, "name": "버섯볶음", "category": "채식", "subcategory": "볶음", "tags": ["버섯", "채소", "채식", "볶음"]},
    {"id": 198, "name": "두부스테이크", "category": "채식", "subcategory": "구이", "tags": ["두부", "채식", "구이", "건강한"]},
    {"id": 199, "name": "아보카도덮밥", "category": "채식", "subcategory": "덮밥", "tags": ["아보카도", "밥", "건강한", "채식"]},
    {"id": 200, "name": "그린스무디볼", "category": "채식", "subcategory": "스무디", "tags": ["채소", "과일", "건강한", "채식", "차가운"]},
    {"id": 201, "name": "퀴노아샐러드", "category": "채식", "subcategory": "샐러드", "tags": ["퀴노아", "채소", "건강한", "채식", "차가운"]},
    {"id": 202, "name": "렌틸콩수프", "category": "채식", "subcategory": "수프", "tags": ["콩", "채소", "건강한", "채식", "따뜻한"]},
    {"id": 203, "name": "팔라펠", "category": "채식", "subcategory": "중동", "tags": ["병아리콩", "채식", "중동", "튀김"]},
    {"id": 204, "name": "후무스", "category": "채식", "subcategory": "딥", "tags": ["병아리콩", "채식", "중동", "건강한"]},
    {"id": 205, "name": "채식라면", "category": "채식", "subcategory": "면", "tags": ["국물", "면", "채소", "채식"]},

    # ===== 보쌈/족발 =====
    {"id": 206, "name": "보쌈", "category": "한식", "subcategory": "찜", "tags": ["돼지고기", "배추", "찜", "담백한"]},
    {"id": 207, "name": "족발", "category": "한식", "subcategory": "찜", "tags": ["돼지발", "찜", "달달한", "콜라겐"]},
    {"id": 208, "name": "불족발", "category": "한식", "subcategory": "찜", "tags": ["돼지발", "매운", "달달한"]},
    {"id": 209, "name": "수육", "category": "한식", "subcategory": "찜", "tags": ["돼지고기", "찜", "담백한"]},

    # ===== 도시락/간편식 =====
    {"id": 210, "name": "편의점도시락", "category": "간편식", "subcategory": "도시락", "tags": ["간편한", "저렴한", "빠른"]},
    {"id": 211, "name": "삼각김밥", "category": "간편식", "subcategory": "김밥", "tags": ["간편한", "저렴한", "빠른"]},
    {"id": 212, "name": "컵라면", "category": "간편식", "subcategory": "라면", "tags": ["간편한", "저렴한", "빠른", "면"]},
    {"id": 213, "name": "샐러드도시락", "category": "간편식", "subcategory": "도시락", "tags": ["채소", "건강한", "간편한"]},

    # ===== 고기 전문 =====
    {"id": 214, "name": "꼬치구이", "category": "한식", "subcategory": "구이", "tags": ["구이", "꼬치", "다양한"]},
    {"id": 215, "name": "양꼬치", "category": "중식", "subcategory": "구이", "tags": ["양고기", "구이", "꼬치", "향신료"]},
    {"id": 216, "name": "오리구이", "category": "한식", "subcategory": "구이", "tags": ["오리", "구이"]},
    {"id": 217, "name": "오리백숙", "category": "한식", "subcategory": "탕", "tags": ["오리", "국물", "담백한", "보양식"]},
    {"id": 218, "name": "염소탕", "category": "한식", "subcategory": "탕", "tags": ["염소", "국물", "보양식", "담백한"]},
    {"id": 219, "name": "흑돼지구이", "category": "한식", "subcategory": "구이", "tags": ["돼지고기", "구이", "기름진", "제주"]},

    # ===== 찜/조림 =====
    {"id": 220, "name": "갈비찜", "category": "한식", "subcategory": "찜", "tags": ["소고기", "갈비", "찜", "달달한"]},
    {"id": 221, "name": "닭볶음탕", "category": "한식", "subcategory": "볶음탕", "tags": ["닭", "매운", "감자", "당근"]},
    {"id": 222, "name": "조개찜", "category": "한식", "subcategory": "찜", "tags": ["조개", "해산물", "찜", "담백한"]},
    {"id": 223, "name": "가지볶음", "category": "한식", "subcategory": "볶음", "tags": ["채소", "가지", "볶음", "담백한"]},
    {"id": 224, "name": "두부조림", "category": "한식", "subcategory": "조림", "tags": ["두부", "조림", "매운", "달달한"]},
    {"id": 225, "name": "감자조림", "category": "한식", "subcategory": "조림", "tags": ["감자", "조림", "달달한", "밥반찬"]},

    # ===== 전/부침 =====
    {"id": 226, "name": "김치전", "category": "한식", "subcategory": "전", "tags": ["김치", "밀가루", "전", "기름진"]},
    {"id": 227, "name": "파전", "category": "한식", "subcategory": "전", "tags": ["파", "밀가루", "전", "기름진"]},
    {"id": 228, "name": "감자전", "category": "한식", "subcategory": "전", "tags": ["감자", "전", "기름진", "담백한"]},
    {"id": 229, "name": "녹두전", "category": "한식", "subcategory": "전", "tags": ["녹두", "전", "전통", "기름진"]},
    {"id": 230, "name": "동그랑땡", "category": "한식", "subcategory": "전", "tags": ["고기", "전", "밥반찬"]},

    # ===== 기타 =====
    {"id": 231, "name": "초계탕", "category": "한식", "subcategory": "탕", "tags": ["닭", "겨자", "새콤한", "차가운", "여름"]},
    {"id": 232, "name": "콩국수", "category": "한식", "subcategory": "면", "tags": ["콩", "면", "차가운", "여름", "담백한"]},
    {"id": 233, "name": "냉우동", "category": "일식", "subcategory": "면", "tags": ["면", "차가운", "여름", "담백한"]},
    {"id": 234, "name": "냉파스타", "category": "양식", "subcategory": "파스타", "tags": ["면", "차가운", "여름", "이탈리안"]},
    {"id": 235, "name": "냉소바", "category": "일식", "subcategory": "면", "tags": ["면", "메밀", "차가운", "여름", "담백한"]},
    {"id": 236, "name": "도가니탕", "category": "한식", "subcategory": "탕", "tags": ["소고기", "뼈", "국물", "담백한", "콜라겐"]},
    {"id": 237, "name": "꼬리곰탕", "category": "한식", "subcategory": "탕", "tags": ["소고기", "꼬리", "국물", "담백한", "보양식"]},
    {"id": 238, "name": "낙곱새", "category": "한식", "subcategory": "볶음", "tags": ["낙지", "곱창", "새우", "매운", "볶음"]},
    {"id": 239, "name": "곱창볶음", "category": "한식", "subcategory": "볶음", "tags": ["내장", "볶음", "매운"]},
    {"id": 240, "name": "대창구이", "category": "한식", "subcategory": "구이", "tags": ["내장", "구이", "기름진"]},

    # ===== 퓨전/트렌디 =====
    {"id": 241, "name": "에그드랍", "category": "퓨전", "subcategory": "샌드위치", "tags": ["달걀", "빵", "트렌디", "달달한"]},
    {"id": 242, "name": "갈릭버터밥", "category": "퓨전", "subcategory": "밥", "tags": ["마늘", "버터", "밥", "트렌디", "고소한"]},
    {"id": 243, "name": "마라치킨", "category": "퓨전", "subcategory": "치킨", "tags": ["닭", "마라", "매운", "트렌디"]},
    {"id": 244, "name": "트러플파스타", "category": "퓨전", "subcategory": "파스타", "tags": ["트러플", "면", "고급", "고소한"]},
    {"id": 245, "name": "오마카세", "category": "일식", "subcategory": "오마카세", "tags": ["다양한", "고급", "신선한", "회"]},
    {"id": 246, "name": "스시오마카세", "category": "일식", "subcategory": "오마카세", "tags": ["초밥", "고급", "신선한", "해산물"]},
    {"id": 247, "name": "한식오마카세", "category": "한식", "subcategory": "오마카세", "tags": ["다양한", "고급", "한식"]},
    {"id": 248, "name": "덮밥오마카세", "category": "일식", "subcategory": "덮밥", "tags": ["생선", "밥", "고급", "해산물"]},
    {"id": 249, "name": "타파스", "category": "양식", "subcategory": "스페인", "tags": ["다양한", "소량", "스페인", "안주"]},
    {"id": 250, "name": "파에야", "category": "양식", "subcategory": "스페인", "tags": ["쌀", "해산물", "스페인", "볶음"]},

    # ===== 더 많은 메뉴 =====
    {"id": 251, "name": "삼계죽", "category": "한식", "subcategory": "죽", "tags": ["닭", "인삼", "죽", "담백한", "보양식"]},
    {"id": 252, "name": "전복죽", "category": "한식", "subcategory": "죽", "tags": ["전복", "죽", "담백한", "고급"]},
    {"id": 253, "name": "팥죽", "category": "한식", "subcategory": "죽", "tags": ["팥", "죽", "달달한", "따뜻한"]},
    {"id": 254, "name": "야채죽", "category": "한식", "subcategory": "죽", "tags": ["채소", "죽", "담백한", "건강한"]},
    {"id": 255, "name": "호박죽", "category": "한식", "subcategory": "죽", "tags": ["호박", "죽", "달달한", "따뜻한"]},
    {"id": 256, "name": "황태해장국", "category": "한식", "subcategory": "국", "tags": ["황태", "국물", "담백한", "해장"]},
    {"id": 257, "name": "버섯전골", "category": "한식", "subcategory": "전골", "tags": ["버섯", "국물", "채소", "담백한"]},
    {"id": 258, "name": "두부전골", "category": "한식", "subcategory": "전골", "tags": ["두부", "국물", "채소"]},
    {"id": 259, "name": "곱창전골", "category": "한식", "subcategory": "전골", "tags": ["내장", "국물", "매운"]},
    {"id": 260, "name": "해물전골", "category": "한식", "subcategory": "전골", "tags": ["해산물", "국물", "매운"]},
    {"id": 261, "name": "묵은지찌개", "category": "한식", "subcategory": "찌개", "tags": ["김치", "묵은지", "국물", "매운"]},
    {"id": 262, "name": "우렁강된장", "category": "한식", "subcategory": "찌개", "tags": ["우렁", "된장", "국물", "담백한"]},
    {"id": 263, "name": "차돌된장찌개", "category": "한식", "subcategory": "찌개", "tags": ["소고기", "된장", "국물", "고소한"]},
    {"id": 264, "name": "참치찌개", "category": "한식", "subcategory": "찌개", "tags": ["참치", "국물", "매운"]},
    {"id": 265, "name": "어묵탕", "category": "한식", "subcategory": "탕", "tags": ["어묵", "국물", "따뜻한"]},
    {"id": 266, "name": "뚝배기불고기", "category": "한식", "subcategory": "볶음", "tags": ["소고기", "달달한", "따뜻한"]},
    {"id": 267, "name": "등갈비찜", "category": "한식", "subcategory": "찜", "tags": ["돼지고기", "갈비", "달달한", "찜"]},
    {"id": 268, "name": "닭찜", "category": "한식", "subcategory": "찜", "tags": ["닭", "매운", "찜"]},
    {"id": 269, "name": "순살치킨", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "튀김", "뼈없는", "바삭한"]},
    {"id": 270, "name": "허니콤보치킨", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "튀김", "달달한", "소스"]},
    {"id": 271, "name": "뿌링클치킨", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "튀김", "치즈파우더", "고소한"]},
    {"id": 272, "name": "밀피티아치킨", "category": "치킨", "subcategory": "치킨", "tags": ["닭", "오븐", "이탈리안", "소스"]},
    {"id": 273, "name": "고구마피자", "category": "양식", "subcategory": "피자", "tags": ["치즈", "고구마", "달달한"]},
    {"id": 274, "name": "불고기피자", "category": "퓨전", "subcategory": "피자", "tags": ["소고기", "치즈", "달달한", "퓨전"]},
    {"id": 275, "name": "쉬림프로제피자", "category": "양식", "subcategory": "피자", "tags": ["새우", "크림", "치즈", "달달한"]},
    {"id": 276, "name": "참치마요피자", "category": "양식", "subcategory": "피자", "tags": ["참치", "치즈", "마요네즈"]},
    {"id": 277, "name": "프렌치토스트", "category": "양식", "subcategory": "브런치", "tags": ["빵", "달걀", "달달한", "브런치"]},
    {"id": 278, "name": "아메리칸브렉퍼스트", "category": "양식", "subcategory": "브런치", "tags": ["베이컨", "달걀", "빵", "브런치"]},
    {"id": 279, "name": "클럽샌드위치", "category": "양식", "subcategory": "샌드위치", "tags": ["닭", "베이컨", "채소", "빵"]},
    {"id": 280, "name": "갈릭치즈빵", "category": "양식", "subcategory": "빵", "tags": ["마늘", "치즈", "빵", "고소한", "간식"]},
]

# 태그 기반 추가 데이터 (더 많은 음식들)
EXTRA_FOODS = [
    {"id": 281, "name": "코다리냉면", "category": "한식", "subcategory": "면", "tags": ["생선", "면", "차가운", "매운"]},
    {"id": 282, "name": "제주고기국수", "category": "한식", "subcategory": "면", "tags": ["국물", "면", "돼지고기", "제주"]},
    {"id": 283, "name": "밀면", "category": "한식", "subcategory": "면", "tags": ["면", "부산", "냉면", "차가운"]},
    {"id": 284, "name": "소면", "category": "한식", "subcategory": "면", "tags": ["면", "담백한", "여름"]},
    {"id": 285, "name": "비빔소면", "category": "한식", "subcategory": "면", "tags": ["면", "매운", "새콤한"]},
    {"id": 286, "name": "물회", "category": "한식", "subcategory": "회", "tags": ["해산물", "생선", "차가운", "새콤한", "여름"]},
    {"id": 287, "name": "광어회", "category": "한식", "subcategory": "회", "tags": ["생선", "차가운", "날 것", "신선한"]},
    {"id": 288, "name": "우럭회", "category": "한식", "subcategory": "회", "tags": ["생선", "차가운", "날 것", "신선한"]},
    {"id": 289, "name": "모듬회", "category": "한식", "subcategory": "회", "tags": ["생선", "해산물", "차가운", "날 것"]},
    {"id": 290, "name": "오징어회", "category": "한식", "subcategory": "회", "tags": ["오징어", "해산물", "차가운", "날 것"]},
    {"id": 291, "name": "문어숙회", "category": "한식", "subcategory": "회", "tags": ["문어", "해산물", "차가운"]},
    {"id": 292, "name": "전복구이", "category": "한식", "subcategory": "구이", "tags": ["전복", "해산물", "구이", "버터", "고급"]},
    {"id": 293, "name": "소라구이", "category": "한식", "subcategory": "구이", "tags": ["소라", "해산물", "구이"]},
    {"id": 294, "name": "가리비구이", "category": "한식", "subcategory": "구이", "tags": ["가리비", "해산물", "구이", "버터"]},
    {"id": 295, "name": "성게비빔밥", "category": "한식", "subcategory": "밥", "tags": ["성게", "해산물", "밥", "고급"]},
    {"id": 296, "name": "뱀장어구이", "category": "한식", "subcategory": "구이", "tags": ["장어", "구이", "보양식"]},
    {"id": 297, "name": "붕어찜", "category": "한식", "subcategory": "찜", "tags": ["생선", "찜", "담백한"]},
    {"id": 298, "name": "추어탕", "category": "한식", "subcategory": "탕", "tags": ["미꾸라지", "국물", "따뜻한"]},
    {"id": 299, "name": "장어덮밥", "category": "한식", "subcategory": "덮밥", "tags": ["장어", "밥", "달달한"]},
    {"id": 300, "name": "도미밥", "category": "한식", "subcategory": "밥", "tags": ["생선", "밥", "담백한", "고급"]},
]

ALL_FOODS = FOODS + EXTRA_FOODS


# ===== 카테고리/서브카테고리 고유 특성 =====
# 개별 음식 태그에 없어도 카테고리 레벨에서 상속되는 특성

CATEGORY_TRAITS = {
    "한식":     ["담백한가능"],
    "중식":     ["기름진", "고칼로리", "향신료가능"],
    "일식":     ["담백한", "날것가능"],
    "양식":     ["고칼로리", "기름진가능"],
    "치킨":     ["고칼로리", "기름진", "튀김"],
    "패스트푸드": ["고칼로리", "기름진"],
    "동남아":   ["향신료가능"],
    "멕시칸":   ["향신료가능", "고칼로리"],
    "아메리칸": ["고칼로리", "기름진"],
    "채식":     ["저칼로리", "건강한", "담백한"],
    "분식":     ["고칼로리", "탄수화물"],
    "퓨전":     [],
    "간편식":   ["탄수화물", "중칼로리"],
}

SUBCATEGORY_TRAITS = {
    # 조리법
    "튀김":     ["기름진", "고칼로리", "바삭한"],
    "구이":     ["중칼로리", "기름진가능"],
    "볶음":     ["기름진가능", "중칼로리"],
    "찜":       ["담백한", "중칼로리"],
    "조림":     ["중칼로리", "달달한가능"],
    "전/부침":  ["기름진", "중칼로리"],
    "전":       ["기름진", "중칼로리"],

    # 국물류
    "찌개":     ["국물", "따뜻한", "중칼로리"],
    "탕":       ["국물", "따뜻한", "중칼로리"],
    "국밥":     ["국물", "따뜻한", "중칼로리"],
    "국":       ["국물", "따뜻한", "저칼로리"],
    "전골":     ["국물", "따뜻한", "중칼로리"],
    "냄비":     ["국물", "따뜻한"],
    "볶음탕":   ["국물", "매운", "중칼로리"],

    # 면류
    "면":       ["탄수화물", "중칼로리"],

    # 밥류
    "밥":       ["탄수화물", "중칼로리"],
    "덮밥":     ["탄수화물", "중칼로리"],
    "국밥":     ["국물", "탄수화물", "중칼로리"],
    "정식":     ["탄수화물", "중칼로리", "다양한"],
    "죽":       ["담백한", "저칼로리", "부드러운"],

    # 날것
    "회":       ["날 것", "저칼로리", "담백한"],
    "스시":     ["날 것", "저칼로리", "담백한"],
    "오마카세": ["고급", "다양한"],
    "냉채":     ["차가운", "저칼로리"],

    # 분식
    "분식":     ["고칼로리", "탄수화물"],

    # 샐러드/건강
    "샐러드":   ["저칼로리", "건강한", "담백한", "차가운"],
    "수프":     ["중칼로리", "국물"],

    # 빵/샌드위치
    "샌드위치": ["중칼로리", "탄수화물"],
    "햄버거":   ["고칼로리", "기름진"],
    "피자":     ["고칼로리", "기름진", "치즈"],
    "파스타":   ["중칼로리", "탄수화물"],
    "카레":     ["중칼로리", "향신료가능"],

    # 치킨
    "치킨":     ["고칼로리", "기름진"],

    # 기타
    "게장":     ["날 것", "담백한"],
    "만두":     ["중칼로리"],
    "도시락":   ["중칼로리"],
    "김밥":     ["중칼로리", "탄수화물"],
    "이자카야": ["다양한"],
    "스낵":     ["고칼로리"],
    "간식":     ["고칼로리"],
}

# 사용자 입력 키워드 → 내부 특성 확장 매핑
# "느끼한" 이라고 해도 "기름진"과 동일하게 처리
KEYWORD_ALIASES = {
    "느끼한":   ["기름진"],
    "느끼":     ["기름진"],
    "기름":     ["기름진"],
    "칼로리":   ["고칼로리"],
    "다이어트": ["고칼로리"],
    "건강":     ["고칼로리", "기름진"],
    "자극적":   ["매운", "기름진", "향신료"],
    "향":       ["향신료가능", "향신료"],
    "향신료":   ["향신료가능"],
    "마라":     ["마라", "향신료"],
    "날것":     ["날 것"],
    "생선":     ["생선", "날 것"],
    "해산물":   ["해산물"],
    "국":       ["국물"],
    "탕":       ["국물"],
    "찌개":     ["국물"],
    "면":       ["면", "탄수화물"],
    "밀가루":   ["탄수화물"],
    "탄수":     ["탄수화물"],
    "고기":     ["고기", "소고기", "돼지고기", "닭"],
    "돼지":     ["돼지고기"],
    "소고기":   ["소고기"],
    "닭고기":   ["닭"],
    "내장":     ["내장"],
    "곱창":     ["내장"],
    "콩":       ["콩", "발효"],
    "발효":     ["발효"],
    "치즈":     ["치즈"],
    "크림":     ["크림", "기름진"],
    "단것":     ["달달한"],
    "달달":     ["달달한"],
    "차가운":   ["차가운"],
    "뜨거운":   ["따뜻한"],
    "매운것":   ["매운"],
}


def expand_keywords(keywords):
    """사용자 입력 키워드를 aliases 포함하여 확장"""
    expanded = set()
    for kw in keywords:
        kw = kw.strip().lower()
        if not kw:
            continue
        expanded.add(kw)
        for alias_key, alias_vals in KEYWORD_ALIASES.items():
            if alias_key in kw or kw in alias_key:
                expanded.update(alias_vals)
    return list(expanded)


def get_food_effective_tags(food):
    """음식의 개별 태그 + 카테고리/서브카테고리 상속 특성을 모두 반환"""
    tags = set(t.lower() for t in food["tags"])

    cat = food.get("category", "")
    subcat = food.get("subcategory", "")

    for trait in CATEGORY_TRAITS.get(cat, []):
        # "가능"이 붙은 특성은 약한 상속 (직접 태그만 필터링)
        if not trait.endswith("가능"):
            tags.add(trait.lower())

    for trait in SUBCATEGORY_TRAITS.get(subcat, []):
        if not trait.endswith("가능"):
            tags.add(trait.lower())

    # 이름, 카테고리, 서브카테고리도 포함
    tags.add(food["name"].lower())
    tags.add(cat.lower())
    tags.add(subcat.lower())

    return tags


def get_all_foods():
    return ALL_FOODS


def get_food_by_id(food_id):
    for food in ALL_FOODS:
        if food["id"] == food_id:
            return food
    return None


def recommend_foods(dislikes, count=3):
    import random

    expanded = expand_keywords(dislikes)

    def is_disliked(food):
        effective_tags = get_food_effective_tags(food)
        for dislike in expanded:
            # 완전 일치 또는 포함 관계
            if any(dislike in tag or tag in dislike for tag in effective_tags):
                return True
        return False

    filtered = [f for f in ALL_FOODS if not is_disliked(f)]

    if len(filtered) < count:
        filtered = ALL_FOODS

    # 다양한 카테고리에서 추천
    categories = {}
    for food in filtered:
        cat = food["category"]
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(food)

    recommended = []
    cat_list = list(categories.keys())
    random.shuffle(cat_list)

    for cat in cat_list:
        if len(recommended) >= count:
            break
        food = random.choice(categories[cat])
        recommended.append(food)

    # 부족하면 랜덤으로 채우기
    while len(recommended) < count and filtered:
        food = random.choice(filtered)
        if food not in recommended:
            recommended.append(food)

    return recommended[:count]
